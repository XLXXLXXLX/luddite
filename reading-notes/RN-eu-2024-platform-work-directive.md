---
id: RN-eu-2024-platform-work-directive
type: reading_note
scholar: SCH-eu-legislature-2024
work_title: "Directive (EU) 2024/2831 of the European Parliament and of the Council of 23 October 2024 on Improving Working Conditions in Platform Work (Article 2, Recitals 40–65, Chapter III: Algorithmic Management)"
publication_year: 2024
source_tier: S
local_sources:
  - "sources/web-archive/parliament-and-law/2024-eu-directive-2024-2831-chapter-iii-algorithmic-management.md"
related_claims:
  - CLM-eu-2024-platform-directive-algorithmic-prohibitions
  - CLM-eu-2024-human-oversight-and-automated-dismissal-ban
perspectives:
  - weberian-institutional
  - sts-technopolitics
  - marxist-labor-process
  - contentious-politics
updated_at: "2026-11-24"
---

# 精读札记：欧盟《平台工作指令》Directive (EU) 2024/2831（第 2 条、序言 40–65 与第 III 章“算法管理”）

- **官方文本元数据与归档边界（`source_tier: S`）**：
  - **法典标识**：`Directive (EU) 2024/2831`（ELI：`http://data.europa.eu/eli/dir/2024/2831/oj`），**2024 年 10 月 23 日**由欧洲议会与欧盟理事会依普通立法程序（法律依据 TFEU 第 153(2)(b) 条并第 153(1)(b) 条及第 16(2) 条）签署，**2024 年 11 月 11 日**刊登于欧盟官方公报（`OJ L 2024/2831`），**2024 年 12 月 1 日**生效，成员国国内法转换期限为 **2026 年 12 月 2 日**。
  - **来源与残缺诚实标注**：本库文件（289 行，约 4.5 万字符）完整提取自欧盟出版物局 CELLAR 的原始官方英文 OJ XHTML，收录标题块、**第 2 条（定义）**、自序言第 **(40)** 点起涉及算法管理的全部核心序言（40–41, 43–50, 52–59, 62–63, 65）以及**第 III 章《算法管理》（第 7–15 条）全文**；未收录第 II 章（雇佣关系推定）与第 IV–VI 章及附件。
  - **关键校勘警示**：所取原始英文 OJ XHTML 中，**第 2 条第 1 款 (g) 项在逗号后突然中断**（`'representatives of persons performing platform work' means workers' representatives and, insofar as provided for in national law and practice,`），随后直接进入 (h) 项；2025 年 2 月 28 日刊出的更正本（`OJ L 2025/90196`, CELEX `32024L2831R(01)`）未入库，故**严禁凭记忆补写第 2(1)(g) 条缺句**。

---

## 一、第 III 章“算法管理”法制架构图

```mermaid
flowchart TD
    D["法定界定（Art. 2 + Recital 54）<br/>数字劳动平台（4要件，排除纯资产共享/非专业转售）<br/>双层主体分化：全部平台劳动者（含自雇） vs 平台工人（具雇佣关系）<br/>覆盖自动监控系统（AMS）与自动决策系统（ADMS，明确含单次任务计价与账号限制/停权/终止）"]
    L1["第一防线：数据采集绝对禁区与高风险评估（Arts. 7–8）<br/>Art. 7 六项刚性红线（情绪/私聊/离线/预测结社罢工/推断敏感特征/一对多生物识别）<br/>Art. 8 强制归入 GDPR Art. 35(1) 高风险，须征询并交付 DPIA 予工人代表"]
    L2["第二防线：算法透明、参数权重与数据可携权（Art. 9）<br/>向个人（入职首日简版+按需详版）、工人代表（启用与变更前详版）及当局书面披露主参数与相对权重<br/>Art. 9(6) 免费携带工作生成数据（明确含评分与评价 ratings & reviews）"]
    L3["第三防线：人工监督覆写、禁止自动解雇与两周复核（Arts. 10–11）<br/>Art. 10 每两年联合评估；专职监督员享覆写权（override）与反报复保护<br/>Art. 10(5) 限制/暂停/终止账号或合同关系或同等不利决定必须由人类作出<br/>Art. 11 指定人类联系人 + 生效日书面理由 + 2周复核答复 + 2周纠偏/赔偿（P2B商业用户除外）"]
    L4["第四防线：职安反高压与工会代表事前协商（Arts. 12–15，限平台工人）<br/>Art. 12 评估事故/社会心理/工效风险，禁止算法施加“不当压力（undue pressure）”<br/>Art. 13 引入或实质变更前须依 2002/14/EC 协商；单国超 250 名工人时由平台承担自选专家费<br/>Art. 14–15 无代表时直接书面通知；非工人代表仅在数据保护限度内行使部分条款权利"]

    D --> L1
    D --> L2
    D --> L3
    D --> L4
```

---

## 二、逐条连续顺读精要与精准法条锚点

### 1. 第 2 条核心定义（`#L58-L96`）
- **数字劳动平台（Art. 2(1)(a) & 2(2), `#L63-L72, #L96`）**：须同时满足四要件——(i) 至少部分以电子方式远程提供；(ii) 应服务接受方请求提供；(iii) 将**组织个人有偿工作**作为必要且实质的组成部分（无论线上远程或线下特定地点）；(iv) 使用**自动监控系统（AMS）或自动决策系统（ADMS）**。第 2(2) 条排除以利用/分享资产为主业的服务及非专业个人转售商品平台。
- **主体二元切分（Art. 2(1)(c)–(d) + Recital 54, `#L75-L78, #L140-L141`）**：
  - **`person performing platform work`（平台劳动者）**：涵盖所有从事平台工作的个人，**无论合同性质或双方命名为何**（包括真正自雇者）；
  - **`platform worker`（平台工人）**：依成员国法律、集体协议或实践并考量欧盟法院判例具有或被推定具有雇佣合同/雇佣关系者。
  - **重大权利分级**：序言 **(54)** 明确，涉及个人数据保护的条款（**第 7、8、9、10、11 条**）同时适用于无雇佣关系的自雇平台劳动者；而专属雇员的职业健康安全（**第 12 条**）及工会知情协商与专家费用承担（**第 13–14 条**）**仅适用于 `platform workers`**！
- **中介链条与外包穿透（Art. 2(1)(e) + Recital 55, `#L79-L84, #L143-L144`）**：覆盖平台与劳动者之间的全部签约中介与分包链（应对如 Amazon DSP 类裂变外包）；序言 (55) 明确即便 AMS/ADMS 由外部第三方服务商代管，平台义务不变。
- **AMS 与 ADMS 定义（Art. 2(1)(h)–(i), `#L92-L95`）**：ADMS 明确涵盖对平台劳动者产生重大影响的决定，**特别点名：招聘、任务获取与组织、收入（包括单次任务的计价 `the pricing of individual assignments`）、安全健康、工作时间、培训、晋升以及合同地位（包括账号的限制、暂停或终止）**。

### 2. 第 7–9 条：六大绝对数据禁区、高风险评估与透明可携（`#L179-L245`, Recitals 40–45）
- **第 7 条：个人数据处理的六项绝对禁令（`#L179-L195`, Recitals 40–41）**：数字劳动平台不得借由 AMS 或 ADMS（及依第 7(3) 条以任何方式影响平台劳动者的其他自动化系统），且自**招聘或甄选程序伊始即适用（Art. 7(2)）**：
  - `(a)` 处理关于平台劳动者**情绪或心理状态**的任何个人数据；
  - `(b)` 处理与**私人对话**相关的任何个人数据（明确包括与其他平台劳动者及代表之间的交流——配合序言 (62) 要求平台在其数字基建内提供不受监控的私密工人沟通渠道）；
  - `(c)` 在平台劳动者**未提供或未从事平台工作期间**收集其任何个人数据（严禁离线后台追踪）；
  - `(d)` 处理个人数据以**预测基本权利的行使**，明确包括欧盟《基本权利宪章》规定的**结社自由、集体谈判与集体行动权（罢工）以及知情与协商权**（直击企业反工会预测分析算法）；
  - `(e)` 处理个人数据以**推断**种族/族裔出身、移民身份、政治观点、宗教/哲学信仰、残障、健康状况（含慢性病或 HIV 状态）、情绪/心理状态、**工会会员身份**、性生活或性取向；
  - `(f)` 处理**生物特征数据**（GDPR Art. 4(14)）与数据库存储的多人生物特征比对以识别身份（**一对多识别，one-to-many identification**）——序言 **(41)** 细心划界：此禁令**不妨碍**平台在符合 GDPR 等法律前提下进行**一对一生物特征核验（one-to-one verification/authentication）**（以应对序言 (59) 提及的出租账号与无证移民/未成年人未申报用工问题）。
- **第 8 条：强制高风险数据保护影响评估（DPIA, `#L196-L199`, Recital 43）**：直接由成文法认定平台使用 AMS/ADMS 属于 GDPR 第 35(1) 条意义上的**高风险处理**，强制执行 DPIA（含评估第 7 条禁令遵守情况），须**征求平台劳动者及其代表的意见（Art. 8(1)）**，并将评估报告**交付工人代表（Art. 8(2)）**。
- **第 9 条：多层次算法透明义务与免费数据可携权（`#L200-L245`, Recitals 44–45）**：
  - **强制披露内容（Art. 9(1)）**：对 AMS 须披露运行事实、监控的数据与行为类别（含服务接受方评价）、监控目的与方式及数据流向；对 ADMS 须披露决策类别、**所涉数据类别、主要参数及各主要参数的相对权重（relative importance），含个人数据或行为如何影响决策（Art. 9(1)(b)(iii)）**，以及限制/暂停/终止账号、拒付报酬或改变合同地位的依据（iv）；
  - **形式与时点（Art. 9(2)–(5)）**：须为清晰平实语言的书面（可电子）文件；对个人最迟于**首个工作日**提供简明版、变更前及随时按需提供（并有权索取全面详版）；对**工人代表**须在**系统启用前**、变更前及随时按需提供全面详版；对求职者在招聘启动前提供简明版；
  - **免费数据可携权（Art. 9(6) & Recital 45, `#L244-L245`）**：在 GDPR 第 20 条之外，平台须**免费提供工具**使劳动者以结构化、通用、机器可读格式携带其在平台工作生成的全部个人数据，**明确点名包括评分与评价（including ratings and reviews）**，且按要求直接传输给第三方（含竞争对手平台）——直击 Wood et al. (2019) 所揭示的平台声誉锁定壁垒。

### 3. 第 10–11 条：人工监督覆写权、人类决策底线与两周强制复核（`#L246-L260`, Recitals 46–49）
- **第 10 条：人工监督与评估（`#L246-L252`, Recitals 46–48）**：
  - **定期联合评估（Art. 10(1) & 10(4)）**：平台须实施人工监督，并在**工人代表参与下定期、且无论如何至少每两年**评估 AMS/ADMS 个别决策对劳动者（含工作条件与职场平等待遇）的影响，评估信息须传送工人代表并按需向个人与监管当局公开；
  - **监督员的独立权限与反报复护盾（Art. 10(2)）**：平台须配置充足人力资源；负责监督与评估的人员须具备必要的能力、培训与授权——**明确包括覆写自动化决定的权力（including for overriding automated decisions）**，并依法享有**免于因履职而遭解雇、纪律处分或其他不利待遇的法定保护**；
  - **系统性纠偏与停用义务（Art. 10(3)）**：一旦发现高歧视风险或侵权，平台须采取必要措施，必要时包括**修改或停止使用（discontinuation of its use）**该系统；
  - **核心禁止自动化解雇/停权条款（Art. 10(5) & Recitals 46, 48, `#L252`）**：**“任何限制、暂停或终止平台劳动者合同关系或账号的决定，或任何具有同等不利影响的决定，均须由人类作出（shall be taken by a human being）。”** 序言 **(46)** 明确将“限制账号（restricting the account）”广义界定为对通过账号从事平台工作的任何限制，包括**限制登录账号或限制获取工作任务（restricting the access to the account or to work assignments）**——堵死了平台以“隐性限流/影子封禁”绕开正式解雇的漏洞！
- **第 11 条：人工复核与救济期限（`#L253-L260`, Recital 49）**：
  - **解释权与指定人类联系人（Art. 11(1)）**：对任何由 ADMS 作出或支持的决定有权无不当迟延获得口头或书面解释，并可接触具备能力、培训与授权的**指定人类联系人**澄清事实与理由；对限制/暂停/终止账号、拒付报酬、影响合同地位或核心条款的决定，平台**最迟须在决定生效之日**提供**书面理由陈述**；
  - **两周复核与两周纠偏/赔偿硬约束（Art. 11(2)–(3)）**：劳动者（或依法由其代表代理）有权申请复核，平台须在收到请求后**两周内**提供充分具体、有据可依的书面答复；若原决定侵犯权利，平台须在**决定作出后两周内**无延迟纠正，无法纠正时须给予充分损害赔偿并修改或停用相关系统；
  - **两项适用边界（Art. 11(4)–(5)）**：不取代国内解雇与纪律法；**第 11 条不适用于同时构成 P2B 条例（Regulation (EU) 2019/1150）第 2(1) 条所称“商业用户（business users）”的平台劳动者**（此类主体适用 P2B 条例专门复核规则，见 Recital 49 & 54）。

### 4. 第 12–15 条：职业安全健康、事前协商、250 人专家费门槛与非工人代表限缩（`#L261-L289`, Recitals 50–54）
- **第 12 条：职业安全与健康（仅限 `platform workers`, `#L261-L273`, Recital 50）**：衔接 89/391/EEC 指令，强制评估 AMS/ADMS 引发的**工伤事故、社会心理（psychosocial）与人因工效（ergonomic）风险**；序言 **(50)** 精辟指认算法指挥、评估与纪律通过强化监控、拔高工作节奏、压缩流程间隙并将工作延展至传统场所与工时之外而加剧压力焦虑；**Art. 12(3)** 严禁以对平台工人施加**“不当压力（undue pressure）”**或危害其身心健康与安全的方式使用 AMS/ADMS；Art. 12(5) 要求建立暴力与骚扰防范机制与有效举报渠道。
- **第 13 条：工会代表事前知情协商与 250 人专家费规则（仅限 `platform workers`, `#L274-L283`, Recital 52）**：
  - 依 Directive 2002/14/EC，平台在**引入或实质性变更** AMS/ADMS 之前，必须向工人代表进行知情与协商（Art. 13(2)）；
  - **算法不对称的制度破壁条款（Art. 13(3)）**：平台工人代表可由其**自行选定的技术专家**协助审查并形成意见；**凡数字劳动平台在相关成员国拥有超过 250 名工人时，专家的相称费用须由该数字劳动平台承担**（成员国可规定聘请专家的频次，但须确保协助有效性）。
- **第 14–15 条（`#L284-L289`）**：无工人代表时平台须直接以书面清晰语言向相关平台工人通报引入或实质变更（Art. 14）；代表非工人（自雇）平台劳动者的组织仅可在个人数据保护范围内行使第 8(2)、9(1)&(4)、10(4)、11(2) 条所列有限权利（Art. 15）。

---

## 三、核心原文直引摘录

> “Digital labour platforms shall not, by means of automated monitoring systems or automated decision-making systems: (a) process any personal data on the emotional or psychological state of a person performing platform work; (b) process any personal data in relation to private conversations, including exchanges with other persons performing platform work and the representatives of persons performing platform work; (c) collect any personal data of a person performing platform work while that person is not offering or performing platform work; (d) process personal data to predict the exercise of fundamental rights, including the freedom of association, the right of collective bargaining and action or the right to information and consultation as laid down in the Charter...” `[Directive (EU) 2024/2831, Art. 7(1)(a)–(d), #L181-L189]`

> “The persons charged by the digital labour platform with the function of oversight and evaluation shall have the competence, training and authority necessary to exercise that function, including for overriding automated decisions. Those persons shall enjoy protection from dismissal or its equivalent, disciplinary measures and other adverse treatment where they exercise their functions. ... Any decision to restrict, suspend or terminate the contractual relationship or the account of a person performing platform work or any other decision of equivalent detriment shall be taken by a human being.” `[Directive (EU) 2024/2831, Art. 10(2) & 10(5), #L249, #L252]`

> “Digital labour platforms shall not use automated monitoring systems or automated decision-making systems in a manner that puts undue pressure on platform workers or otherwise puts at risk the safety and physical and mental health of platform workers.” `[Directive (EU) 2024/2831, Art. 12(3), #L271]`

> “The platform workers’ representatives may be assisted by an expert of their choice, in so far as this is necessary for them to examine the matter that is the subject of information and consultation and formulate an opinion. Where a digital labour platform has more than 250 workers in the Member State concerned, the expenses of the expert shall be borne by the digital labour platform, provided that they are proportionate.” `[Directive (EU) 2024/2831, Art. 13(3), #L283]`

---

## 四、跨法域与理论对勘：欧盟 2024/2831 vs Veena Dubal (2023)“数据废奴” vs 加州 AB 701

1. **与 Veena Dubal (2023) “数据废奴”与不可放弃禁令对勘（参 `CLM-dubal-2023-breaking-wage-time-link-and-legal-remedy`）**：
   - **制度收敛点（部分数据废奴化）**：欧盟第 7 条首次在跨国强约束成文法中跳出了单纯“知情同意 + 事后可解释”的 GDPR 旧范式，直接对情绪监控、私聊窥探、离线追踪、反工会预测与一对多生物特征比对划出**不可逾越的绝对数据禁区**，回应了 Dubal 追问“某些职场数据是否根本不应被采集”的废奴原则；第 9(6) 条评分数据免费可携权、第 10(5) 条禁止自动封号/限流及第 13(3) 条企业出资的工会专家权，也在一定程度上超越了 Dubal 所批评的脆弱个体透明权。
   - **根本分歧与未竟缺口**：与 Dubal 主张**全面禁止算法工资歧视与数字化计件付酬**不同，欧盟指令**并未禁止平台对单次任务实施动态算法计价（`pricing of individual assignments`）**——第 2(1)(i) 条与第 9 条仅将其纳入参数权重披露、两年评估与反歧视/反高压的规制轨道。按照 Dubal 的法理视角，只要个性化黑箱派单与变量薪资机制本身不被废除，算法迭代速度仍可能快于第 11 条两周复核与第 10 条两年评估，且一旦平台将大量骑手/司机锁在“非雇员自雇”轨道（依各国国内转换立法而定），他们将被排除在第 12 条职安反高压与第 13 条工会事前协商及 250 人专家费保护之外！
2. **与美国加州 AB 701（2022-01-01 生效，`REPO-59`）对勘**：
   - 加州 AB 701 聚焦大型仓储配送中心（单仓 ≥100 人或全州 ≥1,000 人，NAICS 423/424/454110，排除 493130），核心抓手是要求书面披露生产定额并禁止因遵守用餐、休息、如厕与安全规范未达定额而处罚；本库已核条文中既**未出现 `algorithm` 一词，也未设生产率上限**，属针对具体行业“定额规训”的后置防御立法。
   - 相比之下，欧盟 `2024/2831` 直接在全欧盟跨行业平台劳动层面以法定概念锁定 AMS/ADMS，建立了“**事前禁止采集（Art. 7）+ 事前高风险评估与工会协商（Arts. 8, 13）+ 事中人工覆写与禁止自动解雇（Art. 10）+ 事后两周强制复核与系统停用（Arts. 11, 10(3)）**”的四重全周期治理架构，但其实际威慑力高度取决于各成员国在 **2026 年 12 月 2 日**前的国内法转换深度以及（本文件未含的）第 II 章雇佣关系法律推定条款的落地松紧。

---

## 五、产出论断卡与待建档机构外键
- **产出原子论断卡**：
  - `CLM-eu-2024-platform-directive-algorithmic-prohibitions`
  - `CLM-eu-2024-human-oversight-and-automated-dismissal-ban`
- **待建档机构/立法者外键**：`SCH-eu-legislature-2024`（欧洲议会与欧盟理事会，2024 年《平台工作指令》立法机关）。
