---
id: CLM-davies-2024-accountability-sinks-and-ibm-1979-principle
type: claim
scholar: SCH-davies-dan
work_title: "The Unaccountability Machine: Why Big Systems Make Terrible Decisions—and How the World Lost Its Mind (Profile Books / Univ. of Chicago Press, 2024)"
publication_year: 2024
source_tier: A
local_source_path: "sources/monographs/davies_2024_unaccountability_machine/ch06_1_something_s_up.md#L58-L114"
original_pages: "Intro & Chs. 1, 3 (epub:intro.xhtml, ch01.xhtml, ch03.xhtml)"
targets_cards:
  - CON-accountability-sink-and-moral-crumple-zone
  - CON-algorithmic-management
  - CAS-2024-2026-open-source-ai-slop-revolt-and-policies
debate: DEB-software-engineering-labor-process-and-ai-coding
perspectives:
  - weberian-institutional
  - sts-technopolitics
  - historical-comparative
supports:
  - CLM-elish-2019-moral-crumple-zones-and-human-in-the-loop-liability
  - CLM-doctorow-2025-reverse-centaur-and-accountability-sink
rebuts: []
qualifies:
  - CLM-kim-yegge-2025-vibe-coding-chop-and-head-chef-orchestration
---

## 核心论断命题（Thesis）
现代大型企业与公共机构普遍陷入了一种结构性的“问责萎缩”：根据**问责基本定律（The Fundamental Law of Accountability）**——行为主体能够改变一项决策的程度严格等于其能为该决策承担责任的程度——管理阶层为规避个人担责的心理痛苦、同侪冲突与法律诉讼风险，有意识地将决策权移交给僵化的规则手册、外部评级指标或计算机算法，并切断受影响者向上申诉改判的反馈回路，从而建成吸收负面后果却“无人可被追责”的**“责任黑洞（accountability sink）”**；除非遭受外界人为干预，现代科层组织将持续自我重组以消减可归属于个人的责任，直至未预见的边界异常累积引爆系统性危机。

## 论证链条与经验依据（Reasoning & Evidence）
1. **责任黑洞的双要件构造与信息断链（`ch06_1_something_s_up.md#L52-L78`）**：
   - 责任黑洞并非单纯让基层计时工充当人肉盾牌，而是**“前台执行人员 + 禁止向上级管理层申诉推翻规则的硬性政策”**的制度组合。一旦允许某位管理者基于具体情境覆写政策，该管理者便重新暴露于个人问责之下；因此，为维持责任黑洞运转，系统必须阻断受决策影响者（the decided-upon）的反馈改变系统运行，导致规则所隐含的简化世界模型在遭遇预期外输入时产出荒诞乃至残忍的结果。
2. **1999 年阿姆斯特丹史基浦机场碎松鼠案与企业“人肉防撞区”（`ch06_1_something_s_up.md#L79-L114`）**：
   - 440 只缺检疫文件的进口地松鼠运抵史基浦机场后，既无法转运雅典亦无人有权退回北京，地面工人遂按农业部常规流程将其投入家禽碎肉机销毁；事后荷航（KLM）管理层一面承认员工遵循指令“形式上正确”，一面指责基层工人犯了“评估错误（assessment mistake）”。Davies 指出，指望平时 `99%` 时间被严令服从规程的棚屋工人在第 `100` 次突然自作主张违抗政府命令在心理学与管理学上均极不现实；该政策机制实质发挥了类似汽车防撞区（crumple-zone）的预期功能——保护高层制定者免于亲自下达残忍命令的责任。
3. **企业黑箱、波音 737 MAX 替罪羊与英国 2020 年考试算法灾难（`ch08_3_aliens_among_us.md#L117-L154`）**：
   - 复杂组织本身即类似约翰·塞尔“中文屋”的决策黑箱：波音 737 MAX 两起致命空难后仅一名中层技术试飞员 Mark Forkner 遭刑事起诉（终获无罪），高管与公司刑事意图因层级阻隔全身而退；2020 年英国教育部 A-Level 估分算法在“无人明确下令牺牲个体”的情况下被研究部门设定为拟合历史分数分布（“对平均数公平”），系统性惩罚贫困学区大班尖子生并优待私立小班，崩溃撤回后负责大臣反获封爵——印证了**问责递减原理（Principle of Diminishing Accountability，`ch06#L193`）**。

## 原文直引（Verbatim Quote）
> "The fundamental law of accountability: the extent to which you are able to change a decision is precisely the extent to which you can be accountable for it, and vice versa. The construction of accountability sinks has damaging implications for the flow of information. For an accountability sink to function, it has to break a link; it has to prevent the feedback of the person affected by the decision from affecting the operation of the system." `[Ch. 1, epub:ch01.xhtml, ch06_1_something_s_up.md#L68-L69]`

> "In any case, it is neither psychologically plausible nor managerially realistic to expect someone to follow orders 99 per cent of the time and then suddenly act independently on the hundredth instance. ... This property of there being ‘nobody to blame’ is the definition of what constitutes an accountability sink." `[Ch. 1, epub:ch01.xhtml, ch06_1_something_s_up.md#L101, L110]`

> "The principle of diminishing accountability: Unless conscious steps are taken to prevent it from doing so, any organisation in a modern industrial society will tend to restructure itself so as to reduce the amount of personal responsibility attributable to its actions. This tendency will continue until crisis results." `[Ch. 1, epub:ch01.xhtml, ch06_1_something_s_up.md#L193]`

## 语境说明与局限提示
Dan Davies（前英国央行经济学家与投行分析师）在 2024 年出版的这部专著为当代科技批判（如 Cory Doctorow 2025“逆向半人马”与 Sean Goedecke 2026 软件工程问责论，以及行业内常与本书并置引述的 1979 年 IBM 内部培训幻灯片 *“计算机永远无法被问责，故绝不能作管理决策”*）提供了最完整的组织控制论奠基。需注意 Davies 本人在第 1 章末尾与第 3 章作出的重要方法论自我限定：（1）并非一切责任黑洞皆属恶意逃责——普通法先例传统与反歧视明文规章亦通过限制个人任意裁量防范偏见，关键区别在于是否存在长期声誉反馈与纠错上诉机制；（2）在超大规模复杂组织中，管理者逃避责任往往并非源于个人狡诈，而是因为系统反馈回路呈组合爆炸增长，连 CEO 自身亦丧失了对全局因果链的可理解性。
