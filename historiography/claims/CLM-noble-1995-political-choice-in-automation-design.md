---
id: CLM-noble-1995-political-choice-in-automation-design
type: claim
scholar: SCH-noble-david
work_title: "Progress Without People: In Defense of Luddism"
publication_year: 1995
source_tier: A
local_source_path: "sources/monographs/noble_1995_progress_without_people/ch03_pages_76-100.md#L137-L570"
original_pages: "pp. 63-85, 112-123 (1993 Charles H. Kerr ed., PDF pp. 77-99, 126-137)"
targets_cards:
  - CON-deskilling-labor-process
  - CON-technological-determinism
  - CON-algorithmic-management
debate: DEB-automation-productivity-bandwagon
supports:
  - CLM-mueller-2021-actually-existing-automation-and-control
  - CLM-acemoglu-johnson-2024-productivity-bandwagon-critique
rebuts: []
qualifies:
  - CLM-acemoglu-johnson-2024-endogenous-direction-ai-choice
  - CLM-sale-1995-technology-non-neutrality
---

## 核心论断命题（Thesis）
流行观念把自动化技术的演化想象成经由客观“技术筛子（工程师效率）”与“经济筛子（商人成本核算及市场竞争）”双重自然选择的达尔文过程，但战后工业自动化档案彻底证伪了这一神话。一项技术设计是否被视为“可行（viable）”，本质上首先是一项**政治与权力选择**：管理层对车间控制权本身（甚至宁可牺牲产量与利润）的执念、工程师与权力共谋的“防呆=防工（idiot-proofing = worker-proofing）”权威设计习惯、以及美国军方以“命令—性能—现代方法”为核心且漠视成本的巨额采购补贴，共同选择了排挤熟练机工的数控机床（NC）而排挤“记录-回放”方案并淘汰了同样可行甚至更经济高效的“记录-回放（record-playback）”等替代方案。

## 论证链条与经验依据（Reasoning & Evidence）
1. **拆穿“技术筛子”：权威关系决定可行性与 GE 林恩厂反证**：诺布尔查阅 MIT 十年数控机床项目档案，发现工程师与军方官员和企业经理往来频密，却无一纸与金属加工一线机工沟通的记录（`ch03#L39-L76`）。工程师自上而下的设计思维把工人干预一律视作“人为误差”，将“防呆设计”等同于管理层的“防工人设计”（内布拉斯加州林肯市某厂甚至专门雇佣智商相当于 12 岁的智力障碍者看管数控机床并称赞其顺从重复，`ch03#L430-L570`）。管理层视控制为目的本身：1960 年代末通用电气（GE）林恩厂在数控车床冲突后试行赋予工人更大自主权并取消工头的 QWL 项目，结果设备利用率、产出与质量全面提升，废品、停机与旷工齐降；然而仅一年多后，当工会要求将其推广至全厂时，高层因恐惧丧失控制权竟宁弃效率收益而强行废除该计划（`ch03#L218-L267`）。
2. **空军巨额补贴数控（NC）排挤“记录-回放”方案并淘汰了同样可行与美国机床竞争力反噬**：1940 年代已出现模拟式“记录-回放（record-playback）”控制（Eric Leaver 等）、Specialmatic（F. P. Carruthers）与模拟零件编程（David Gossard）等方案——由熟练机工手动加工首件、磁带录制动作并回放复制，无需昂贵计算机与独立编程员，特别契合小批量生产且首件即准。但美国空军投入逾 **6,000 万美元** 包办 MIT 研发、昂贵 APT 软件及批量采购，追求高度集中“缩短命令链”和五轴复杂军机零件，致使全行业放弃更实惠的替代方案（`ch03#L494-L555`; `ch05#L476-L698`）。军工“性能至上、成本漠视”导向还令美国机床商脱离民用市场，反被注重廉价易用的日德机床击败，致使美国于 **1978 年** 首次自 19 世纪以来沦为机床净进口国（`ch03#L676-L695`; `ch05#L699-L720`）。即便微处理器 CNC 后来使机台现场编辑成为可能（挪威 Kongsberg 厂民品线工人已夺回编辑权），军工体系仍强制将其并入中央 DNC 控制（同厂 F-16 线严禁工人编辑，`ch05#L726-L749`）。
3. **拆穿“经济筛子”与“市场幻象”**：在 MIT 通用汽车自动化研讨会上，满座专家拿不出自动化盈利的硬证据；某哈佛青年经济学家实地调查新英格兰 **60 家工厂** 检验新古典相对要素分析，发现工程师出身的采购决策者无论机器比人工便宜还是更贵都照买机器并篡改可行性报告；工厂几乎从不做投资后审计，借税法折旧优惠机器甚至“作为家具就能赚钱”；高管在机床展与高尔夫乡村俱乐部跟风攀比（Unimation 总裁 Engelberger 语），导致美国无一台 FMS 按预期运转（`ch03#L1027-L1307`）。所谓自由市场纠错纯属幻象：国防部官员直言空军项目养活了一批“为自动化而自动化”的承包商部门，通用电气等垄断巨头则凭国家补贴和内部腾挪把自动化工厂用作营销展厅与压迫工会的筹码（`ch03#L1365-L1470`）。
4. **三军塑造工业技术的长时段模式**：除空军数控外，陆军 19 世纪强推互换零件“统一性原则”（哈珀斯费里兵工厂工人与管理者抵制 40 年且 30 年产量不输斯普林菲尔德厂）与海军 1952 年发起、越战加速的集装箱化革命，共同构成了“性能—命令—现代方法”军事范式渗透民用经济的百年谱系（`ch05#L235-L475`）。

## 原文直引（Verbatim Quote）
> "The point is this: the viability of a design is not simply a technical or even economic evaluation but rather a political one. A technology is deemed viable if it conforms to the existing relations of power." `[Part Two, ch03_pages_76-100.md#L137-L140, Book p. 63 / PDF p. 77]`

> "the truth of the matter is that control is less a means to other ends than an end in itself. Indeed, as my own experience as a worker taught me, and my detailed study of automation at a large General Electric plant demonstrated beyond any doubt, managers will in the end do what is necessary for them to remain managers, whatever the technical, economic, or social costs." `[Part Two, ch03_pages_76-100.md#L218-L225, Book p. 65 / PDF p. 79]`

> "Thus, NC became the dominant and, ultimately, the only technology for automating metalworking--the sole survivor and hence seemingly the best history had to offer, in the Darwinian view of technological progress. But, as we have now seen, this result was not the outcome of some natural selection by technical reason. Rather, it was the product of political selection by those powerful few seeking to retain and enlarge their social control, in league with those technicians who seek perfection in a world of idiots." `[Part Two, ch03_pages_76-100.md#L542-L555, Book p. 70 / PDF p. 84]`

> "In terms of manufacturing needs of the metalworking industry, therefore, it would have been rational to proceed with both technologies, the one for the bulk of metalworking operations, the other (NC) for subsidized military work. But the needs of the Air Force proved hegemonic: when it gave the signal for the development of NC and guaranteed lucrative returns for machine tool and control manufacturers, everyone jumped aboard." `[Part Two, ch05_pages_126-150.md#L650-L664, Book p. 120 / PDF p. 134]`

## 语境说明与局限提示
诺布尔基于 MIT 与军工档案的一手案例（其详本见 *Forces of Production*, 1984），对技术决定论、新古典“相对要素成本”假设以及 Sale 式“计算机必然单一内在逻辑”均构成硬核实证反驳，也直接支撑了 Acemoglu & Johnson（2024）关于“技术方向可塑”与 Mueller（2021）关于“现实存在的自动化出于控制而非效率”的论证。需注意，他在 Part Two 同时提出了一段更具推测性的心理文化假说（将自动化狂热归因于全男性工程师群体的“产翁制/子宫嫉妒”创生强迫症，`ch03#L813-L934`），诺布尔本人亦注明其属“speculation”，在学术引用时宜将其与前述军工—管理档案硬证据区隔对待。
