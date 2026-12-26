# 接手一个独立小语种站

先说清楚客户已经完成什么、还差什么、下一步会得到什么。用项目里的真实站名、页名、域名和路径。只盘点就停在清单。没有授权时不登录付费账户、不消耗额度、不写站。

## 从现有进度接着做

| 已有成果 | 接着做什么 | 交付给客户看什么 |
| --- | --- | --- |
| 只有英文站 | 读英文 01–04、采用版架构与实际站点的对应关系。确认产品、买家、目标国家与主语言。在独立项目登记目标站和当地四个目录 | 英文来源、实际网址、目标项目和仍缺的英文交接项。未建的英文规划页只作候选 |
| 已有独立项目，翻译未核完 | 由 `b2b-seo-local-market` 协调全站翻译。核可编辑页面、模板、导航、页脚、表单提示和链接。对照源页面 ID 与译站记录，保留手工改稿 | 已核的目标语预览 A。列出缺译项与暂缓理由。英文项目只读 |
| 已有全站译稿 A | 查当地的 01–04。先复用已核原件、词库和来源记录。用当地买家叫法、搜索结果、同行页面及企业事实判断采购需求 | 哪些问题在当地需要回答、证据来自哪里。缺资料时先交有依据的部分 |
| 当地需求 B 已有，最终架构未定 | 用网站架构 Skill 对照英文架构、A 的真实记录和 B。逐项说明保留、调整、新增、拆并或暂缓的原因 | 独立的目标站工作台 C。让客户看清受影响的页面、结构任务和 SEO 选择 |
| C 已采用 | 按同版差异在 A 上安排建站工具批量调整。先检查菜单、层级、模板、链接、语言设置、表单和预览网址，再交 On-page | 每页真实记录、结构回执、本轮 SEO 范围。原页不动结构时可先校对原页 |
| 结构已就绪 | 按确认的全站范围或仅新增页执行 On-page。登记复核、备稿、已保存、前台已验证及阻塞原因 | 核对当地原文和询价路径，交付未解决项。发布和开放索引另按授权 |

已有采用版时，先核版本和来源变化。只更新受影响的结论。已有翻译直接核对，不重译。客户单独要求当地研究时可先交 B，缺 A 的情况下不推断可写入的目标记录。只装了当前 Skill 也能查表。需要另一个 Skill 时，说明该交给它的具体成果和接续动作。

## 先查文件，再请客户补资料

在目标项目根运行。命令里的路径由 Codex 换成实际路径。已有 `.b2b-market.json` 时可省去国家库和语言。无登记时从已确认的项目范围取值，下例仅用于德国德语站。

```sh
python3 "<当前 Skill>/scripts/local_check.py" --project-root . --market DE --language de
```

脚本先读项目登记，按需识别 `AGENTS.md` 的目录或常规目录。非标准目录用 `--folders "目录01" "目录02" "目录03" "目录04"` 指向本项目实际位置。支持 CSV、TSV、单列域名 TXT 和装有 `openpyxl` 时的 XLSX。可加 `--json`。不移动文件。退出 0 表示已完成盘点，逐项看缺口。原件在项目外、混合表头、截图、导出限额、零结果等另核，保留可验证证据。

| 缺的资料 | 给客户的具体操作 | 保存和复查 |
| --- | --- | --- |
| 01 产品种子词拓词表 | 用目标语产品名、当地别称分别查 [Semrush Keyword Magic Tool](https://www.semrush.com/knowledge-base/en/articles/18179593-how-to-use-the-keyword-magic-tool)，选目标国家库并筛语言。或在 [Ahrefs Matching terms](https://ahrefs.com/academy/how-to-use-ahrefs/keywords-explorer/matching-terms) 选目标国家并核对词语 | 导出原词及可得指标。说明用过哪些种子词，缺哪个补哪个 |
| 02 同行网站名单 | 让 Codex 用当地查询逐站打开首页、产品和询价页，核实主语言、实际主营、客户和可比范围。德国优先看 .de，德语主营的 .com 也可收。只凭后缀或一个 /de/ 页面不足以入选 | 保留域名、范围、角色和依据。企业注册地与目标市场分开。英语主站的德语专区可单列作参考 |
| 03 竞品排名关键词 | 用 02 已核实的域名，选目标国家，在 [Semrush Organic Rankings 的 Positions](https://www.semrush.com/knowledge-base/en/articles/18178917-organic-rankings-positions-report) 或 [Ahrefs Organic keywords](https://ahrefs.com/academy/how-to-use-ahrefs/site-explorer/organic-keywords) 导出 | 看每个原词的排名和完整落地网址。多家同行的来源分别留存 |
| 04 竞品 Top Pages | 对同一家、同范围和国家库，在 [Semrush Top Pages](https://www.semrush.com/knowledge-base/en/articles/18184338-top-pages) 选自然搜索，或用 [Ahrefs Top pages](https://ahrefs.com/academy/how-to-use-ahrefs/site-explorer/top-pages) 导出 | 保留完整网址、整页词数和整页估算流量。用 03 的具体网址找对应页面 |

德国示例用 Germany / DE 和德语 de。国家库与语言分开选，西班牙语也可能面向美国。域名方案沿用项目决定。[Google 说明了域名和目标地区的关系](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)。有多语言等价网址时按[本地化版本说明](https://developers.google.com/search/docs/specialty/international/localized-versions)检查映射，缺对应页时不凭空配对。

按目标市场相关自然流量从高到低处理已筛过的同行，流量未知的放在待核清单。获准批量下载时逐家只取缺报表，保留国家库、语言、日期、筛选范围和原件。未经授权或工具受限时说明手动导出方法。缺失指标留空，实际 0 保留。表内无市场或语言列时用导出记录、原词和实页复核。别名、子域、重定向、混合工作簿和已核零结果先核实，避免重复下载。盘点脚本只按主机名和列值初查，不判断企业是否合格或整站是否完整。

## 回复示例（模拟）

> 德国站已经译好。01、02、03 都能用，04 还缺 werk.example 的页面报告。请在 Semrush 打开这个域名，选择 Germany，进入 Top Pages 并筛自然搜索。导出含网址、词数和流量的 CSV，放到 `网站架构资料/04 竞品 Top Pages/`。补好后告诉我「继续」，我会用排名网址核对该站哪些页面值得参考。其他同行不用重下。

只报与本次任务有关的缺口。缺一份同行报告时，可以先做其他有依据的页面。资料补回后，重查受影响的域名、词和页面，不重新要求四份全套资料。
