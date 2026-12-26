# 外贸 B2B On-page SEO Skill

群鱼学院 · `v2.17.0` · `$b2b-seo-onpage`

把已经分给某页的采购关键词，落实到搜索标题、首屏和各节内容。适合产品集合页、型号详情页、工厂首页、能力页和应用方案页。你可以只改一个标题，也可以按工作台安排整页或整站优化。

在独立小语种项目里按采用版排期分批操作。需要改结构却没有本版回执的页先备稿，保留页查原记录，已重构页查变更和前后台。来源、勾选或归属有变时先回架构复核。英文站单页和普通整站流程沿用原入口。

## 安装到 Codex

复制下面这段话发给 Codex。

```text
请用 $skill-installer 安装群鱼学院的外贸 B2B On-page SEO Skill。
https://github.com/QunYu-Academy/b2b-seo-onpage/tree/v2.17.0/skills/b2b-seo-onpage
请核对版本是 2.17.0，安装完成后告诉我如何调用。此次只安装。
```

离线安装时，下载并解压 ZIP，把整个 `b2b-seo-onpage` 文件夹放进 Codex 使用的用户 Skill 目录。内置安装器默认使用 `~/.codex/skills/`，配置了 `CODEX_HOME` 时使用该目录下的 `skills/`。安装后可打开新会话，用 `$b2b-seo-onpage` 调用。[安装 ZIP](https://github.com/QunYu-Academy/b2b-seo-onpage/releases/download/v2.17.0/b2b-seo-onpage-2.17.0.zip) · [SHA-256 校验文件](https://github.com/QunYu-Academy/b2b-seo-onpage/releases/download/v2.17.0/b2b-seo-onpage-2.17.0.zip.sha256)

本 Skill 可独立安装。处理脚本使用 Python 3.11 或更新版本的标准库。查表时如需直接读 XLSX，可选装 `openpyxl`，也可以用原表另存的 CSV。搜索和竞品实访可使用当前环境中获准访问的浏览器及已有数据；实际保存 WordPress 内容时，使用该站自己的 WordPress Builder Harness 和相应编辑权限。

已安装旧版时，先让 Codex 核对安装位置与本机改动，备份后再升级。

## 做独立小语种站时

英文站完成后，用[小语种市场与建站规划](https://github.com/QunYu-Academy/b2b-seo-local-market)在新项目做好已译站 A。由[网站架构](https://github.com/QunYu-Academy/b2b-seo-site-architecture)根据当地四类原表交需求 B，融合成唯一采用版 C。先按差异修改结构并回读，再使用本 Skill。已译且结构合适的原页可只选 SEO。

```text
请用 $b2b-seo-onpage 在德国站读当前采用版 C、差异报告与重构回读，列出本轮已选 SEO 的页面。
先示范一页。读它的主词、词号、模块和相邻页边界。用 01 补德语说法，02 选可比同行，
03 查具体排名网址的词，04 查该页覆盖，打开同类实页，再核本厂供货证据。
给出原文、依据、取舍、德语稿、中文理由和页面落点。换主词或改页型的建议退回网站架构。
```

Codex 先在 `site-queue`、再在逐页 `architecture-page` 命令上使用同一份 `--fusion` 差异报告。改过采用版或选页后重新读取。[逐页取词、查竞品和验收](skills/b2b-seo-onpage/references/commercial-page-workflow.md#page-evidence)

### 直接复制给 Codex

**全站优化**

```text
用 $b2b-seo-onpage 接手德国站。先核对德语译站、德国 01–04、已采用的德国工作台和差异报告。
缺表就说清缺哪家、去哪里导、放在哪。还没定架构就告诉我从哪一步补。
按本轮选中的全部 SEO 页面批量优化德语标题、H1、正文、规格和询价入口。
保留页先核对原记录，结构没完成的页只备稿。只在获准的目标环境保存，回读前后台，列出未完成项。不要改英文站或发布。
```

**只优化新增页**

```text
用 $b2b-seo-onpage 只优化德国工作台本版新增且勾选 SEO 的页面。
结合德国四类资料、页面归属和可公开的产品事实优化德语文案。
缺建页回执先备稿。只对获准的新页保存和回读，不改其他页。没有符合条件的新增页就告诉我。
```

[按缺口补表和接续](skills/b2b-seo-onpage/references/local-market-intake.md) · [仅新增页的 --new-only 用法](skills/b2b-seo-onpage/references/commercial-page-workflow.md#local-market)

## 开始前准备什么

| 什么情况下 | 给 Codex 什么 |
| --- | --- |
| 已有网站架构工作台 | 打开该网站项目，提供工作台链接或页号。想优化整站时，在工作台勾选「安排优化」 |
| 已有关键词和页面规划表 | 提供当前 URL 或草稿、页面规划、关键词分组、行业词库及原始排名或 Top Pages 数据 |
| 先试做一页 | 提供目标 URL 或草稿、已定主词、国家或地区、语言，以及可确认的企业和产品资料 |
| 优化已上线的页面 | 如有 Google Search Console 数据，附同一 URL 的查询导出，方便复查已带来展现的采购用语 |

企业资料至少说明本页产品范围和可公开的供货条件。只有部分型号支持的工艺、MOQ、证书、交期等，应能查到针对这些型号或订单的依据。已有 `AGENTS.md` 登记的词库、工作台和竞品原表可以直接复用。[怎样从架构取回单页资料](skills/b2b-seo-onpage/references/architecture-to-page.md)

## 三条可直接用的指令

只改标题时，说明页面和已选主词。

```text
用 $b2b-seo-onpage 优化【URL 或页面稿】的 SEO Title。
主词是【关键词】，目标是【美国、英文】，行业词库和真实供货条件在【文件或目录】。
核对可比同行的同类型页面，并对照本站上级和同级页。
请给一个推荐标题和一句理由。
```

做完整单页时，要求看得到可直接替换的稿件。

```text
用 $b2b-seo-onpage 做【页面 URL 或页号】的整页优化。
优先读取当前网站的架构工作台和行业词库。核对这页的主词、分组、章节及竞品实际排名 URL。
请给 SEO Title、主 H1、首屏副标题或导语、相关 H2/H3 和完整替换段落。
请在覆盖表里标出每个采购词实际由哪个位置回答，列出需要我补充的业务资料。这次只交稿。
```

按工作台实施时，写清目标环境和范围。以下示例授权更新本地 WordPress。

```text
用 $b2b-seo-onpage 优化【工作台地址】里勾选「安排优化」的页面。
用此站已绑定的 WordPress Builder Harness，把核准内容保存到【本地站点地址】。
请逐页重开后台记录，回读实际前台的 Title、H1 和改后的段落。
把原句、改后内容、实际编辑位置和对应回执交给我，并更新同一版工作台。
```

## 页面上的关键词怎么安排

1. 先确认这一页面向哪类采购需求，以及哪些关联词已经分给其他页面。对照同市场、同页型的同行实际 URL，保留采购词的完整说法。
2. 首页、集合页和型号详情页的 SEO Title 与主 H1，都写清页面的品类及有业务依据的 B 端属性。型号页保留型号身份，集合页用整组商品共有的条件。
3. 用正文回答标题里的承诺。比如企业所有软壳工装都可在胸口或袖部绣标，标题可写 `Custom Softshell Work Jackets with Embroidered Logos`，小节交代绣标位置、报价所需图稿和分尺码数量。如果只有某个型号支持，就把条件放到该型号的内容中。
4. 逐页核对标题、原有准确段落和新稿。词库查不到组合搜索量时，指标保留为空，仍可用实际交易方式与同行页面判断表达是否合适。[采购词在页面中的放法](skills/b2b-seo-onpage/references/query-placement.md)

本 Skill 会读取工作台已确认的合并词与目标小节。例如「3 吨挖掘机」独立页暂缓，当时已确认转入「小型挖掘机」页机型对比小节的词会跟到该节。随后新增的词随下一次页面决定处理。已有正文准确回答企业补充的需求时，可以用实际原句登记「已核对」。[工作台版本与进度](skills/b2b-seo-onpage/references/workbench-progress.md)

## 交付与验收

| 文件或状态 | 先看什么 |
| --- | --- |
| `onpage-review.md` | 改稿入口，查看建议、理由、证据与资料缺口 |
| `page-copy.md` | 按用户阅读顺序查看最终保留及替换的文字 |
| `keyword-coverage.xlsx` | 输入一个采购词，找到实际位置、答案、来源和可用状态。商业页另有 Title 与 H1 检查 |
| `page-changes.csv`、`plan.json` | 核对逐项改动、原文、改稿和证据 |
| 已核对、已优化、已发布 | 已核对有当前页的原句证据，已优化有修改及回读，已发布有指定站点保存和前台回读 |

实际更新 WordPress 时，先找到当前页面的真实记录、字段或模板。保存后重开同一记录，再从当前地址核对实际输出。整页改稿、站点回读和搜索或询盘表现各有对应证据。[与 WordPress Builder Harness 协作](skills/b2b-seo-onpage/references/wordpress-harness-handoff.md) · [产出文件与本地命令](skills/b2b-seo-onpage/references/data-and-commands.md)

## 继续完善网站

需要先决定建哪些页面，用网站架构规划 Skill。内容保存后，想找站内哪些旧段落适合指向这个页面，用网站内链优化 Skill。[群鱼学院网站架构规划 Skill](https://github.com/QunYu-Academy/b2b-seo-site-architecture) · [群鱼学院网站内链优化 Skill](https://github.com/QunYu-Academy/b2b-seo-internal-links)
