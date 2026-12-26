"""Read-only local-market intake. Compatible with b2b-seo-local-market registrations."""
from __future__ import annotations

import argparse
import csv
import importlib
import json
import re
import sys
from collections.abc import Iterable, Iterator
from itertools import chain
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import ParseError
from zlib import error as CompressionError
from zipfile import BadZipFile

ROLES = ("产品种子词拓词表", "同行网站名单", "竞品排名关键词", "竞品 Top Pages")
STATE = ".b2b-market.json"
FIELDS = {
    "word": "keyword|keywords|query|suchbegriff|suchanfrage|suchwort|motcle|palavrachave|关键词|关键字|搜索词|motclé|palabraclave",
    "site": "domain|domainname|website|webseite|dominio|domaine|websiteurl|homepage|companywebsite|competitor|url|site|网址|官网|官网网址|域名|官网域名|网站|网站网址|同行网址|网站域名|同行域名|网址范围",
    "url": "url|rankingurl|landingpage|landingpageurl|pageurl|page|toppage|seite|zielurl|topurl|currenturl|目标网址|排名网址|页面url|页面网址|排名url|落地页|排名页面url|网址",
    "rank": "position|organischeposition|positionaktuell|organicposition|currentorganicposition|rank|ranking|currentposition|当前排名|排名|自然排名|位置|排名位置",
    "count": "keywords|organickeywords|currentorganickeywords|currentkeywords|organischekeywords|topkeywordsanzahl|rankingkeywords|numberofkeywords|排名关键词数量|排名关键词数|关键词数量|关键词数|排名词数|关键词总计|自然关键词|关键词|关键词总数",
    "traffic": "traffic|organischertraffic|trafficaktuell|currenttraffic|currentorganictraffic|organictraffic|estimatedtraffic|估算自然流量|自然搜索流量|流量|自然流量|流量估算",
    "market": "database|datenbank|countrydatabase|targetmarket|market|国家库|数据库|目标市场|市场|countrycode|country|land|国家|国家地区",
    "language": "主语言|pagelanguage|页面语言|language|sprache|langue|idioma|语言",
}
COUNTRIES = {"德国": "de", "deutschland": "de", "germany": "de", "usa": "us", "美国": "us", "united states": "us",
             "france": "fr", "法国": "fr", "墨西哥": "mx", "mexico": "mx", "spain": "es", "西班牙": "es"}
LANGUAGES = {"deutsch": "de", "德语": "de", "german": "de", "english": "en", "英语": "en", "英文": "en",
             "français": "fr", "法语": "fr", "french": "fr", "spanish": "es", "español": "es", "西班牙语": "es"}


def ensure(condition: bool, reason: str) -> None:
    if not condition:
        raise ValueError(reason)


def safe(root: Path, path: Path) -> Path:
    item = (root / path).absolute()
    ensure(item.is_relative_to(root) and ".." not in item.parts and item.resolve() == item and item != root,
           f"路径越界或链接，先核对实际项目：{path}")
    return item


def tables(path: Path) -> Iterator[tuple[str, Iterable[list[str]]]]:
    if path.suffix.lower() == ".xlsx":
        lib = importlib.import_module("openpyxl")
        book = lib.load_workbook(path, read_only=True, data_only=True, keep_links=False)
        try:
            for sheet in book:
                yield sheet.title, ([str(x).strip() if x is not None else "" for x in row]
                                    for row in sheet.iter_rows(values_only=True))
        finally:
            book.close()
        return
    ensure(path.suffix.lower() in {".csv", ".tsv", ".txt"}, "保留原件，需人工核表或另存 CSV")
    with path.open("rb") as stream:
        start = stream.read(4)
    encoding = "utf-16" if start[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    with path.open(encoding=encoding, newline="") as src:
        sample = src.read(8192)
        src.seek(0)
        if path.suffix.lower() == ".txt":
            yield "", chain([["domain"]], ([s.strip()] for s in src if s.strip()))
            return
        try:
            delim = csv.Sniffer().sniff(sample, delimiters=",\t;").delimiter
        except csv.Error:
            delim = "\t" if path.suffix.lower() == ".tsv" else max(",;\t", key=sample.partition("\n")[0].count)
        yield "", csv.reader(src, delimiter=delim)


def domain(value: str, full: bool) -> str:
    try:
        url = urlsplit(value if "://" in value else "//" + value)
        host = (url.hostname or "").lower().removeprefix("www.").rstrip(".")
        if full and url.scheme not in {"https", "http"}:
            return ""
        return host if "." in host and not re.search(r"\s", value) and not url.username else ""
    except ValueError:
        return ""


def scan(rows: Iterable[list[str]], role: int, meta: dict[str, str]) -> tuple[int, set[str], list[str], set[str]]:
    stream = iter(rows)
    header = next((row for row in stream if any(x.strip() for x in row)), [])
    names = [re.sub(r"[\s._\-()/]+", "", x.strip().lower()) for x in header]
    fields = {k: next((names.index(alias) for alias in options.split("|") if alias in names), -1)
              for k, options in FIELDS.items()}
    needed = (("word",), ("site",), ("word", "rank", "url"), ("url", "count"))[role]
    labels = {"word": "关键词", "site": "同行域名", "url": "完整网址", "rank": "自然排名", "count": "整页词数"}
    missing = [labels[k] for k in needed if fields[k] < 0]
    ensure(not missing, "缺列 " + "、".join(missing))
    ensure(role != 0 or (fields["rank"] < 0 and not (fields["url"] >= 0 and fields["traffic"] >= 0)),
           "疑似同行报告，先核对是否为种子词拓词表")
    ensure(role != 3 or fields["rank"] < 0, "疑似逐词排名表，请核对整页报告")
    if role in (2, 3) and "currenturl" in names:
        fields["url"] = names.index("currenturl")
    if role == 1:
        # A competitor's home country can differ from its sales market.
        if fields["market"] >= 0 and names[fields["market"]] in {"country", "countrycode", "land", "国家", "国家地区"}:
            fields["market"] = -1
    count, bad, mismatched, unknown, no_traffic = 0, 0, 0, False, 0
    peers: set[str] = set()
    warnings: list[str] = []
    pending: set[str] = set()
    for row in stream:
        if not any(x.strip() for x in row):
            continue
        values = {k: (row[i].strip() if 0 <= i < len(row) else "") for k, i in fields.items()}
        market = values["market"].lower()
        lang = values["language"].lower().replace("_", "-")
        market = COUNTRIES.get(market, market)
        lang = LANGUAGES.get(lang, lang)
        if ((market and market != meta["market"].lower()) or (lang and not compatible(lang, meta["language"]))):
            mismatched += 1
            continue
        unknown |= (not market and role != 1) or not lang
        host = domain(values["site"] if role == 1 else values["url"], role > 1)
        if (not all(values[k] for k in needed) or (role > 0 and not host)
                or (role == 2 and not re.fullmatch(r"[1-9]\d*(?:\.0+)?", values["rank"]))
                or (role == 3 and not re.fullmatch(r"\d[\d.,\s]*", values["count"]))):
            bad += 1
            continue
        if role:
            peers.add(host)
            if role == 3 and not values["traffic"]:
                no_traffic += 1
            if (not market and role != 1) or not lang or (role == 3 and not values["traffic"]):
                pending.add(host)
        count += 1
    if unknown:
        warnings.append("请打开企业官网核对主语言" if role == 1 else "国家库或页面语言待核，请对照导出设置和实际内容。")
    if bad:
        warnings.append(f"{bad} 行缺字段或格式异常")
    if mismatched:
        warnings.append(f"{mismatched} 行市场或语言不符，已排除")
    if role == 3 and fields["traffic"] < 0:
        warnings.append("缺整页流量列，按未知处理")
    elif no_traffic:
        warnings.append(f"{no_traffic} 行缺整页流量，按未知处理")
    if not count:
        warnings.append("无可用行，零结果需导出或截图证明")
    return count, peers, warnings, pending


def compatible(first: str, second: str) -> bool:
    a, b = (s.lower().replace("_", "-") for s in (first, second))
    return a == b or (a.split("-")[0] == b.split("-")[0] and ("-" not in a or "-" not in b))


def registration(root: Path) -> dict[str, str]:
    path = safe(root, Path(STATE))
    if not path.exists():
        return {}
    fields = json.loads(path.read_text(encoding="utf-8-sig"))
    ensure(isinstance(fields, dict) and all(isinstance(fields.get(k), str) and fields[k].strip()
           for k in ("market", "language")), "请核对目标项目登记的国家库和语言")
    return {k: v for k, v in fields.items() if isinstance(v, str)}


def check_registration(root: Path, project: dict[str, object]) -> None:
    meta = registration(root.resolve())
    if not meta:
        return
    market, language = str(project.get("market", "")), str(project.get("language", ""))
    ensure(market.upper() == meta["market"].upper() and compatible(language, meta["language"]),
           f"本项目登记为 {meta['market']} / {meta['language']}，当前选择为 {market} / {language}。"
           "请切回对应市场项目，核对译站、当地原表和采用版工作台。不要改写英文站或其他市场。")


def folders(root: Path, meta: dict[str, str], given: list[str] | None) -> list[Path]:
    entry = safe(root, Path("AGENTS.md"))
    lines = entry.read_text(encoding="utf-8-sig").splitlines() if entry.exists() else []
    result: list[Path] = []
    for i, role in enumerate(ROLES):
        name = given[i] if given else meta.get(role)
        if not name:
            refs = [m.group(1) for line in lines if role in line and re.match(r"^\s*[-*] ", line)
                    for m in re.finditer(r"`([^`]+)`", line)]
            ensure(len(refs) <= 1, f"{role} 路径不唯一，请用 --folders 指定四个目录")
            name = refs[0] if refs else f"网站架构资料/{i+1:02d} {role}"
        item = safe(root, Path(name))
        ensure(all(not x.is_relative_to(item) and not item.is_relative_to(x) for x in result), "四类资料需要分开登记")
        result.append(item)
    return result


def audit(root: Path, meta: dict[str, str], paths: list[Path]) -> dict[str, object]:
    market, lang = meta["market"].upper(), meta["language"].lower()
    language = {"de": "德语", "es": "西班牙语", "fr": "法语", "en": "英语"}.get(lang.split("-")[0], lang)
    guides = (
        f"用{language}产品名、买家叫法和同义词，在 Semrush Keyword Magic Tool 选 {market} 并筛语言，"
        "或在 Ahrefs Keywords Explorer 导出 Matching terms。保留原词，搜索量未知可留空。",
        f"用当地词找同业，打开首页、主营产品和询价页，核实主语言为{language}、业务及目标买家。"
        + ("优先看 .de，也收主语言为德语的 .com。" if market == "DE" and lang.startswith("de") else "")
        + "每行保存一家官网域名。",
        f"逐家输入域名，选 {market}。导出 Semrush Organic Rankings → Positions 或 Ahrefs Site Explorer → "
        "Organic keywords，保留关键词、自然排名及完整排名网址。",
        f"逐家输入同一域名，选 {market}。导出 Semrush 的 Top Pages（自然搜索）或 Ahrefs Site Explorer → "
        "Top pages，保留完整网址、整页词数和估算流量。")
    checks: list[dict[str, object]] = []
    peers: set[str] = set()
    for i, folder in enumerate(paths):
        seen: set[str] = set()
        pending: set[str] = set()
        warnings: list[str] = []
        count = 0
        found = False
        if not folder.is_dir():
            warnings.append("未找到目录。先确认资料是否登记在别处，已有文件可用 --folders 指定。")
        else:
            for f in sorted(folder.rglob("*")):
                if f.is_dir() or any(part.startswith((".", "~$")) for part in f.relative_to(folder).parts):
                    continue
                found = True
                name = f.relative_to(folder).as_posix()
                try:
                    ensure(safe(root, f).is_file(), "请核对文件路径")
                    for title, rows in tables(f):
                        label = name + (" / " + title if title else "")
                        try:
                            n, sites, notes, review = scan(rows, i, meta)
                        except ValueError as exc:
                            warnings.append(f"{label} · {exc}")
                            continue
                        count += n
                        seen.update(sites)
                        pending.update(review)
                        warnings.extend(f"{label} · {note}" for note in notes)
                except ImportError:
                    warnings.append(f"{name} · 读取 XLSX 需要 openpyxl，也可以从原工作簿另存 CSV。")
                except (ValueError, BadZipFile, CompressionError, KeyError, OSError, ParseError, csv.Error) as exc:
                    warnings.append(f"{name} · 请先核对原件。{exc}")
        if i == 1:
            peers = seen
        missing = sorted(peers - seen) if i >= 2 else []
        extra = sorted(seen - peers) if i >= 2 else []
        if extra:
            warnings.append("与 02 主机名不同，先核对别名、子域或名单范围，勿重复下载。")
        state = ("缺资料" if not found else "未读到有效行" if not count
                 else "有缺口" if missing else "待核对" if warnings or pending else "已读到数据")
        checks.append({"role": f"{i+1:02d} {ROLES[i]}", "path": folder.relative_to(root).as_posix(),
                       "state": state, "rows": count, "missing_hosts": missing, "other_hosts": extra,
                       "review_hosts": sorted(pending), "warnings": warnings, "how": guides[i]})
    return {"market": market, "language": lang, "checks": checks,
            "next": "先核对名单、别名和已有原件。只补确认缺少的资料，再复查。"
                    "若已有本版核对记录，直接接续。由当地需求与已译站确定工作台，再按确认范围优化。"
                    "行数只表示可读取，不证明已翻译、语种正确、调研完整或允许上线。"}


def render(report: dict[str, object]) -> str:
    lines = [f"目标市场 {report['market']} / {report['language']}"]
    checks = report["checks"]
    assert isinstance(checks, list)
    for check in checks:
        lines.append(f"{check['role']} · {check['state']} · {check['rows']} 行 · {check['path']}/")
        for key, label in (("missing_hosts", "未匹配到报表"), ("other_hosts", "名单外主机"), ("review_hosts", "待核实")):
            if check[key]:
                lines.append("  " + label + "  " + "、".join(check[key]))
        lines.extend("  " + note for note in check["warnings"])
        if not check["rows"] or check["missing_hosts"]:
            lines.append("  确认缺失后，" + check["how"])
    return "\n".join([*lines, str(report["next"])])


def main() -> int:
    parser = argparse.ArgumentParser(description="只读核对当地四类资料，按同行列出缺口。不会下载、改站或签发验收结果。")
    parser.add_argument("--project-root", type=Path, default=Path.cwd())
    parser.add_argument("--market", help="国家库，如 DE")
    parser.add_argument("--language", help="前台语言，如 de")
    parser.add_argument("--folders", nargs=4, help="按 01 至 04 复用本项目已有的四个目录")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = args.project_root.resolve()
    try:
        ensure(root.is_dir(), "请指定目标站项目目录")
        meta = registration(root)
        market = (args.market or meta.get("market", "")).upper()
        lang = (args.language or meta.get("language", "")).lower().replace("_", "-")
        ensure(bool(re.fullmatch("[A-Z]{2}", market) and re.fullmatch("[a-z]{2,3}(?:-[a-z0-9]{2,8})*", lang)),
               "先确认目标国家库和页面语言。未登记时用 --market DE --language de 指定，例如德国德语站。")
        check_registration(root, {"market": market, "language": lang})
        meta.update(market=market, language=lang)
        report = audit(root, meta, folders(root, meta, args.folders))
        print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render(report))
        return 0
    except (ValueError, OSError) as exc:
        print(f"无法核对资料。{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
