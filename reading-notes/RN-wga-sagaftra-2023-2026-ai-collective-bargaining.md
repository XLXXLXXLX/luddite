---
id: RN-wga-sagaftra-2023-2026-ai-collective-bargaining
type: reading-note
scholar: SCH-wga-sagaftra-unions
work_title: "WGA (2023/2026) & SAG-AFTRA (2023) AI Collective Bargaining Summaries and Member Guidance"
publication_year: 2026
source_tier: B
local_sources:
  - "sources/web-archive/blogs-and-essays/wga_2023_what-we-won.md"
  - "sources/web-archive/blogs-and-essays/wga_2026_artificial-intelligence-know-your-rights.md"
  - "sources/web-archive/blogs-and-essays/sagaftra_2023_ai-resources-faq.md"
related_claims:
  - CLM-wga-2023-2026-ai-guardrails-and-licensing-notice
  - CLM-sagaftra-2023-digital-replicas-and-consent-boundaries
updated_at: "2026-11-24"
---

# 精读札记：2023–2026 好莱坞编剧工会（WGA）与演员工会（SAG-AFTRA）AI 集体谈判开放文件汇编

## 一、文献定位、信源定级与层级划界（严守 `B级` 边界）

本札记完整顺读三份归档于 `sources/web-archive/blogs-and-essays/` 的工会官方公开摘要与会员权利指引，呈现 2023 年好莱坞双重罢工至 2026 年底新轮合同谈判间创意产业工会围绕生成式 AI 展开的制度化博弈轨迹：

1. **WGA (2023-09-25)**："What We Won: Summary of the 2023 WGA MBA"（`wga_2023_what-we-won.md`，完整顺读 `#L1-L133`，14,174 字；URL: `https://www.wgacontract2023.org/the-campaign/what-we-won`）。
   - **体裁与定级**：**`B级`（工会官方谈判结果三栏对照摘要，非签署协议原文）**。左栏列 2023-05-01 WGA 提案，中栏列同日 AMPTP 出价，右栏列 2023-09-25 初步协议（Tentative Agreement）。页末明文声明 *"Note: The above summary is for informational purposes only. The Memorandum of Agreement contains all negotiated deal points in contract language."*（`#L126`），故严禁升级标为 `S级` 法律合同原件。
2. **WGA West (Updated 2026-11-13)**："Artificial Intelligence: Know Your Rights"（`wga_2026_artificial-intelligence-know-your-rights.md`，完整顺读 `#L1-L87`，9,514 字；URL: `https://www.wga.org/contracts/know-your-rights/artificial-intelligence`）。
   - **体裁与定级**：**`B级`（工会官方会员权益指引与 2023–2026 政策行动记录，非合同原文）**。复述 2023 MBA 规则并首次披露 **2026 MBA 新增的商用 AI 训练许可书面通知与编剧报酬说明义务**，文末保留指向 `2023_mba_moa.pdf` 与 `2026_mba_moa.pdf` 的链接（原 PDF 未下载入库，`#L72-L75`）。
3. **SAG-AFTRA (2023 / Undated)**："Artificial Intelligence Resources"（`sagaftra_2023_ai-resources-faq.md`，完整顺读 `#L1-L178`，21,539 字；URL: `https://www.sagaftra.org/contracts-industry-resources/contracts/2023-tvtheatrical-contracts/artificial-intelligence-resources`）。
   - **体裁与定级**：**`B级`（演员工会 2023 TV/Theatrical 合同官方会员问答 FAQ，非已签署 Memorandum of Agreement）**。
   - **文本缺损如实留痕（严禁脑补补全）**：
     - 页面无发布日期，检索当日（2026-11-23）正文仍反复沿用 `"tentative agreement"` 表述（`#L11, #L22, #L58-L80`）；
     - 第 `#L104` 行一条关于主演先前合同细则中“simulated likeness and voice”条款的提问标题在原始读取处截断于 `"...provisions in the 2023 TV/Th"`，本札记与论断卡**严格维持截断状态、绝不自行补写**；
     - 页首另列有 `"Instagram Live Q & A on AI"` 标题，但文本不含逐字稿（`#L24`）。

---

## 二、论证与制度博弈结构图

```mermaid
flowchart TD
    A["2023-05-01 罢工僵局<br/>AMPTP 拒谈编剧室底线/流媒体数据/AI<br/>仅愿每年开技术交流会（wga_2023 #L64, #L97, #L120）"]
    B["2023-09-25 WGA 148 天罢工协议<br/>AI 仅属一揽子反降级战果之一（年估值 2.33 亿美元）<br/>AI 非编剧/非文学或源材料 + 禁用强制 + 强制披露 + 保留训练追索权"]
    C["2023 SAG-AFTRA TV/Theatrical FAQ<br/>联邦劳动法边界下不求全面禁令而设护栏<br/>三类对象：雇佣数字替身 / 独立数字替身 / 全合成表演者"]
    D["SAG-AFTRA 同意机制与未决缺口<br/>48 小时扫描预告 + 显著单独签字 + 合理具体用途<br/>但雇主仍可拒雇、握有法定所有权、未禁训练、无存储条款"]
    E["2023-10 至 2026-11 WGA 双轨延伸<br/>合同外：USCO/EU 意见、AB 412/H.R. 7913、Ross 与 NYT 案法庭之友<br/>职场内：拒绝对提案会 Zoom 做 AI 转写（No Writing Left Behind）"]
    F["2026 MBA 关键演进（更新至 2026-11-13）<br/>完整保留 2023 护栏 + 新增条款：<br/>片商向商用 AI 开发者许可剧本或成片须书面通知工会并说明编剧报酬"]

    A --> B
    A --> C
    C --> D
    B --> E
    E --> F
```

---

## 三、三份文件完整顺读核心脉络

### 1. `wga_2023_what-we-won.md`：将 AI 条款还原至“反全面去技能化”谈判全局（`#L1-L133`）
- **结构性背景与整体体量**：148 天罢工直面流媒体转型压低编剧报酬与恶化劳动条件的系统危机（`#L26`）。整份合同预计年价值由 AMPTP 2023-05-01 出价的 **8,600 万美元/年**拉升至 2023-09-25 初步协议的 **2.33 亿美元/年**（WGA 原始诉求为 4.29 亿美元/年，`#L124`）。
- **AI 之外的五大核心劳动过程护栏**（证明 2023 罢工绝非单一“反 AI 恐慌”，而是对流媒体“迷你编剧室”零工化的整体阻击）：
  1. **最低薪酬基准**：三年分别涨 5%–4%–3.5%（AMPTP 原出价 4%–3%–2%，`#L32`）；
  2. **电影长片反无偿劳动**：预算 ≥3,000 万美元、96 分钟以上 HBSVOD 流媒体电影初酬增 18%（故事与剧本 10 万美元）、重播基数增 26%，叠加海外收益后头部平台三年重播费达 21.6 万美元；低价剧本（≤最低标准 200%）强制保障“二稿（2nd step）”并实行 50%/25%/25% 加速分期付款（`#L36-L38`）；
  3. **保卫编剧室人数与雇佣时长（Preserving the Writers' Room）**：AMPTP 5 月 1 日原完全拒绝还价，最终被迫接受最低编制——3 人以上开发室至少配 3 名编剧制片人（保证至少 10 周连续工作且 19 周以内享 25% 溢价）；立项后按集数阶梯保底（≤6 集配 3 人、7–12 集配 5 人、13 集以上配 6 人，保证 20 周或全室周期），单机剧制作期须留任 2 名编剧制片人（2023-12-01 后首集开写生效，`#L52, #L64, #L68`）；
  4. **流媒体数据透明与爆款奖金**：2024-01-01 起，上线前 90 天内被平台本土订户 ≥20% 观看的 HBSVOD 项目获固定国内外重播费 50% 奖金（半小时剧 9,031 美元、一小时剧 16,415 美元、3,000 万以上电影 40,500 美元）；公司须在保密协议下向工会披露总观看时长（`#L97`）；
  5. **福利与团队保障**：次年医疗基金缴费率由 11.5% 升至 12%，编剧搭档每人按独立个人标准足额缴纳养老与医疗（`#L111, #L116`）。
- **AI 专项条款对照（`#L118-L120`）**：
  - **2023-05-01 起点悬殊**：WGA 提出三禁令（AI 不得撰写或重写文学材料、不得作为源材料、MBA 覆盖作品不得用于训练 AI）；AMPTP 直接拒绝，仅还价“每年开会讨论技术进展”。
  - **2023-09-25 协议折中与确权**：确立五大规则——（1）AI 生成文字不构成 MBA 项下的“文学材料（literary material）”、“源材料（source material）”或“指派材料（assigned material）”；（2）AI 不是 MBA 项下的“编剧（writer）”；（3）编剧可在公司同意且遵守政策前提下自主选用 AI，但**公司严禁强迫编剧使用 AI 软件（如 ChatGPT）**；（4）公司向编剧提供任何含 AI 生成成分的材料时**必须披露**；（5）关于训练权，2023 年未达成绝对禁令，而是写明**“工会保留主张利用编剧作品训练 AI 为 MBA 或其他法律所禁止的权利”**。

### 2. `wga_2026_artificial-intelligence-know-your-rights.md`：2023–2026 合同升级、日常防线与立体政策战（`#L1-L87`）
- **2023 条款的薪酬操作化阐释（`#L29-L35`）**：明确将“传统 AI（如 CGI/VFX）”与“生成式 AI（GAI）”一并排除出“编剧”身份；点明排除“指派材料/源材料”的直接经济意义——**公司不能丢给编剧一份未发表的 AI 生成剧本而只付廉价“改写费（rewrite fee）”，必须按第一原创编剧标准付酬，且不得借 AI 剥夺编剧的分离权利（separated rights）**（`#L30`）。
- **2026 MBA 关键增量（更新至 2026-11-13，`#L37`）**：
  - 完整保留 2023 MBA 全部保护条款；
  - **新增商用 AI 训练许可通知与报酬透明义务**：若公司将编剧剧本或据此制作的项目许可（license）给 AI 开发者用于训练商用 AI 系统，**必须向工会发出书面通知，并载明涉及编剧的任何报酬（remuneration）**。这一条款直接针对 2023–2026 年间片商试图绕开创作者与 AI 实验室签署素材库授权交易的现实缺口（与 Doctorow 2025 警示的“片商截留训练授权费”高度呼应）。
- **职场微政治防线与内部监测机构（`#L43-L53`）**：
  - 明确警示会员在提案会议（pitch meeting，含 Zoom 会议）中被要求同意 **AI 实时转写**时应当拒绝，将其定性为变相索取“免费书面材料”（援引 *No Writing Left Behind* 传统，`#L47`）；
  - WGAW 理事会设立由 Deric Hughes 与 John Rogers 联合主持的 **AI 咨询委员会（AI Advisory Committee）**，持续搜集一线片场与编剧室实况（`#L53`）。
- **2023-10 至 2026-11 十一项跨司法与立法行动链（`#L58-L68`）**：
  - 从 2023-10 携逾 400 名会员向美国版权局（USCO）递交意见，2024-03 联名致信参议院多数党领袖 Schumer、2024-04 支持众议员 Adam Schiff 的《生成式 AI 版权披露法》（H.R. 7913）、2024-09 参与欧盟《AI 法案》GPAI 咨询、2024-12-11 致函七大好莱坞片商 CEO（WBD、Disney、Paramount Global、NBCUniversal、Sony、Netflix、Amazon MGM）要求制止 AI 盗用，到 2025-02 支持加州 AB 412 训练披露法案、2025-11-26 联手 SAG-AFTRA 等在 *Reuters v. Ross Intelligence* 案提交法庭之友意见书（主张未经许可训练不构成合理使用）、2026-04 支持《保护消费者免受欺骗性 AI 侵害法》、2026-10-29/30 连续两天联合 SAG-AFTRA、WGAE、AFM、DGA 等在 *NYT v. Microsoft and OpenAI* 案提交两份法庭之友意见书，直至 2026-11 参与欧盟版权与生成式 AI 专项咨询。表明工会集体谈判已与诉讼、州/联邦立法及跨大西洋监管形成持久联动。

### 3. `sagaftra_2023_ai-resources-faq.md`：演员身体/声音数字替身的同意边界与法律局限（`#L1-L178`）
- **为何不全面禁止 AI？——美国联邦劳动法的制度天花板（`#L26-L32`）**：
  - 工会坦承尽管有会员在纠察线主张全面禁止 AI，但目标设定为“加装护栏（put guardrails around AI, not wholly ban it）”；核心制约在于**美国联邦劳动法**仅强制雇主就“强制谈判事项（工资、工时、劳动条件）”谈判，而“允许谈判事项”须对方自愿，且工会无权约束非签约公司。
- **为何 2023 年未达成 AI 训练禁令？（`#L42-L48`）**：
  - 诚实交代 2023 年三大工会无一拿到训练禁令或明示训练同意权：DGA 协议对此保持沉默，WGA 将保留追索权写入合同，SAG-AFTRA 同样保留主张权利但**“不会在合同中明文提及”**（`#L44`），将训练合法性之争交由法院诉讼与 USCO 研判后再行重开谈判。
- **核心概念三分法与权利架构**：
  1. **雇佣型数字替身（Employment-Based Digital Replica，`#L100`）**：在特定项目中由演员本人参与扫描/录制生成；雇主须提前至少 **48 小时通知并获同意**方能扫描（若聘用距开拍不足 48 小时则在聘用时告知），终结片场突击拉去扫描（`#L110`）。
  2. **独立生成型数字替身（Independently Created Digital Replica，`#L102`）**：独立于特定拍摄项目创建、授权给演员本人未到场项目的替身。
  3. **合成表演者（Synthetic Performer / synthetic fake performer，`#L128-L148`）**：必须“完全合成且不基于任何真实演员”；若由真人配音则不算合成表演者（配音仍受合同覆盖），若神似真实演员则适用数字替身条款；若使用特定演员的**“主要面部特征（眼睛、鼻子、耳朵和/或嘴）”**须与该演员谈判；使用纯合成表演者须通知工会并就“适当对价（appropriate consideration）”诚意谈判（`#L132-L134, #L148`）。
- **同意机制的硬门槛与关键结构性妥协（极为珍贵的自我披露）**：
  - **可操作硬护栏**：同意须**“清晰且显著（clear and conspicuous）”**（如独立附约、大字号/全大写/加粗）**且须单独签字或草签**（`#L56, #L60`）；每次使用均须附**“合理具体的用途描述（reasonably specific description）”**，即便多集电视剧例外也须逐集列明用途、超范围须重新征得同意（`#L66-L74`）；明确同等覆盖配音演员的声音与肖像（`#L96`）；禁止以群演数字替身规避雇佣群演或绕开群演覆盖人数配额（`#L124`）；罢工期间未事先授权的数字替身使用属于被罢工服务（`#L168`）；死后授权须优先穷尽合理途径寻找遗产/授权代表，工会仅在确实失联时作为兜底保护者（`#L82-L88`）。
  - **六项不可回避的制度边界与缺口**：
    1. **拒扫可拒雇**：面对会员追问拒绝扫描是否会被拒聘，工会直言 **"The short answer is yes."**（`#L52`），仅能将隐蔽霸王条款转为事前透明抉择；
    2. **所有权归属雇主**：明确承认按版权法，无论是主演还是群演，拍摄产生的数字替身素材在法律上归雇主所有，合同里的同意与追加报酬只是“通过谈判换取的雇主法定权利例外”（`#L92, #L114`）；
    3. **既有细则条款尚无仲裁先例**：对 2023 年前在主演合同细则（`#L104`，原标题截断）或群演凭证（voucher，`#L116`）里签下的“simulated likeness and voice”条款，工会主张其属强制谈判事项而无效，但坦承**“尚无任何仲裁裁决支撑”**，新规仅面向未来使用生效（`#L106, #L118-L120`）；
    4. **配音（dubbing）与第一修正案豁免**：配音沿用既有 CBA/TV 例外（`#L78`）；第一修正案豁免适用于独立数字替身及含知名演员面部特征的合成表演者，限于评论、批评、学术、讽刺、戏仿、纪实剧及历史/传记作品（`#L172`）；
    5. **无安全存储条款与破产风险**：与 AMPTP 的协议**不含数字替身数据安全存储条款**（依赖各州生物识别/个人信息法，`#L160`），且坦承企业破产资产转卖涉及复杂破产法例外（`#L152`）；
    6. **技术追踪尚未成熟**：工会尚未找到具备可行商业模式的数字替身追踪技术供应商（`#L176`）。

---

## 四、概念与口径记录表

| 概念 / 术语 | 原文操作化界定 | 锚点 | 口径与研究提示 |
| :--- | :--- | :--- | :--- |
| **Literary / Source / Assigned Material** | WGA MBA 体系内界定原创报酬、署名权与分离权利的核心法律范畴；2023 协议将 AI 生成物彻底排除在三者之外，堵死片商用 AI 初稿逼编剧降格拿“改写费” | `wga_2023 #L120`; `wga_2026 #L29-L30` | 体现“概念定义即薪酬防线”的劳动过程制度博弈 |
| **Mandatory vs. Permissive Subjects of Bargaining** | 美国联邦劳动法对集体谈判议题的法定二分，决定工会只能强迫雇主就工资/工时/劳动条件谈判，无法单凭集体合同对非签约方实施全行业技术禁令 | `sagaftra_2023 #L30-L32` | 解释当代工会“护栏策略”而非“全面禁机”的制度约束 |
| **Employment-Based / Independently Created Digital Replica & Synthetic Performer** | SAG-AFTRA 2023 合同确立的演员数字影像/声音三元分类，对应不同的通知时限（48 小时）、每项目单独同意与工会集体谈判触发机制 | `sagaftra_2023 #L98-L102, #L132-L134` | 区别于 WGA“文本创作权”防线，指向表演者身体与声纹的资本吸纳边界 |
| **Clear and Conspicuous + Reasonably Specific Description** | 有效知情同意的双重法定要件：形式上必须醒目并单独签字/草签，内容上必须提供仲裁可执行的具体用途说明 | `sagaftra_2023 #L56-L66` | 用于对抗过去隐藏在群演 voucher 或主演细则里的概括授权 |

---

## 五、核心时间锚点汇总

| 日期 | 事件 | 来源锚点 |
| :--- | :--- | :--- |
| `2023-05-01` | WGA 与 AMPTP 谈判破裂基线（AMPTP 拒谈编剧室底线、流媒体奖金及 AI 限制，仅提议年度技术会议） | `wga_2023 #L28, #L64, #L97, #L120` |
| `2023-09-25` | 历时 148 天罢工后 WGA 达成 2023 MBA 初步协议（年估值 2.33 亿美元，确立 AI 非编剧/非源材料/不强迫/须披露/保留训练追索权） | `wga_2023 #L26, #L120, #L124` |
| `2023-10` | WGAW/WGAE 及逾 400 名会员向 USCO 提交 AI 与版权咨询意见（SAG-AFTRA、DGA 同步参与） | `wga_2026 #L68`; `sagaftra_2023 #L46` |
| `2023-11-01 / 12-01` | WGA 2023 MBA 开发室溢价与编剧室最低人数/时长条款陆续生效 | `wga_2023 #L52, #L64, #L68` |
| `2024-01-01` | WGA 流媒体 20% 观看率 50% 重播奖金机制生效 | `wga_2023 #L97` |
| `2024-03 / 04 / 09 / 12-11` | WGA 致信 Schumer、支持 H.R. 7913 披露法、参与欧盟 AI 法案咨询、致函七大片商 CEO 要求制止 AI 盗用 | `wga_2026 #L64-L67` |
| `2025-02 / 2025-11-26` | WGA 支持加州 AB 412；联手 SAG-AFTRA 在 *Reuters v. Ross Intelligence* 案提交法庭之友意见书 | `wga_2026 #L62-L63` |
| `2026-04 / 10-29 / 10-30 / 11` | WGA 支持《保护消费者免受欺骗性 AI 侵害法》；联手 SAG-AFTRA、AFM、DGA 等在 *NYT v. Microsoft and OpenAI* 案提交法庭之友意见书；参与欧盟版权与生成式 AI 咨询 | `wga_2026 #L58-L61` |
| `2026-11-13` | WGA West 更新 AI 权益指引，载明 2026 MBA 完整保留 2023 保护并新增商用 AI 训练许可书面通知与编剧报酬说明义务 | `wga_2026 #L22, #L37` |

---

## 六、跨文献对话与研究局限提示

1. **填补 Merchant (2023) 的关键时间断层**：`RN-merchant-2023-blood-in-the-machine` 在 2023 年 9 月定稿时仅能简略提及好莱坞罢工爆发，本组三份文件首次在知识库中补全了 2023–2026 年间创意产业行业集体谈判的具体制度条款与迭代方向（尤其是 2026 MBA 针对片商商用训练授权的新增通知与报酬条款）。
2. **揭示“行业集体谈判”在反技术决定论中的现实效能与硬边界**：一方面印证了 Doctorow (2025) 与 Merchant (2024) 将 WGA/SAG-AFTRA 视作“工人控制技术部署”制度典范的经验基础（有效堵死强迫使用 AI、压低改写费与突击扫描）；另一方面，SAG-AFTRA FAQ 毫不讳言的“雇主仍可因拒扫而拒雇”“雇主仍握法定所有权”“联邦劳动法限制全面禁令”“无安全存储条款与仲裁先例”，为防止将 2023–2026 好莱坞协议过度浪漫化提供了关键的现实主义校准。
3. **待升级验证的 `S级` 材料**：后续若需进行法条级精准引用，仍须对照 WGA 页面列出的 `2023_mba_moa.pdf`、`2026_mba_moa.pdf` 及 SAG-AFTRA 正式签署版 Memorandum of Agreement 原文，并核查 2026 年 SAG-AFTRA 新一轮合同谈判（FAQ `#L22` 提及 2.5 年后重返谈判桌）的实际进展。
