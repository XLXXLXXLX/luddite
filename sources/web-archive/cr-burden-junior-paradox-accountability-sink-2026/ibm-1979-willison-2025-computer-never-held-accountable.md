---
source_url: "https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/"
retrieved_at: "2026-11-28"
published_date: "2025-02-03"
author: "IBM 内部培训讲义原作者（1979，佚名）、Simon Willison 及 Hacker News 社区讨论者"
edition_note: "结构化文献考据与社区接受史卷宗，非全文镜像。基于 Simon Willison 2025-02-03 考据博文《A computer can never be held accountable》（HTTP 200 原文直读）与同日 Hacker News 热门讨论串 id=42923870（检索日 445 points / 295 comments，HTTP 200 JSON 树核验），完整还原 1979 年 IBM 幻灯片的实物流传史、洪水损毁记录、透光背面残文及 2025–2026 年工程师对算法免责牌的批判。"
epistemic_tier: "B级"
title: "IBM 1979 培训幻灯片考据与复兴：“计算机永远无法被追责，因此绝不能做管理决策”"
---

# IBM 1979 培训幻灯片溯源与 2025–2026 复兴：“计算机永远无法被追责”

## 1. 文献定位与实物溯源考据

在 2025–2026 年围绕 AI 编码审批、自动化裁员与算法治理的技术讨论中，一张白底黑字、全大写无衬线排版的 1979 年 IBM 内部培训幻灯片照片成为引用率最高的“历史箴言”：

> **A COMPUTER CAN NEVER BE HELD ACCOUNTABLE**  
> **THEREFORE A COMPUTER MUST NEVER MAKE A MANAGEMENT DECISION**

经 Simon Willison（`2025-02-03`，`<https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/>`）及技术档案追索者 Jonty Wareing 与 IBM 企业档案馆（IBM Corporate Archives）往来核查，该文献的确切流传链路如下：
1. **首次公开**：Twitter/X 用户 `@bumblebike` 于 **2017 年 2 月**整理父亲遗留的工作资料时首次拍下并上传该页照片，确认出自一份 **1979 年 IBM 内部培训活页夹（internal training binder）**。
2. **原件损毁与馆藏缺失**：`@bumblebike` 于 **2021 年 12 月**证实，该纸质原件已于 **2019 年的一场洪水**中随个人财物一同损毁，向 IBM 退休员工俱乐部线上聚会询问亦因年代久远无果；Jonty Wareing 联系 IBM 官方档案馆后获复：当年 IBM 各地分支机构经常自行编印内部培训讲义而未呈缴总部归档，故中央档案馆无存本。
3. **纸张透光背面残文（《The Computer Mandate》）**：由于老式讲义纸张较薄，照片中隐约透出下一页标题 **`THE COMPUTER MANDATE`** 及若干关键残句（经社区图像增强与 HN `id=42930366` 等比对识别，仅录可辨识实词残片，不采信大模型补全推测）：涉及 *“too little authority”*、*“overshadowed or re-directed by line management”*、*“with too little responsibility and too little accountability”* 以及计算机只能 *“perform as pre-directed by the programmer whenever instructed to do so”*。其核心管理哲学十分清晰：**权力（Authority）与可追责性（Accountability）必须严格对称，程序员预设指令运行的机器不具备道德与组织担责主体资格。**

---

## 2. Hacker News 295 楼争鸣：从“管理禁令”到“刻意构造免责盾牌”（`id=42923870`）

2025 年 2 月 3 日该文登上 HN 首页（`445 points / 295 comments`），讨论迅速超越怀旧，直指当代企业部署 AI 智能体的隐秘政治经济学动机：

### 2.1 逆向激励：管理层恰恰因为“计算机无法被追责”才疯狂引入计算机！
高赞评论者 `_Algernon_`（`id=42929842`）一针见血地翻转了 IBM 1979 幻灯片的逻辑：**IBM 当年把“机器不能担责”当作禁止机器做决策的理由；而当代官僚与高管却恰恰为了逃避追责，才迫不及待地把决策权塞给机器！** 该评论引证媒介理论家尼尔·波兹曼（Neil Postman）在《技术垄断》（*Technopoly*, 1992）中的经典预警：

> "[B]ureaucrats can be expected to embrace a technology that helps to create the illusion that decisions are not under their control. Because of its seeming intelligence and impartiality, a computer has an almost magical tendency to direct attention away from the people in charge of bureaucratic functions and toward itself, as if the computer were the true source of authority."（Neil Postman 1992，转引自 HN `id=42929842`）

评论者 `Barrin92`（`id=42924173`）进一步结合软件工程老笑话（“受过职业伦理训练的软件工程师绝不会写 `DestroyBaghdad` 函数，而是写一个通用的 `DestroyCity(city)` 函数再把巴格达作为参数传进去”）指出：**“‘算法出了故障（The algorithm malfunctioned）’已经成为当代最大的免死金牌之一；随着自主智能体普及，故意在决策链条中插入机器以稀释个人责任的做法只会愈演愈烈。人们总在追问‘哪个模块坏了’，却诡异地不去追问‘当初是谁决定把它部署上线的’。”**

### 2.2 什么是真正的“Accountable”？——“给出账目（Make an Account）”的能力危机
针对部分技术乐观派（如 `canterburry`, `id=42924102`）声称“追责只是为了防止再犯，给机器改代码重训比惩罚人更有效”，资深评论者 `michael1999`（`id=42924795`）从词源学与工程审计角度作出严格界定：
- **追责（Accountability）的第一步不是解雇或坐牢，而是被传唤时能够“交出因果账目、解释清楚为什么这么做（make an account of the facts / explain yourself）”**——说明输入如何导出输出、采用了何种阈值标准、历史阈值如何变更、上游数据可靠性几何。
- 传统黑箱系统只会冷冰冰地吐出 *“Computer says no”*；**而大语言模型（LLM）带来的全新诡谲之处在于：它看似具备了滔滔不绝“自我解释”的能力，但它交出的那份“事后解释账目”本身往往是彻头彻尾的统计幻觉（confabulation）！**

### 2.3 风险转嫁的商业史谱系（`somat`, `id=42930135`）
评论者将自动驾驶、银行芯片卡（EMV PIN）与 AI 辅助决策并置：正如银行推广芯片密码卡在提升安全性的同时，在法律举证上成功将盗刷责任从“银行风控失职”转嫁为“持卡人保管密码不善”，自动驾驶厂商与 AI 编码工具厂商保留名义上的“人类驾驶员 / 人类 PR 审批人”，核心商业算计正在于转移事故发生时的最终法律责任。

---

## 3. 认识论层级与研究价值

- **信源等级（B级）**：1979 年原始印刷品虽已在 2019 年洪水中灭失（故不标 S 级原件，按经多方独立证人核实的数字影像考据标 B 级），但其来源链条清晰透明、无伪造嫌疑。
- **跨卷衔接**：本卷提供了“计算机不可追责”的早期企业训诫基准；关于这一机制如何在现代控制论中演化为结构化的“责任黑洞（Accountability Sink）”与“道德溃缩区（Moral Crumple Zone）”，详参同批归档的第 11、12 卷。
