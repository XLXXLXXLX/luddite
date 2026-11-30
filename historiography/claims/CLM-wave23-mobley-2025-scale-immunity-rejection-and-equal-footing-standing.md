---
id: CLM-wave23-mobley-2025-scale-immunity-rejection-and-equal-footing-standing
type: claim
scholar: SCH-us-ai-governance-and-coalitions
work_title: "Derek Mobley v. Workday, Inc., Case No. 3:23-cv-00770-RFL, Order Granting Preliminary Collective Certification (N.D. Cal. Doc. 128, May 16, 2025)"
publication_year: 2025
source_tier: S
local_source_path: "sources/primary/mobley_v_workday_2025_collective_cert/ch00_pages_1-20.md#L57-L66"
original_pages: "Doc. 128, pp. 1–2, 7–8, 15–19"
targets_cards: ["CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance", "CON-accountability-sink-and-moral-crumple-zone", "CON-algorithmic-management"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture"]
rebuts: []
qualifies: []
---

## 核心论断命题（Thesis）
在 *Mobley v. Workday, Inc.*（`Doc. 128`, 2025-05-16）初步集体认证令中，联邦法院针对基础设施级招聘 SaaS 平台确立了两项关键程序防线：**（1）明确驳回“规模过大导致无法通知（too big to notify）”的抗辩——涉案期间高达 11 亿份被拒申请的平台体量本身绝不能成为拒绝向潜在受害者发通知的理由；（2）在 ADEA 差异影响禁令救济中，将宪法起诉资格锚定于“平等竞争机会的剥夺”而非“个体胜任资格或录用结果”**，从而防止算法供应商借求职者个体资质差异与客户保密协议阻断集体维权入口。

## 论证链条与经验依据（Reasoning & Evidence）
1. **击溃“11 亿份被拒申请”规模豁免抗辩（`ch00_pages_1-20.md#L57-L66, #L628-L639` `[PDF pp. 2, 19]`）**：
   - Workday 举证称涉案期间共有 **11 亿份申请通过 Workday 被拒绝（"1.1 billion applications were rejected using Workday"）**，宣称发送集体通知将招致“数以亿计的潜在原告”，构成违背司法中立的不当招揽。
   - Lin 法官援引最高法院 *Hoffmann-La Roche Inc. v. Sperling*（493 U.S. 170, 174）反驳：司法中立规制的是通知文本内容而非集体规模；若潜在集体果真达数亿人，那恰恰源于被告被合理指控对极广泛求职人群实施歧视，**普遍性歧视绝不构成免于通知的特权**。
2. **“平等竞争机会”起诉资格与差异影响/差异对待分流（`ch00#L511-L568` `[PDF pp. 15–17]`）**：
   - Workday 援引 *Heath v. Google Inc.*（215 F. Supp. 3d 844）主张不合格求职者无权加入集体。法院区分指出：*Heath* 属**差异对待（disparate treatment）**案，而 *Mobley* 属**差异影响（disparate impact）**案，“个体胜任资格”并非初步举证要件；且原告同步寻求禁令救济，依据 *Carney v. Adams* 与 *Shea v. Kerry*，宪法第三条损害事实在于“被迫在不平等起跑线上竞争”，无需在初步认证阶段逐一审查申请者学历资质、投递数量或拒信率（个体损害赔偿留待审判第二阶段处理）。
3. **穿透客户保密协议与年龄代理变量可行性（`ch00#L605-L627` `[PDF pp. 18–19]`）**：
   - 法院查明 Workday 托管申请数据、可识别哪些客户开启了 AI 功能及 CSM 评分，且其客户保密合同明确包含**“法院命令例外（court order exception）”**；针对缺乏显式出生日期数据的障碍，法院参照 *Heath* 案对 Google `gHire` 数据库的处理，指出可采用**毕业年份或工作经历作为年龄代理变量（proxy for age）**定向发送通知，若定向不可行还可考虑社交媒体或平台电子公告通知（`#L64-L66, #L664-L668`）。
4. **拒绝“滑动标尺”防止程序拖延博弈（`ch00#L215-L253` `[PDF pp. 7–8]`）**：
   - 驳回 Workday 以已开展部分证据开示为由要求抬高第一步举证门槛的主张，警示“滑动标尺”会激励被告通过拖长早期开示或扣押关键材料来提前扼杀集体通知。

## 原文直引（Verbatim Quote）
> "If the collective is in the 'hundreds of millions' of people, as Workday speculates, that is because Workday has been plausibly accused of discriminating against a broad swath of applicants. Allegedly widespread discrimination is not a basis for denying notice." `[Mobley v. Workday, Inc., Doc. 128, p. 2; ch00_pages_1-20.md#L60-L63]`

> "And because the injury lies in the denial of an equal opportunity to compete, not the denial of the job itself, the Court need not inquire into the plaintiff’s qualifications (or lack thereof) when assessing standing." `[Mobley v. Workday, Inc., Doc. 128, p. 16 (quoting Shea v. Kerry, 796 F.3d 42, 50 (D.C. Cir. 2015)); ch00_pages_1-20.md#L541-L543]`

> "Workday states that '1.1 billion applications were rejected using Workday' during the time period at issue and 'any notice would still invite potentially hundreds of millions of potential plaintiffs to file their claims in this case.' (Dkt. No. 107 at 24–25 (emphasis in original).)" `[Mobley v. Workday, Inc., Doc. 128, p. 19; ch00_pages_1-20.md#L629-L631]`

## 语境说明与局限提示
本卡所涉裁定仅覆盖 **ADEA（40 岁及以上年龄歧视）** 下的 FLSA § 216(b) **选择加入（opt-in）条件集体**（起算日 `2020-09-24`），并不涵盖起诉状中涉及种族（Title VII）或残障（ADA）的 Rule 23 退出式集团认证（后者另行排期审理）。此外，法院虽确认“1.1 billion”系 Workday 在反对书状（Dkt. No. 107）中自行提出的粗略数字，但同时明确指出该数字忽略了集体定义中的限定条件（仅限开启 Workday AI 推荐且年满 40 岁的求职者，见 `p. 19`），引用时不可将 11 亿直接等同于实际适格原告人数。
