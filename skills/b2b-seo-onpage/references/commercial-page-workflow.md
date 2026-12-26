# 从网站规划到上线页面

## 整站和单页怎样开始

| 用户交给 Codex 什么 | 会得到什么 |
| --- | --- |
| 当前网站项目，或已采用的架构工作台 | 从 `pages.csv` 和 `content-plan.csv` 取出这个站、市场和语言的全部规划页。从支持 SEO 勾选的工作台筛出已请求且可处理的页，在 `site-queue.csv` 记录每页的改稿、实际保存位置、前台链接和待处理原因。 |
| 一个已有或刚新增的 URL | 优先匹配该 URL 的规划行，复用它的词组和模块。有页面但尚未列入工作台时，读取真实产品、父类和相邻页的选词，用同站词库和可比同行提出本页主词。覆盖表注明归属为本次建议。 |

从网站项目运行 `site-queue --project-root <项目> --out <新目录>` 。也可给 `--source <工作台>/index.html` 或整个目录。HTML 是工作台入口，与它同目录的索引和表格提供逐行数据。工作台有多种市场、语言或真假数据时，按目标项目选定一份。自动发现读取网站 `AGENTS.md` 中同范围的采用版。只有一份匹配草案且已勾选时，可从那份草案继续；只勾建页时可查资料，SEO 队列为空。

当范围是整个现网站，Codex 用已有 Harness 读取站内已发布、可优化的公开页面与记录，把清单通过 `site-queue --site-inventory <实际页面.csv>` 与工作台对照。这张表由实施方生成，列为 `url,page_type,cms_record,status`，可加 `market,language,page_name`。页型取实际页面用途，记录写对象类型与 ID（例如 `page:24`）。清单只列对外页面，媒体附件、后台接口和内部搜索页不列入。规划行缺失的同站页面可单独具名优化，保留其他页的词组归属。启用独立 SEO 勾选时，整站执行仅纳入工作台已选择页。重复网址、同记录多网址或页型冲突标待核。已安排建页并要求 SEO 的页面可以先改稿，待实际页面建成后再回读发布结果。

每页运行 `architecture-page --project-root <项目> --page-id <编号> --out <页目录>` 。指定网址时用 `--url <URL>`。确认目标网址属于该站、但尚无规划行时，加 `--allow-unplanned`。先搜索已有清洗词库、逐词归属、可比页面、该 URL 的排名明细和 Top Pages。原始导出用来补缺或复查。Top Pages 的页面流量和逐词排名各自保留来源。全站复用同品类、市场和页型的同行观察，每一页单独核产品事实、承接范围和落点。

## 怎样给主词补上采购属性

保留上游已定的产品主词，检查它是否含采购表达，另外记下本页可采用的品类词形、供货方式和依据。例如主词是 `mini excavator`，先查 `mini excavator supplier` 和 `mini excavator manufacturer`。分别看目标市场里靠前、可比的约五家外贸 B2B 独立站，看产品页对型号、供货对象和订单方式怎样措辞。只要是找同行的线索，即使工具查不到搜索量也可以研究；把数值留空。实际查询、同行用语、企业资料分别回指来源。

首页、产品集合页、产品详情页的 **SEO Title 与主 H1 每处都要有本页品类和至少一项有企业依据的 B 端表达**。首页写主营范围，集合页写全系列成立的条件，详情页同时保留型号或具体款式。两处可用不同的自然说法。About Us 可以说明企业身份和依据，服务页写真实服务范围，文章围绕读者的问题组织。

| 虚构业务条件 | SEO Title | 主 H1 |
| --- | --- | --- |
| 工厂自产定制玻璃瓶，首页代表该业务 | Custom Glass Bottle Manufacturer · Example Glass | Custom Glass Bottles for Brands |
| 这组手机壳都可定制图案，接受批发订单 | Custom Phone Cases for Wholesale Orders | Custom Printed Phone Cases |
| 这款挖掘机只向经销商供货，企业是供应商 | EX20 Mini Excavator for Dealers · Example Equipment | EX20 Mini Excavator for Distributors |

每种说法都要覆盖该页的产品和订单。`custom` 表示定制，`customer` 表示客户。`bulk orders` 表示批量订货，规格表里的 `bulk density` 表示堆积密度。`factory automation` 指工厂自动化。通过同行导航或域名看到 Factory 可以启发检索，企业订单条款、产品目录、可核实的生产资料都可作为本方证据。只有本企业的适用证据才能支持“我方是制造商”。证据不足时先查产品目录、企业资料和订单条件，能证实企业供货就可选择 supplier 或真实交易方式。仍不能确认时，该页保留待核状态，整站继续处理其他页。

一个词已经把订单说清，就不用再串同义词；第二个词能说明另一项真实条件时可以加入。例如 `Custom Phone Cases for Wholesale Orders` 同时说明了可以定制、可以批量订货。其他条件可以在副标题、H2 和对应该节的正文说明。Google 的系统会理解相关词，并可能依据可见主标题等内容生成搜索结果的标题链接。团队使用双标题检查来表达企业能接什么订单。[搜索入门指南](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) · [标题链接指南](https://developers.google.com/search/docs/appearance/title-link)

## 写到实际页面里

从工作台读出本页词组、模块、设计字段和该型号的产品属性。对照现有页面，把每个小节定为保留、重写、补充或待核。原先 AI 生成的描述泛泛时可以重写首屏与整段正文。例如“高品质手机壳”可换成买家如何选择材质、可印哪些位置、询价时提交什么文件。只有企业资料支持的部分才写入公开稿。保留现有有效产品关联、图片、表单、型号参数和已经有价值的查询。覆盖表指向最终稿里实际回答该需求的模块和原句。

沿用 `plan.json` 的 `focus.primary_keyword` 和 `claims`。在完整商业页稿中加以下片段。`claim_id` 指向本企业可公开且适用于该页的事实，例如可定制印刷、确实接受批发订单。批准状态沿用原资料。客户只提供内部模拟时，即使写出的标题很好，也仍要留在模拟交付中。

```json
{
  "commercial_headings": {
    "page_type": "category",
    "category_terms": ["phone case", "phone cases"],
    "modifiers": [
      {"phrase": "custom", "claim_id": "logo-printing"},
      {"phrase": "wholesale", "claim_id": "trade-orders"}
    ]
  }
}
```

`category_terms` 填真正的品类词形，勿填品牌、裸型号或包含采购词的整串标题。记录对应语言和实际表达。行业用语和其他语言可在 `modifiers` 中提供自然短语，同时用 `kind` 标记 `supplier_role`（供方身份）、`order_type`（接单方式）或 `trade_buyer`（企业客户），例如 `{"phrase":"for brands","kind":"trade_buyer","claim_id":"brand-orders"}`。检查结果记录实际词和依据，编辑负责判断该企业事实能否支持这句话。

```sh
python3 onpage.py check-plan --plan plan.json --evidence before/page-evidence.json \
  --architecture-page inputs/architecture-page.json --require-b2b-headings --out draft
python3 onpage.py compare --plan plan.json --after after/page-evidence.json \
  --architecture-page inputs/architecture-page.json --reviewed-headings draft/commercial-headings.json \
  --require-b2b-headings --out readback
```

两个命令分别检查改后拟稿和另行采集的页面。`commercial-headings.json` 列出原主词、里面已有的采购表达、两个位置的完整文本、采购词、事实编号和待核原因。整页的 `keyword-coverage.xlsx` 另有「SEO Title 与主 H1」工作表，可直接查看两个位置的最终文案和企业依据。声明 `commercial_headings` 后，未通过就以退出码 2 返回并保留报告。旧版计划加 `--require-b2b-headings` 同样执行严格检查。保留的旧 H1 和保留的 Title 也要检查。用户只要一个字段时尊重本次写入范围，并说明另一处的实况。

## 用 WordPress Builder Harness 实施

用户已指定项目、环境和实施范围时，在同一次任务继续调用该站的 `wordpress-builder`。Content 更新对应记录的 SEO 插件字段、H1 源字段、ACF 或正文并重新打开。新增单页内容优先使用已有模块，确有模板或字段绑定缺口再由 Design 处理。Delivery 读取同一环境的实际 URL，保存新的快照，再核标题、正文、原有产品和询价入口。按站点已有的写入授权推进整批，记录冲突、缺证和失败的具体页，继续完成可处理的页。[WordPress 实施流程](wordpress-harness-handoff.md)

正式工作台用[共享写回流程](workbench-progress.md)记录对应版本和页面的实际结果，包括现有正文已核对、改稿已保存，以及发布后已回读。把每页的实际结果也写回本轮 `site-queue.csv`。`progress` 使用 `drafted`、`saved`、`verified` 或 `blocked`；`cms_record` 记录对象类型和 ID，后两列分别引用后台及前台回读。只有同一版本已保存并在目标环境读回，才标记 `verified`。线上首次建页按用户授权的范围处理。规划了但站上尚无记录且只授权优化现有页时，交出可用稿并记明原因。重试从已有队列继续，先检查原记录和上次回执，避免重复建页或覆盖刚发生的编辑。

<a id="local-market"></a>
## 目标语站接续与新增页范围

先按[独立目标站的补数与接续方法](local-market-intake.md)核对进度。缺当地工作台先定位未完成的环节。已登记独立项目的工作台交接使用 `--project-root` 和 `--fusion`。如只是读用户提供的文本，可单独用 `inspect`。

同版全站任务与仅新增页任务二选一。仅新增页运行下面的命令。它会先验证采用版全部 SEO 选择，再按 `create` 筛选，原记录上改过结构的 `update` 以及 `keep` 都留在本轮之外。结果为空时说明没有符合条件的新增页，不自动扩大范围。只做某一页可按用户指定页号另行读取。

```sh
python3 "<On-page>/scripts/onpage.py" site-queue --project-root . --fusion C-差异.json --new-only --out SEO-仅新增
```

例如德国 CNC 站保留了铝件页、调整了车削页、又新增五轴加工页。仅新增页任务只处理五轴加工页。按 `site-queue.csv` 选出的页号继续用同一报告读取 `architecture-page`。无本版建页回执时先写草稿。回执齐备后重取页面和审阅材料。交回进度前再次校验同版差异、项目、来源和回执，已变则重读。

## 目标语商业页

<a id="page-evidence"></a>
### 从 C 的一个页号找到本页能用的词

按本轮结构任务核验实际网址与内容。新建页须有可读的目标记录，保留页检查原记录。可先整理待建页的文案，标明尚未实施。以下命令由 Codex 在目标项目根运行，替换路径与真实页号，使用新的输出目录。

```sh
python3 "<On-page>/scripts/onpage.py" site-queue --project-root . --fusion C-差异.json --out SEO-本轮
python3 "<On-page>/scripts/onpage.py" architecture-page --project-root . --fusion C-差异.json --page-id C01 --out SEO-本轮/C01
```

读单页的 `keyword_inventory.candidates` 时先看 `planning_restrictions`。`exclude` 给学员写「已排除」，例如只售不租的企业排除 `Minibagger mieten`。`defer` 写「暂缓」，列出缺少的依据。两者保留原行、原因并进入 `review`，不推断另有承接页，不直接放回正文。仅当原工作台确有其他归属时才说「分给其他页面」。边界有误先交回网站架构。

先用 `fusion-scope.json` 向用户分组。`draft_only` 是已排 SEO 但结构尚无同版回执的页，先备稿，待 Builder 从目标环境核实并记录。`check_existing` 是结构未动的原译页，查目标后台原记录。`check_rebuilt` 有本版结构回执，再对照回执打开实际页面，核记录、字段和询盘落点。`waiting_for_selection` 是尚缺承接页或建页选择的需求，交回架构。任何 `issue` 优先处理。以上分组都不证明已完成实际操作。`source_hashes_checked` 为假时是旧报告，人工核文件或由架构重新生成。报告中 A、B 或对照表的摘要变化，先查哪些页面的需求或归属变了。

例如 C01 原记录需新增比较区，没取得本版回执时先不保存优化。C02 沿用原型号页且已排 SEO，直接查原记录。C03 为必要询盘页且未排 SEO，只测试可达性。一个页面的阻塞不阻断其他可处理页面。

前者生成 `site-queue.csv` 和 `fusion-scope.json`。后者在 `architecture-page.json` 的 `fusion.page` 带出本页复用记录、B 需求与依据，`page` 与 `keyword_decisions` 提供最终页和逐词去向，`project_context` 中有可取得的模块、可比页面、整页流量和原件状态。优先使用本版已登记的数据，核对缺口和变化再回到原件。脚本不会自动浏览网页、补付费报告或审批企业声明。

| 这一页要查什么 | 动作 | 遇到冲突怎么办 |
| --- | --- | --- |
| C 分给谁 | 核对最终 URL、主词、采购任务、主辅词、指定模块、改前原文和邻页。看合并后的实际承接页 | 同一购买任务已归别页就指向它。若主词或页型不对，带证据退回架构 |
| 01 当地叫法 | 按本页产品和本地词号回查原词、同义表达、规格与采购修饰。需要时加 `--library-term` 定向查漏 | 缺量保留未知。新增表达须符合本页任务与原有归属，排除词不复活 |
| 02 选可比页 | 先按国家、产品、厂商或经销商角色，再筛相同页型。阅读实际落地页标题、分区、参数、询价方式 | 经销商称谓和厂家身份各核实。不同角色可作表达线索，不能直接借用对方承诺 |
| 03 查同一网址的词 | 读这些具体竞争页面的自然排名词与位置。换一批样本时逐条传 `--peer-url`，按需要用 `--ranking-date` 固定时间 | 逐项分为本页已覆盖、本页补写、其他页、暂缓、排除。网址不匹配就查原表，不拿整个域名的词来填 |
| 04 看整页范围 | 同域、同国家库、同范围日期和完整网址核对整页自然流量、排名词数，判断是否漏了一个重要购买问题 | 优先复查重要页面。缺 04 只标未知。整页估算不分摊到词，不作订单或本厂能力依据 |

课堂示例中，A01 的 `Minibagger für Händler` 是译后原文。C01 主词 `Minibagger`，B01 任务是经销商选型。03 同行甲的类目还排 `Minibagger Hersteller`，本厂生产证明成立时可拟 Title `Minibagger vom Hersteller`，渠道成立时 H1 可用 `Minibagger für Fachhändler`。证据不足就去掉相应承诺。首屏讲供货对象，选型区说明重量口径，链接到 C02 的真实配置和 C03 的询价。C02 不再争类目词，核对型号、工作重量与运输重量。纯销售企业排除租赁。上述为模拟。

给学员逐页交原文、证据、保留或修改理由、目标语稿和实际字段。覆盖 Title、描述、主 H1、首屏、章节、选型表、内链和询价。用 `check-plan` 对照本页输入，按授权写入后 `compare` 独立回读。若出现词归属变动，先回到架构更新选择、差异和简报。标题的语言及简洁性参考 [Google 标题说明](https://developers.google.com/search/docs/appearance/title-link)。

从 A 的可编辑原文和当前预览出发，先核已采用的 C。在目标站根目录运行 `python3 "<On-page>/scripts/onpage.py" site-queue --project-root . --fusion C-差异.json --out SEO-本轮`。差异报告由网站架构 Skill 的 `fusion.py` 从该站 A、B 和采用版 C 生成。多站点项目另加市场、语言和模式。沿用旧版单页流程的站点无需补造新报告。

- 对照 `site-queue.csv` 和 `fusion-scope.json`，核对采用版本、页号、网址、实际记录和 SEO 选择。报告仅提供复用线索，不证明目标已写入或已发布。临时站域和正式域应有独立映射。报告过期就先重新生成，不能绕回草案。
- `keep` 可在已核可读的目标页直接优化。`create` 与 `update` 先查本轮 Builder 保存回执，重开目标记录并核前台后再实施。未落地可按请求先交稿，不能按旧网址写入。合并、拆分时按 C 的承接页和模块重新分词，原网址的历史词量不搬给新页。
- 原译文与当前人工修订都要读。逐项给出原文、当地查询证据、企业事实、建议稿与实际落点。已有准确答复可核对保留，分开记录译完、已核、已优化、实际发布与收件。


1. 对照目标站项目与采用版的 country/market、language、页号、主词、辅助词和页面职责。保留原查询及变体，按自然语序写到有答案的位置。“Maße”和“Masse”分开审核。“1,7 t”保留数字、单位和原始字段，不能自行改成运输重量。无搜索量的产品事实仍可服务选型。
2. 德语示例以 Minibagger 为品类。有本企业可公开的生产商证明才能使用 Hersteller。Title 可用 `Minibagger vom Hersteller | Marke`，H1 可用 `Minibagger für Fachhändler`，后者需另有经销供货依据。按钮 `Angebot anfordern`。把每种使用过的采购身份逐条连回 claim_id 和 source_ref。
3. 在 `language=de`、`de-DE` 等德语计划中，经审阅确认的连写词可在已有 `commercial_headings.modifiers` 中放 `{"phrase":"Hersteller","kind":"supplier_role","compound_category":"Minibagger","claim_id":"factory"}`，并在 `category_terms` 声明 Minibagger。只识别完整连写词 Minibaggerhersteller。没有声明、来源、公开许可或词界时保留待复核。复杂屈折、连字符和其他语言用实际出现的短语和独立证据，不拆任意子串。
4. 核对目标语 CMS 字段、实际标题和唯一主 H1，再逐一查看桌面与移动导航、表单提示、附件和邮件。页面发布与表单收件分别给证据。多个项目内容相似时，回执必须来自当前目标。
