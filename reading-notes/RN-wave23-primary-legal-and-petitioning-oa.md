---
id: RN-wave23-primary-legal-and-petitioning-oa
type: reading-note
scholar: SCH-eu-legislature-2024
work_title: "Regulation (EU) 2026/1744 (Digital Omnibus on AI, OJ L 2026/1744) & Mobley v. Workday, Inc. Order Granting Preliminary Collective Certification (N.D. Cal. Doc. 128, May 16, 2025) — Wave 23 Primary Legal & OA Extraction"
publication_year: 2026
source_tier: S
local_sources:
  - "sources/primary/eu_2026_1744_digital_omnibus_ai/ch00_pages_1-25.md"
  - "sources/primary/eu_2026_1744_digital_omnibus_ai/ch01_pages_26-41.md"
  - "sources/primary/mobley_v_workday_2025_collective_cert/ch00_pages_1-20.md"
related_claims:
  - CLM-wave23-eu-2026-1744-high-risk-postponement-and-grandfathering
  - CLM-wave23-mobley-2025-vendor-agency-and-csm-recommendation-scope
  - CLM-wave23-mobley-2025-scale-immunity-rejection-and-equal-footing-standing
updated_at: "2026-11-30"
---

# 精读札记：Wave 23 一手法政与开放获取文献抓取、全文提取与逐段拆解（欧盟 2026/1744 条例官报 & *Mobley v. Workday* 初步集体认证令）

## 一、本批四份愿望单文献抓取与提取总账

本轮以 `source-extractor + close-reader` 角色对愿望单 4 份高价值官方/OA 文献实施直链核查、PDF 下载验证（`file` 命令逐一核验非 HTML）与 `scripts/extract_book.py` 规整提取：

| 愿望单编号 | 文献名称 | 核查到的官方/OA 直链 | 下载与提取状态 | 本地归档路径 |
| :--- | :--- | :--- | :--- | :--- |
| **W-117a** | EU `Regulation (EU) 2026/1744`（Digital Omnibus on AI，2026-07-08 通过，2026-07-24 刊登官报 L 系列） | EUR-Lex PDF 端点（`https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202601744`）返回 `HTTP 202` WAF 挑战；经欧盟出版物局 Cellar SPARQL 定位到官方英文 PDF/A-2a 实体直链 `https://publications.europa.eu/resource/cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1.0006.01/DOC_1` | **成功**（`HTTP 200`，`1,121,625` 字节，PDF 1.7，总 41 页 / 2 章 / `152,092` 字符） | `inbox/batch-l/eu_2026_1744_digital_omnibus_ai.pdf` -> `sources/primary/eu_2026_1744_digital_omnibus_ai/`（`tier: S`） |
| **W-117c** | *Derek Mobley v. Workday, Inc.*（`N.D. Cal. 3:23-cv-00770-RFL`, Doc. 128, May 16, 2025, Judge Rita F. Lin） | CourtListener RECAP 官方卷宗 PDF：`https://storage.courtlistener.com/recap/gov.uscourts.cand.408645/gov.uscourts.cand.408645.128.0.pdf` | **成功**（`HTTP 200`，`320,628` 字节，PDF 1.7，总 20 页 / 1 章 / `48,941` 字符） | `inbox/batch-l/mobley_v_workday_2025_05_16_preliminary_collective.pdf` -> `sources/primary/mobley_v_workday_2025_collective_cert/`（`tier: S`） |
| **W-117b** | New York State Comptroller Audit `2024-N-6`（2025-12-02，NYC Local Law 144 执法审计） | 公告页 `https://www.osc.ny.gov/state-agencies/audits/2025/12/02/enforcement-local-law-144-automated-employment-decision-tools`；核实官方 PDF 直链为 `https://www.osc.ny.gov/files/state-agencies/audits/pdf/sga-2026-24n6.pdf` | **受阻（未写入无效 HTML）**：`osc.ny.gov` 全站启用 Cloudflare 交互挑战（`HTTP 403`, `cf-mitigated: challenge`），Internet Archive 处于临时离线状态，公开搜索未发现第三方 PDF 镜像 | 暂留用已有卷宗 `sources/web-archive/ai-hr-surveillance-and-trajectory-capture-2026/2023-2026-nyc-local-law-144-comptroller-enforcement-audit.md` |
| **W-090** | Richard Huzzey & Henry Miller (2020), "Petitions, Parliament and Political Culture: Petitioning the House of Commons, 1780–1918", *Past & Present* 248: 123–164 (`doi:10.1093/pastj/gtz061`) | 经 OpenAlex / Unpaywall / CORE 核实 3 个 OA PDF 端点：OUP (`https://academic.oup.com/past/article-pdf/248/1/123/33558651/gtz061.pdf`)、Durham Research Online (`https://durham-repository.worktribe.com/preview/1315157/29543.pdf`)、CORE (`https://core.ac.uk/download/578100067.pdf`) | **受阻（未写入无效 HTML）**：上述三处 PDF 端点均对非浏览器 HTTP 客户端返回 `HTTP 403`（Cloudflare 挑战），Internet Archive 临时离线 | 待本地浏览器手动下载后入库 `inbox/batch-l/` |

> **信源升级说明**：本库此前关于欧盟高风险人事 AI 延期与 *Mobley v. Workday* 初步认证的记录（`CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture`）依赖 `sources/web-archive/` 二手卷宗与索引摘录。本轮获得两份 **S 级官报与联邦法院原件 PDF** 后，不仅逐字核实了既有核心日期与定义，还发现多项原卷宗未曾披露的关键法律机制（如欧盟“型号级祖父豁免”、AI 素养义务降级、`Agentic AI` 合格评定代码 `AIH 0401`，以及 Workday 案中“11 亿份被拒申请”规模抗辩遭驳回与“平等竞争机会”起诉资格学说）。

---

## 二、精读一：`Regulation (EU) 2026/1744`（Digital Omnibus on AI，41 页官报全本）

- **书目与立法元数据**：*Regulation (EU) 2026/1744 of the European Parliament and of the Council of 8 July 2026 amending Regulations (EU) 2024/1689, (EU) 2018/1139 and (EU) 2023/1230 as regards the simplification of the implementation of harmonised rules on artificial intelligence (Digital Omnibus on AI)*；刊登于 *Official Journal of the European Union*, L series, `2026/1744`, `24.7.2026`（`ELI: http://data.europa.eu/eli/reg/2026/1744/oj`）；依据第 4 条（`ch01#L696-L700` `[PDF p. 41]`），于官报刊登后第三日即 **`2026-07-27`** 正式生效。
- **全文结构**：序言 47 点（Recitals 1–47，`ch00_pages_1-25.md#L21-L812` `[PDF pp. 1–15]`）+ 第 1 条对《AI 法案》（`Regulation (EU) 2024/1689`）的 43 项修正（`ch00#L814-L1319` & `ch01#L7-L579` `[PDF pp. 15–38]`，含新增 Annex XIV）+ 第 2 条对民航条例 `2018/1139` 的 7 项修正（`ch01#L580-L631` `[PDF pp. 38–39]`）+ 第 3 条对机械条例 `2023/1230` 的 3 项修正（`ch01#L632-L688` `[PDF pp. 39–40]`）+ 第 4 条生效条款（`ch01#L696-L707` `[PDF p. 41]`）。

### 1. 高风险人事 AI 义务正式延期，但职场情绪识别禁令毫发无损（双日期剪刀差）

- **法条硬日期（Art. 1(40)(b)，修订 Art. 113 第三款(c)项，`ch01#L471-L474` `[PDF p. 35]`）**：
  - 将《AI 法案》第三章第 1、2、3 节（除第 6(5) 条外）的适用日明确拆分为两档硬日期：
    - **(i) `2027-12-02`**：适用于依据第 6(2) 条与**附件 III** 归类为高风险的 AI 系统（直接涵盖附件 III 第 4 项“就业、工人管理与自雇准入”，即简历筛选、候选人评估、晋升/解雇决策、任务分配与员工绩效/行为监控）；
    - **(ii) `2028-08-02`**：适用于依据第 6(1) 条与**附件 I** 产品安全立法归类为高风险的 AI 系统。
- **官方延期理由（Recital 40，`ch00#L666-L684` `[PDF p. 12]`）**：直认协调标准、通用规格、替代指南以及各国主管机关的迟延建设，导致维持原定 `2026-08-02` 适用日会引发“与维持原适用日不相称的实施成本显著上升（risk a significant increase in implementation costs in a way that does not justify maintaining their initial date of application, namely 2 August 2026）”。
- **第二章禁令不受延期影响（Art. 1(40)(a)，修订 Art. 113 第三款(a)项，`ch01#L468-L470` `[PDF p. 35]`）**：明确第一、二章（包含第 5(1)(f) 条工作场所与教育机构情绪识别禁令）仍**自 `2025-02-02` 起适用**；仅本次新增的两项第 5 条禁令——`Art. 5(1)(ba)` 非同意写实私密影像/“脱衣”生成应用（non-consensual intimate material）与 `Art. 5(1)(bb)` 儿童性虐待材料（CSAM）及其配套 `Art. 5(1a)–(1b)`（`ch00#L932-L959` `[PDF p. 18]`）——自 **`2026-12-02`** 起适用。此外，对 `2026-08-02` 前已投放市场的合成内容生成系统，第 50(2) 条水印/标记义务给予 4 个月过渡期至 **`2026-12-02`**（Art. 1(39)(b) 新增 Art. 111(4)，`ch01#L462-L466` `[PDF p. 35]`）。

### 2. 原卷宗未披露的四大“实质松绑”条款（对职场与劳动法博弈的深层含义）

1. **“型号级”祖父豁免条款（Recital 39 & Art. 1(39)(a) 修订 Art. 111(2)，`ch00#L650-L665` `[PDF p. 12]`, `ch01#L452-L461` `[PDF p. 35]`）**：
   - 序言第 39 点首次将第 111(2) 条的过渡豁免明确解释为**“同类型同型号（type and model）”级祖父保护**：只要某高风险 AI 系统的**至少一个单体（at least one individual unit）**在 `2027-12-02` 之前合法投放市场或投入使用，同一类型和型号的其他单体均可继续投放或使用，**无需满足第三章高风险义务或重新认证**，除非此后发生“设计的重大变更（significant changes in their designs）”。仅面向公共部门的高风险系统设硬底线为 **`2030-08-02`**（`ch01#L459-L461`）。对商业 HR SaaS 厂商而言，这意味着在 `2027-12-02` 前发布的既有招聘与绩效评分模型只要避免“重大设计变更”，可获得远超 2027 年的合规缓冲带。
2. **雇主“AI 素养”强制义务软化（Recital 8 & Art. 1(5) 替换 Art. 4，`ch00#L127-L146` `[PDF p. 3]`, `ch00#L866-L884` `[PDF p. 16]`）**：
   - 原 2024 年文本要求提供者与部署者“尽最大努力确保（ensure）”员工具备充分 AI 素养；修订后的第 4(1) 条降级为“采取措施支持 AI 素养发展（take measures to support the development of AI literacy）”，并罕见加入免责声明：**“本义务不要求提供者或部署者保证任何个人达到任何特定水平的 AI 素养（This obligation does not require providers or deployers to guarantee any specific level of AI literacy of any individual）”**（`ch00#L874-L875`）。
3. **偏见检测敏感数据处理的双向扩张与非强制边界（Recital 9 & Art. 1(6) 新增 Art. 4a，`ch00#L147-L176` `[PDF pp. 3–4]`, `ch00#L892-L924` `[PDF p. 17]`）**：
   - 删除原第 10(5) 条，将其升格为独立的新增第 4a 条，把基于重大公共利益例外处理 GDPR 特殊类别个人数据（种族、健康等）用于偏见检测和纠正的合法性基础，从高风险系统提供者扩展至**高风险系统部署者（即使用招聘/考核 AI 的雇主）及其他非高风险 AI 系统提供者与部署者**；但第 4a(2) 条末尾明示：**“本款不创设开展此类偏见检测和纠正的任何义务（This paragraph does not create any obligation to conduct such bias detection and correction）”**（`ch00#L924`）。
4. **“安全组件”收窄与机械行业剥离（Art. 1(4)(a), Art. 1(8) 新增 Art. 6(1a), Art. 1(41), Art. 3，`ch00#L856-L860, #L961-L972` `[PDF pp. 16, 18]`, `ch01#L484-L489, #L632-L664` `[PDF pp. 36, 39–40]`）**：
   - 第 6(1a) 条明文将仅用于“用户辅助、性能优化、服务效率、自动化、便利性或非安全相关质量控制”的 AI 系统排除出“安全组件”范畴；同时将《机械条例》（`Regulation (EU) 2023/1230`）从附件 I A 节移至 B 节，改由欧盟委员会通过授权法案（最迟 `2028-08-02` 适用）将高风险要求融入机械行业法。

### 3. 监管集权、基本权利机构调证权与 `Agentic AI` 首次入法

- **AI Office 专属管辖与强执法工具箱（Art. 1(31)–(32) 修订 Art. 75 并新增 Arts. 75a–75d，`ch01#L37-L347` `[PDF pp. 26–33]`）**：赋予欧盟 AI Office 对两类系统的专属监督执法权——（a）基于通用 AI 模型且模型与系统由同一提供者或同一企业集团开发的系统（排除附件 I、附件 III 第 2/8 项及执法/金融例外），（b）构成或嵌入 DSA 超大型在线平台/搜索引擎（VLOP/VLOSE）的 AI 系统。AI Office 获授远程与现场突击检查、封存账册、要求接入与解释、采纳约束性承诺（Art. 75b）、行政罚款及**最高达上一财年全球日均营业额 5% 的按日惩罚性罚款（periodic penalty payments, Art. 75c(5)）**。
- **反歧视/基本权利机构调证权强化（Art. 1(34) 修订 Art. 77，`ch01#L353-L378` `[PDF p. 33]`）**：明确负责监督欧盟反歧视等基本权利法的国家公共机构，有权以**易读语言与机器可读电子格式**向市场监管机构请求调取依据本条例形成或保存的任何文档，市场监管机构须无不当迟延地向提供者/部署者调取并提供。
- **中小与小中型企业（SME & SMC）减负**：引入 `small mid-cap enterprise (SMC)` 定义（Art. 3(14b)），将简化技术文档表格（Art. 11(1)）、简化质量管理体系（Art. 63(1) 扩展至全体 SME）、沙盒优先准入（Art. 57(3a)，成员国沙盒限期延至 `2027-08-02`）及罚款封顶规则（Art. 99(6a)）扩展至 SMC；并删除委员会就实践守则（Art. 50(7), 56(6)）和上市后监测计划模板（Art. 72(3)，改为 `2027-09-02` 前发布自愿指南模板）制定实施法案的授权。
- **新增 Annex XIV 与 `Agentic AI` 官报入典（`ch01#L491-L579` `[PDF pp. 36–38]`）**：确立三维合格评定机构指定代码体系（产品垂直码 `AIP 0102–0112`、生物识别垂直码 `AIB 0201–0203`、水平技术码 `AIH 0101–0401`），其中 **`AIH 0401`** 正式将 **Agentic AI（代理式人工智能）** 写入欧盟硬法附件：*"AI systems based on other emerging AI technologies not covered by other codes, including Agentic AI"*（`ch01#L574-L576` `[PDF p. 38]`）。

---

## 三、精读二：*Derek Mobley v. Workday, Inc.*（`N.D. Cal. Doc. 128`, May 16, 2025，20 页法院裁定全本）

- **书目与卷宗元数据**：*Derek Mobley v. Workday, Inc.*, United States District Court, Northern District of California, Case No. `3:23-cv-00770-RFL`, Document `128`, Filed `05/16/25`（Re: Dkt. No. 106）, *"ORDER GRANTING PRELIMINARY COLLECTIVE CERTIFICATION"*, signed by United States District Judge **Rita F. Lin**（`ch00_pages_1-20.md#L1-L685`, PDF pp. 1–20）。

### 1. 程序定性与严格边界（防止混淆 Rule 23 与实质胜诉）

- **两步法中的第一步（`II`, `#L156-L212` `[PDF pp. 5–7]`）**：ADEA 借用《公平劳动标准法》（FLSA）第 `216(b)` 条执行集体诉讼（collective action，须成员主动选择加入 `opt-in`）。第九巡回法院 *Campbell v. City of Los Angeles*（903 F.3d 1090）确立两步审查：第一步“初步认证”仅适用“近似合理性（loosely akin to a plausibility standard）”的“实质主张（substantial allegations）”标准，**唯一法律后果是向潜在成员发送法院批准的通知**（`#L187-L192`）；第二步在证据开示结束后由被告动议“撤销认证（decertification）”，按近似部分简易判决的严格标准审查完整证据记录（`#L193-L201, #L240-L253`）。
- **驳回 Workday 的“滑动标尺”举证抗辩（`III.A`, `#L215-L253` `[PDF pp. 7–8]`）**：Workday 主张双方既已开展部分证据开示，原告应承担更高举证责任。林法官拒绝适用“滑动标尺”，指出该标准会导致裁判不一并**诱发程序博弈（encourage gamesmanship）**——被告可通过在初步认证前故意拖长证据开示或扣留关键证据来人为抬高原告门槛（`#L223-L239`）。
- **认证范围与三要件操作定义（`I.A` & `III.D`, `#L71-L80, #L569-L596` `[PDF pp. 2–3, 17–18]`）**：
  - 获批初步集体为：**自 `2020-09-24` 至今、年满 40 岁及以上、通过 Workday 求职平台申请职位并“被拒绝雇佣推荐（denied employment recommendations）”的全国求职者**。
  - 法院首次将“被拒绝雇佣推荐”精确界定为三要件：（i）申请经 Workday 的 AI **评分、排序、排名或筛选（scored, sorted, ranked, or screened）**；（ii）AI 输出结果并非雇佣推荐；（iii）该结果被传达给潜在雇主，或由 Workday 直接自动拒绝（`#L592-L596`）。
- **文本校勘细节**：裁定第 5 页法律标准首句出现一处笔误，在介绍 ADEA 时误抄了 ADA 的残障条款与法条引注（`42 U.S.C. § 12112(a)`，`#L148-L150`），但紧随其后的执法条款（`29 U.S.C. § 626(b)` 与 `29 U.S.C. § 216(b)`）及全篇论证均严格围绕 ADEA 40 岁以上年龄差异影响展开。

### 2. 击穿 SaaS 供应商“责任黑洞”：Excel 电子表格 vs. 参与决策的 AI 代理人

- **承接 2024 年驳回动议裁定（`I.B` & `III.C.2`, `#L128-L145, #L393-L410` `[PDF pp. 4–5, 12]`）**：重申 Workday 软件并非“机械照搬雇主预设标准”，而是通过推荐部分候选人进入面试、拒绝其余人来**实质参与雇佣决策（participating in the decision-making process）**。法院给出极其精辟的**“Excel 电子表格界碑”**：若雇主仅用 Workday 按雇主自行选定的标准排序，Workday 就无异于“雇主操作的按年龄排序的 Excel 电子表格”，不构成代理人责任；但一旦雇主开启了 Workday 的 AI 推荐功能，算法即成为受联邦反歧视法约束的统一政策（`#L399-L408`）。
- **拆穿 Workday “不提供推荐”的话术（`III.C.1`, `#L304-L360` `[PDF pp. 9–11]`）**：Workday 在质询答复中坚称自己“不推荐、不筛除、也不预测候选人胜任概率”。林法官直接用三项记录反击：
  1. Workday 官网自称其技能智能底座通过“**公平的、由 AI 与机器学习驱动的职位推荐（equitable, AI- and ML-driven job recommendations）**”扩展候选人池（`#L319-L322`）；
  2. Workday 在证据开示中自认其 **Candidate Skills Match（CSM）** 使用 AI 解析岗位描述与简历并向雇主报告 **`'strong,' 'good,' 'fair,' 'low,' 'pending,' and 'unable to score'`** 六档匹配评分（`#L325-L335`）；
  3. 原告主张 **Workday Assessment Connector（WAC）**（整合 pymetrics 神经科学数据与 AI）仅以在职员工为训练样本，从而复制同质化劳动力结构（`#L88-L92, #L103-L115, #L338-L341`）。
  - 由此法院确立关键原则：**即便 Workday 的 AI 无法在缺乏雇主参与下自动拒信，“参与决策”的概念仍宽于“自动拒绝”**——收到 `'low'` CSM 评分同样可能构成被拒绝雇佣推荐（`#L344-L351`）。
- **跨雇主异质性不推翻统一政策（`III.C.2`, `#L411-L445` `[PDF pp. 12–13]`）**：援引 *Ellis v. Costco* 指出，正如全国企业不同分部表现不一不否定自上而下的统一晋升政策，不同客户雇主使用权重各异或部分雇主未显现歧视效果，均不妨碍对 Workday 统一 AI 系统净差异影响的集体统计举证。

### 3. 驳回“大到不能通知”规模豁免与确立“平等竞争机会”起诉资格

- **正面击溃“11 亿份被拒申请”规模抗辩（`Intro` & `III.E`, `#L57-L66, #L628-L639` `[PDF pp. 2, 19]`）**：Workday 援引自身数据宣称涉案期间共有 **“11 亿份申请通过 Workday 被拒绝（1.1 billion applications were rejected using Workday）”**，若发送通知将招致“数以亿计的潜在原告”，形同不当招揽诉讼。林法官予以严厉驳斥：**“倘若如 Workday 所推测，该集体规模达‘数以亿计’，那是因为 Workday 被合理指控对极为广泛的求职者实施了歧视。被指控的普遍歧视绝非拒绝发送通知的理由。”**（`#L60-L63` `[PDF p. 2]`）。
- **区分差异影响与差异对待，确立“平等竞争机会”宪法起诉资格（`III.D`, `#L511-L568` `[PDF pp. 15–17]`）**：
  - Workday 援引 *Heath v. Google* 主张不合格求职者不能入群，林法官指出 *Heath* 属**差异对待（disparate treatment）**案，而 *Mobley* 属**差异影响（disparate impact）**案，“个体胜任资格”并非差异影响初步举证要件（`#L514-L525`）。
  - 在宪法第三条起诉资格（Article III standing）上，原告除赔偿外还请求禁令救济（injunctive relief）；依据 *Carney v. Adams* 与 *Shea v. Kerry*，**损害事实在于“被剥夺与他人站在平等起跑线上竞争的权利”，而非“未获得该职位本身”**（`#L537-L545`），故无需在认证阶段逐人核查资质、投递量或拒信率，损害赔偿阶段再分案处理即可（`#L555-L568`）。
- **撕开“客户保密合同”的数据屏障（`III.E`, `#L605-L627` `[PDF pp. 18–19]`）**：记录三项关键事实——Workday 可查看哪些客户开启了 AI 功能、Workday 托管申请数据且客户保密协议**内含“法院命令例外（court order exception）”**、Workday 确认获客户同意后可识别 CSM 评分；年龄字段缺失则可参照 *Heath v. Google* 案 `gHire` 数据库先例，以**毕业年份或工作经历作为年龄代理变量（proxy for age）**（`#L613-L619`）。

---

## 四、跨文献理论对话与知识库增量

1. **欧美算法招聘规制的“行政迟滞 vs. 司法破冰”结构剪刀差**：
   - 在大西洋东岸，`Regulation (EU) 2026/1744` 通过成文法正式将附件 III 雇佣 AI 义务延至 `2027-12-02`，并借“型号级祖父条款”（Recital 39 / Art. 111(2)）和“非强制偏见检测”（Art. 4a(2)）为存量 HR 算法留出漫长合规缓冲带；在纽约市，地方法 `Local Law 144` 又因行政执法失灵而形同虚设（`2024-N-6` 卷宗）。
   - 反观大西洋西岸，联邦司法系统在 *Mobley v. Workday*（`Doc. 128`）中借普通法代理人学说与 FLSA/ADEA 集体通知机制，直接穿透了 Ajunwa（2023）与 Davies（2024）所剖析的第三方 SaaS “责任黑洞（accountability sink）”，且明确拒绝了平台资本的“规模太大无法通知（too big to notify）”豁免逻辑。
2. **对历史比较与当代劳动过程研究的启示**：
   - `Regulation (EU) 2026/1744` 将 `Agentic AI` 写入 Annex XIV 代码 `AIH 0401`，同时将“绩效优化、自动化、质量控制”排除出“安全组件”定义（Art. 6(1a)），印证了欧盟规制重心在产业游说下向“物理安全与极端内容红线（如脱衣应用/CSAM）”收缩、而对白领/车间日常自动化与绩效监控延缓施压的政治经济学转向。
   - *Mobley* 裁定所记录的 Workday `CSM` 六档评分与 `WAC/pymetrics` 在职员工拟合逻辑，则是对 `CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance` 与 `CON-algorithmic-management` 的 S 级司法实证补强，证明即使在“非自动拒信”的辅助打分形态下，算法依然实质重塑了劳动力市场的准入门槛。
