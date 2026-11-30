---
id: CLM-wave23-mobley-2025-vendor-agency-and-csm-recommendation-scope
type: claim
scholar: SCH-us-ai-governance-and-coalitions
work_title: "Derek Mobley v. Workday, Inc., Case No. 3:23-cv-00770-RFL, Order Granting Preliminary Collective Certification (N.D. Cal. Doc. 128, May 16, 2025)"
publication_year: 2025
source_tier: S
local_source_path: "sources/primary/mobley_v_workday_2025_collective_cert/ch00_pages_1-20.md#L304-L410"
original_pages: "Doc. 128, pp. 3–4, 9–13, 17–18"
targets_cards: ["CAS-2024-2026-ai-hr-hiring-arms-race-and-perf-surveillance", "CON-accountability-sink-and-moral-crumple-zone", "CON-algorithmic-management"]
debate: DEB-software-engineering-labor-process-and-ai-coding
supports: ["CLM-ajunwa-2023-automated-hiring-platforms-and-algorithmic-discrimination", "CLM-cursor-copilot-workday-eu-2025-2026-ai-hr-and-trajectory-capture"]
rebuts: []
qualifies: []
---

## 核心论断命题（Thesis）
美国加州北区联邦地区法院在 *Mobley v. Workday, Inc.*（`Doc. 128`, 2025-05-16）中，通过划定**“雇主自操作 Excel 电子表格”与“参与决策的 AI 推荐系统”之间的法理界碑**，首次在集体诉讼认证阶段击穿第三方招聘 SaaS 供应商构筑的“责任黑洞”：只要雇主启用了 Workday 的 AI 评分、排序、排名或筛选功能（如 Candidate Skills Match 输出 `'low'` 评分），即便算法本身不具备自动发拒信的最终权力，仍构成联邦反歧视法代理人责任下的“统一政策”，使跨雇主求职者具备共同举证基础。

## 论证链条与经验依据（Reasoning & Evidence）
1. **Excel 电子表格界碑（`ch00_pages_1-20.md#L128-L140, #L393-L410` `[PDF pp. 4, 12]`）**：
   - Rita F. Lin 法官援引此前驳回动议令（Dkt. No. 80）并进一步精确界定集体边界：若求职者仅按雇主自行指定的条件经由 Workday 被筛选，则 Workday 无异于“雇主用来按年龄排序的 Excel 电子表格”，不承担代理人责任、该求职者亦不纳入集体；但一旦雇主启用 Workday 的 AI 推荐功能，软件即不再“机械执行雇主标准”，而是实质参与决定谁能迈过面试门槛。
2. **以官网与质询自认反击“不提供推荐”抗辩（`ch00#L304-L360` `[PDF pp. 9–11]`）**：
   - Workday 辩称自己“不推荐、不筛除、不预测胜任概率”，故集体成员为零。法院列举三项记录予以驳斥：（1）Workday 官网明文宣称提供“由 AI 与机器学习驱动的职位推荐”；（2）Workday 在证据开示中自认其 **Candidate Skills Match（CSM）** 用 AI 解析职位与简历并向雇主输出 `'strong,' 'good,' 'fair,' 'low,' 'pending,' and 'unable to score'` 六档评分；（3）原告主张 **Workday Assessment Connector（WAC）** 整合 pymetrics 神经科学数据且仅以在职员工训练，易复制同质化用工结构。
3. **“参与决策”宽于“自动拒绝”（`ch00#L344-L351, #L572-L596` `[PDF pp. 10, 17–18]`）**：
   - 法院裁定，即便采信 Workday 关于其 AI 不能脱离雇主参与自动拒信的辩解，差异影响诉因所指的“参与决策过程”仍远宽于自动拒信——获评 `'low'` CSM 分数并传达给雇主即可能构成“被拒绝雇佣推荐”，从而确立集体成员三要件（经 Workday AI 评分/排序/排名/筛选；结果非推荐雇佣；结果传达给雇主或自动拒绝）。
4. **跨雇主差异不推翻统一政策（`ch00#L411-L445` `[PDF pp. 12–13]`）**：
   - 援引 *Ellis v. Costco Wholesale Corp.*（285 F.R.D. 492），指出不同客户雇主采信权重不同或部分雇主未显现歧视结果，不影响在全平台层面对统一 AI 推荐系统的净差异影响进行统计举证。

## 原文直引（Verbatim Quote）
> "In that hypothetical scenario, Workday would be no different from an excel spreadsheet operated by the employer that sorted employees by age, so that the employer could refuse to interview those above a certain cutoff. (Dkt. No. 80 at 11.) As previously held in the motion to dismiss order, Workday would not be liable under an agency theory in that scenario." `[Mobley v. Workday, Inc., Doc. 128, p. 12; ch00_pages_1-20.md#L402-L406]`

> "But Mobley’s disparate impact claim is based on the theory that Workday’s AI 'participat[es] in the decision-making process,' a concept that is broader than auto-rejections. (Dkt. No. 80 at 9.) Therefore, even if Workday is taken at its word that its AI recommendation system cannot auto-reject an applicant, Workday is incorrect that the proposed collective is memberless. An individual who received a 'low' CSM score, for example, could qualify as having been denied an employment recommendation." `[Mobley v. Workday, Inc., Doc. 128, p. 10; ch00_pages_1-20.md#L346-L351]`

## 语境说明与局限提示
本裁定仅为 FLSA/ADEA 两步法中的**第一步初步条件认证**（`preliminary collective certification`，仅适用“实质主张”标准），并未对 Workday 算法是否实际构成歧视作出实体责任认定，亦未裁定“何种分数档位以下构成拒绝推荐”（交由双方协商界定，见 `p. 11, p. 18 n. 7`）。Workday 在证据开示完成后仍可在第二步动议撤销认证（decertification），主张其 AI 实为机械执行雇主偏好或未以统一方式运作（`p. 12–13`）。
