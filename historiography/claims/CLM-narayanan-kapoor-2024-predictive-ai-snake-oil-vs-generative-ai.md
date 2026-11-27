---
id: CLM-narayanan-kapoor-2024-predictive-ai-snake-oil-vs-generative-ai
type: claim
scholar: SCH-narayanan-arvind
work_title: "AI Snake Oil: What Artificial Intelligence Can Do, What It Can’t, and How to Tell the Difference"
publication_year: 2024
source_tier: A
perspectives:
  - sts-technopolitics
  - quantitative-cliometric
  - weberian-institutional
local_source_path: "sources/monographs/narayanan_kapoor_2024_ai_snake_oil/ch06_chapter_3_why_can_t_ai_predict_the_futur.md#L103-L207"
original_pages: "Ch. 1 (pp. 1-35, epub:OEBPS/xhtml/08_ch1.xhtml, ch04_chapter_1_introduction.md#L8-L326); Ch. 2 (pp. 36-59, epub:OEBPS/xhtml/09_ch2.xhtml, ch05_chapter_2_how_predictive_ai_goes_wrong.md#L8-L294); Ch. 3 (pp. 60-98, epub:OEBPS/xhtml/10_ch3.xhtml, ch06_chapter_3_why_can_t_ai_predict_the_futur.md#L8-L371)"
targets_cards:
  - CON-algorithmic-management
  - CON-technological-determinism
  - THE-social-shaping-of-technology
debate: DEB-automation-productivity-bandwagon
supports:
  - CLM-crawford-2021-ai-classification-surveillance-and-state-power
  - CLM-doctorow-2025-ai-bubble-vs-labor-discipline-myth
rebuts: []
qualifies:
  - CLM-crawford-2021-ai-classification-surveillance-and-state-power
---

## 核心论断命题（Thesis）
“人工智能”并非单一技术，将**生成式 AI（generative AI）**、**预测型 AI（predictive AI）**与**内容审核 AI（content moderation AI）**混为一谈，是导致公共讨论失焦与商业欺诈横行的根源：生成式 AI 与清晰图像人脸识别（2014–2020 年 NIST 错误率降 **50 倍**至 **0.08%**）已取得真实进展，其风险主要来自滥用、过度依赖或监控权力集中（即“有效但可能有害”）；而**“AI 蛇油（不能且不可能按宣传起效的 AI）”高度集中于预测人类未来社会结果的预测型 AI**。预测型 AI 的失败并非暂时的算力或数据瓶颈，而是根植于因果反事实缺失、不透明博弈、过度自动化与“人类监督”掉包、人群分布偏移与代理变量放大不平等五重系统缺陷，以及由不可约随机误差、未观测关键特征、“80 亿人问题”、累积优势反馈与反身行为调整构成的社会预测根本极限。

## 论证链条与经验依据（Reasoning & Evidence）
1. **三类 AI 严格分类与“真实性 × 危害性”二维辨识（Ch. 1，`ch04_chapter_1_introduction.md#L8-L171, L284-L316`）**：
   - 对比生成式 AI（ChatGPT 两月破 **1 亿**用户；截至 2023 年中图像模型生成逾 **10 亿张**、Stable Diffusion 下载逾 **2 亿次**，虽常编造事实如 Google Bard 宣传出错致市值瞬跌 **1,000 亿美元**，但技术能力真实且长期具潜力）与预测型 AI（Medicare 误判 85 岁患者 17 天出院断保；2013 年 Allstate 借定价算法造出高龄“冤大头名单”，虽遭马里兰州否决却在至少 **10 个**州运行；招聘视频 30 秒判定性格无同行评议验证）。
   - 以人脸识别纠偏笼统批判：清晰照片下信息已内在于图像，不同于凭面孔猜情绪/性别认同的伪科学，其真正危险在于**“因高度准确而被用于监控”**（如麦迪逊广场花园 2022 年用人脸识别禁入对方律所律师、Rite Aid 零售监控数千次误指偷窃被 FTC 禁用 5 年）。
   - 揭露学界可重复性危机（2023 年宣称 **97% 准确率**预测热歌论文因数据泄漏纠错后等同随机猜测；系统综述审查逾 **400 篇**新冠胸片 AI 论文发现**无一具备临床价值**）与商业“偏见审计”障眼法（作者团队调研约 **50 项**应用，发现 Pymetrics、HireVue 等仅许外部审计种族/性别偏见、禁止审计产品是否有效——无效随机数发生器最易显得“无偏见”）。
2. **预测型 AI 落地的五重内生失灵（Ch. 2，`ch05_chapter_2_how_predictive_ai_goes_wrong.md#L89-L294`）**：
   - **(1) 预测准不等于决策对**：1997 年肺炎模型因历史数据中哮喘患者均直转 ICU 而反将哮喘判为“低风险”，忽视干预改变系统本身的因果反事实；2018 年高血压预测模型竟将“服用降压药”作特征虚增精度。
   - **(2) 不透明性诱发策略博弈**：全美 **四分之三**雇主用自动工具筛简历；记者实测慕尼黑招聘 AI **Retorio** 发现戴围巾/眼镜或背景添书架即大幅提分，另项研究将简历从 PDF 改纯文本即变性格评分。
   - **(3) 过度自动化与“人类监督”诱饵切换**：荷兰育儿津贴反欺诈算法（2013–2019）误控约 **30,000 名**家长（含以土耳其/摩洛哥/东欧国籍作特征），税务局被罚 **370 万欧元**且 2021 年内阁总辞；密歇根州失业算法（2013–2015）误收 **2,100 万美元**；澳洲 Robodebt（2016–2020）误收 **7.21 亿澳元**。厂商出事便退回“需人类监督”小字，但 2022 年多伦多海滩水质 AI 误开放 **64%** 不安全日而人类监督员**从未**推翻；UnitedHealth 威胁解雇不同意错误率逾 **90%** AI 的员工；飞行员模拟实验显示自动化偏见令 **75%** 关错引擎（纸质清单仅 **25%**）。
   - **(4) 分布偏移与路灯效应**：审前工具 **ORAS** 仅凭俄亥俄州 **452 名**被告训练即推全美；**PSA** 虽用 300 辖区 **150 万**样本，2015 年引入库克县后“高风险”者实际暴力再犯率仅为训练集 **十分之一**，致数千人无端羁押数月；阿勒格尼县儿童受虐预测工具（AFST）仅采公共福利数据、无私人医保富人记录，系统性把审查路灯照向穷人。
   - **(5) 代理变量放大不平等**：**Optum Impact Pro** 用“医疗支出”代理“健康需求”，令同等病情黑人更难进入高风险照护项目；**COMPAS** 用受警务种族差异扭曲的“逮捕记录”代理“犯罪”。
3. **社会结果不可预测性的跨领域实证（Ch. 3，`ch06_chapter_3_why_can_t_ai_predict_the_futur.md#L103-L371`）**：
   - **脆弱家庭挑战赛（Fragile Families Challenge）**：追踪全美 **20 余城逾 4,000 名儿童**出生至 15 岁、每人采集 **10,000+ 变量**，由普林斯顿团队封存 15 岁真实数据杜绝泄漏，邀全球 **160 支团队**预测 6 项结果（GPA、被驱逐、物质困难等）。结果最佳 AI 模型**仅略优于抛硬币**，且较仅含 **4 个特征**（母亲种族、婚姻、教育及 9 岁表现）的传统回归基线毫无实质优势（注：原书正文作此定性对比，未刊具体 $R^2$ 数值）。回访最难预测家庭暴露出如“邻居辅导功课并喂蓝莓”等海量不可观测关键变量；加之噪声与时空漂移，构成 Salganik 所称**“80 亿人问题”**（待荷兰 **1,720 万人 / 14 亿关系**国家级网络竞赛进一步检验）。
   - **刑事司法与成功/聚合体预测极限**：ProPublica（2016）核查布劳沃德县 **10,000 人** COMPAS 数据，未再犯黑人误标高风险率 **45%** 对白人 **23%**，且该 137 问黑箱**相对准确率仅 64%**（随机 50%），仅用“年龄 + 前科次数”两变量即可打平。文化与职业成功受**累积优势（富者愈富）**支配——Salganik **14,000 余人 / 8 个平行音乐世界**实验与荷兰博士后基金分数线微差自然实验（过线者 8 年获资额翻倍）及社交媒体“迷因彩票”（不足十万分之一推文转发破千、YouTube 最热视频达中位数 **40 倍**、TikTok 达 **64 倍**）均证随机性与初期运气被剧烈放大。宏观层面，Turchin 历史动力学库（截至 2017 年仅 **456 个**政治单元、**1,500** 变量）样本过小，而新冠疫情因变异冲击与人类防护/解封反身调整将再生数长期钉在 **1.0** 刀锋均衡，彻底挫败大流行精准预测。

## 原文直引（Verbatim Quote）
> "Predictive AI is currently used by both companies and governments, but that doesn’t mean it works. It’s hard to predict the future, and AI doesn’t change this fact. Sure, AI can be used to pore over data to identify broad statistical patterns—for instance, people who have jobs are more likely to pay back loans—and that can be useful. The problem is that predictive AI is often sold as far more than that, and it is used to make decisions about people’s lives and careers. It is in this arena that most AI snake oil is concentrated." `[Ch. 1, pp. 1-3 / epub:OEBPS/xhtml/08_ch1.xhtml, ch04_chapter_1_introduction.md#L16]`

> "This is a familiar pattern. AI developers use a bait and switch when it comes to human oversight. They sell predictive AI based on the promise of full automation. Eliminating jobs and saving money is a big part of their pitch. But when AI fails, developers retreat to the fine print, saying that it shouldn’t be used without human oversight." `[Ch. 2, pp. 48-51 / epub:OEBPS/xhtml/09_ch2.xhtml, ch05_chapter_2_how_predictive_ai_goes_wrong.md#L197]`

> "To Matt’s surprise (and disappointment), none of the models performed very well—the best models were only slightly better than a coin flip. And complex AI models showed no substantial improvement compared to the baseline model consisting of just four features." `[Ch. 3, pp. 70-73 / epub:OEBPS/xhtml/10_ch3.xhtml, ch06_chapter_3_why_can_t_ai_predict_the_futur.md#L128]`

## 语境说明与局限提示
本卡严格基于第 1、2、3 章完整顺读提炼（**未读第 4 章生成式 AI 发展史、第 6 章内容审核 AI 详论与第 7 章神话持续机制**）。其对知识库争鸣的核心修正（`qualifies`）在于：一方面用严谨的计算机科学与社会学实证强力佐证了 Crawford（2021）、McQuillan（2022）与 Doctorow（2025）对招聘、福利、医疗与司法算法泡沫的批判；另一方面则鲜明反对“把所有 AI 一竿子打翻”，坚持将**结构性失灵的预测型 AI**与**确实有效但存在滥用与分配冲突的生成式 AI / 人脸识别**加以切割，避免因误判技术边界而错失精准问责与规制靶心。局限在于案例高度集中于美国本土制度与商业生态（作者在 `ch04#L341` 脚注自承），且未对非美语境下的大规模国家人口数据预测实践给出终局检验（仅提及荷兰网络竞赛尚在进行中）。
