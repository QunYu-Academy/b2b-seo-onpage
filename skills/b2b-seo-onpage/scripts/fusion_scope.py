"""Check the adopted target-site revision before projecting an On-page queue."""
from __future__ import annotations

from pathlib import Path

from project_sources import url_key
from seo_project import INDEX, index_paths, local_file
from workbench_bridge import Json, obj, read, records


def checked_report(path: Path, registered: tuple[Path, Path] | None,
                   selection: Json) -> tuple[Json, dict[str, Json]]:
    if registered is None or not selection.get("has_seo_selection"):
        raise ValueError("融合流程需要 --project-root 和有独立 SEO 选择的采用版 C")
    root, target = registered
    if target not in index_paths(root, local_file(root, "AGENTS.md").read_text(encoding="utf-8-sig")):
        raise ValueError("草案或旧版不能作为采用版 C")
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("差异报告必须在当前目标项目内")
    report = read(path)
    if (report.get("schema") != "b2b-fusion/1" or report.get("revision_id") != selection.get("revision_id")
            or report.get("workbench") != target.parent.relative_to(root).as_posix() or target.name != INDEX):
        raise ValueError("差异报告与当前采用版 C 不一致")
    project = obj(report.get("project"))
    if (any(project.get(k) != selection.get(k) for k in ("market", "language", "mode"))
            or url_key(str(project.get("site_url", ""))) != url_key(str(selection.get("site_url", "")))):
        raise ValueError("目标网站、市场、语言或运行模式不一致")
    live = obj(selection.get("pages"))
    rows = records(report, "pages")
    by_id = {str(r.get("id")): r for r in rows}
    if len(rows) != len(by_id) or live.keys() != by_id.keys():
        raise ValueError("C 页号重复或覆盖不完整")
    for pid, row in by_id.items():
        page = obj(live[pid])
        keys = ("decision", "decision_version", "seo_decision", "seo_version", "seo_eligible", "url")
        if any(page.get(k) != row.get(k) for k in keys):
            raise ValueError(f"{pid} 的目标或选择已变，请重读 C 并更新差异报告")
        if row.get("action") not in {"update", "create", "keep", "defer"}:
            raise ValueError(f"{pid} 处理方式无效")
        if row.get("seo_eligible") and row.get("action") == "defer":
            raise ValueError("暂缓页面不能进入本轮 SEO")
        if any(row.get(k) != page.get(k) for k in ("primary_keyword", "assigned_keyword_ids", "module_ids",
                                                   "boundary", "comparable_urls")):
            raise ValueError(f"{pid} 的词、模块或竞品范围有变化，请重新生成差异报告")
        if [d.get("id") for d in records(row, "local_demand")] != row.get("b"):
            raise ValueError(f"{pid} 本页需求编号不匹配")
    return report, by_id


def checked_page(path: Path, registered: tuple[Path, Path] | None, selection: Json, page: Json) -> Json:
    report, by_id = checked_report(path, registered, selection)
    pid = str(page.get("id", ""))
    row = by_id.get(pid)
    if not row or not row["seo_eligible"] or row["url"] != page.get("url"):
        raise ValueError("只读取当前采用版已选 SEO 的对应目标页")
    return {"revision_id": report["revision_id"], "page": row,
            "note": "用本页的当地需求回查逐词分配、同行网址和企业资料。实际写入前核对当前目标记录。"}


def checked_scope(path: Path, registered: tuple[Path, Path] | None, selection: Json,
                  jobs: list[dict[str, str]]) -> Json:
    report, by_id = checked_report(path, registered, selection)
    selected = [j["page_id"] for j in jobs]
    if sorted(selected) != sorted(pid for pid, row in by_id.items() if row["seo_eligible"]):
        raise ValueError("SEO 队列与本版 C 勾选不一致")
    for job in jobs:
        planned = by_id[job["page_id"]].get("record")
        if planned and job["cms_record"] and job["cms_record"] != planned:
            raise ValueError("原译页与目标站记录不同，先读回真实对象")
    return {"revision_id": report["revision_id"], "inventory_sha256": report.get("inventory_sha256"),
            "project": report["project"], "pages": [by_id[k] for k in selected],
            "note": "仅作对照。先验收目标 URL、现有记录与重构结果，不能按英文来源写入。"}
