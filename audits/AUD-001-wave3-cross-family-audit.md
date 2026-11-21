# Wave 3 首批建库异源交叉审计

**P0 20 项 · P1 11 项 · P2 1 项。** 同一错误在多处传播时按一个缺陷计数，每处修订分别列在替换矩阵中。

定向复核 5 张概念卡、5 张争鸣卡、6 张事件及地域或制度卡、概念系谱表和 L2 编年卷。直引从抽取当时的 39 张论断卡中，以文件名排序后用 Python `Random(20261121).sample(..., 6)` 无放回抽取。逐段核对正文、原书页码和本地行号，英文 PDF 的断行、连字与抽取标点按原版排印语义核对。

## P0

### P0-01 《破坏织机法》的立法、废止日期和适用范围混写

2 月 14 日为下院提案，3 月 20 日为御准。原法预定 1814 年 3 月 1 日失效，1813 年 12 月 20 日已由 54 Geo. III c. 42 废止并保留先前行为的追诉效力。第 I 条列举针织、织袜、蕾丝业的特定毁坏行为，并包含为相关行业备料或纺纱的设备。按同一条款直接解释毛呢整理攻厂案会错置法源。[下院提案](https://api.parliament.uk/historic-hansard/commons/1812/feb/14/frame-breaking-and-nottingham-peace-bills) [1812 年法原件](https://www.legislation.gov.uk/ukpga/Geo3/52/16/pdfs/ukpga_18120016_en.pdf) [1813 年废止法原件](https://www.legislation.gov.uk/ukpga/Geo3/54/42/pdfs/ukpga_18130042_en.pdf)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [POL-1812-frame-breaking-act.md:9](../cards/policies/POL-1812-frame-breaking-act.md#L9) | ` start_ns: "1812-02-14" ` | ` start_ns: "1812-03-20" ` |
| [POL-1812-frame-breaking-act.md:10](../cards/policies/POL-1812-frame-breaking-act.md#L10) | ` end_ns: "1814-03-01" ` | ` end_ns: "1813-12-20" ` |
| [POL-1812-frame-breaking-act.md:19](../cards/policies/POL-1812-frame-breaking-act.md#L19) | ` 1812年2–3月英国议会针对诺丁汉郡大规模毁机紧急通过的《破坏织机法》（52 Geo. III c. 16），将毁坏织袜机与蕾丝机由流放罪升格为死刑。拜伦勋爵在上院发表著名演说强烈反对，但该法颁行后既未能彻底震慑约克郡与兰开夏，反因量刑过重导致民间噤声、线人枯竭。 ` | ` 1812年3月20日御准的《破坏织机法》将针织、织袜和蕾丝业的特定毁坏行为列为可判死的重罪。拜伦在上院反对该案。Thomis认为严刑可能妨碍告密。 ` |
| [POL-1812-frame-breaking-act.md:24](../cards/policies/POL-1812-frame-breaking-act.md#L24) | ` 将毁坏织袜机与蕾丝机升格为绞刑死罪（有效期至 1814 年，同年 7 月议会又进一步将非法秘密宣誓定为死罪） ` | ` 将法定范围内蓄意毁坏针织、织袜、蕾丝设备或在机货品等行为列为死罪。原定 1814 年 3 月 1 日失效，1813 年 12 月 20 日由 54 Geo. III c. 42 废止，废止前行为保留原法效力 ` |
| [POL-1812-frame-breaking-act.md:33](../cards/policies/POL-1812-frame-breaking-act.md#L33) | ` 1812-02 至 1814-03 ` | ` 1812-03-20 至 1813-12-20（先前行为保留效力） ` |
| [POL-1812-frame-breaking-act.md:35](../cards/policies/POL-1812-frame-breaking-act.md#L35) | ` 与谋杀、武装抢枪罪共同构成约克特别法庭大规模死刑判决（处决17人）的严酷刑罚背景 ` | ` 作为同时期严刑立法的背景。特别法庭各案的适用法条须按起诉书核对 ` |
| [POL-1812-frame-breaking-act.md:47](../cards/policies/POL-1812-frame-breaking-act.md#L47) | `` `1812-02-27` 拜伦勋爵在上院发表反对演说。 `` | `` `1812-02-27` 拜伦在上院反对该案。`1812-03-20` 原法御准。`1813-12-20` 后法废止原法并保留对先前行为的适用。 `` |
| [CON-luddism.md:48](../cards/concepts/CON-luddism.md#L48) | ` 1812-02 起 \| 将毁机定为死罪 ` | ` 1812-03-20 至 1813-12-20 \| 将特定针织、织袜和蕾丝业毁坏行为定为死罪 ` |
| [LOC-nottinghamshire.md:35](../cards/locations/LOC-nottinghamshire.md#L35) | ` 1812-02 起 \| 议会针对诺丁汉郡大规模毁机将破坏织袜机升格为死罪，但严刑反致乡村社区噤声拒不举报 ` | ` 1812-03-20 至 1813-12-20 \| 议会将特定毁坏行为列为死罪；Thomis认为重刑可能降低告密意愿 ` |
| [L2_1811_1817_classic_luddism.md:24](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L24) | ` 本条为提案，不把2月概括叙述当作御准日期。 \| H，附录 ` | ` 3月20日获御准（52 Geo. III c. 16），1813年12月20日被54 Geo. III c. 42废止，先前行为保留原法效力。 \| H，附录；52 Geo. III c. 16；54 Geo. III c. 42 ` |

### P0-02 《工匠法令》的两次废除互换

1813 年废的是治安官核定工资或工价的授权。1814 年废的是一般学徒资格限制，1809 年已对有关毛呢行业作特别撤销。卡片复述了 Thompson 本地中译 `ch20#L444-L445` 的倒置，30 万签名指保留学徒法规的请愿。 [1809 年毛呢法](https://www.legislation.gov.uk/ukpga/Geo3/49/109/pdfs/ukpga_18090109_en.pdf) [1813 年工资法](https://www.legislation.gov.uk/ukpga/Geo3/53/40/pdfs/ukpga_18130040_en.pdf) [1814 年学徒法](https://www.legislation.gov.uk/ukpga/Geo3/54/96/pdfs/ukpga_18140096_en.pdf)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-moral-economy.md:57](../cards/concepts/CON-moral-economy.md#L57) | `` 1813 年废学徒条款、1814 年废工资仲裁条款（30 万人请愿护法失败）（Thompson 1963, `ch20#L280, L444-L445`） `` | `` 1809 年先撤销毛呢业相关的强制学徒资格（49 Geo. III c. 109）；1813 年撤销治安官核定工资或工价的授权（53 Geo. III c. 40）；1814 年进一步撤销一般学徒资格限制（54 Geo. III c. 96）。Thompson 记载保留学徒法规的请愿获约 30 万签名（`ch20#L280`） `` |

### P0-03 霍斯福尔受袭和死亡同日化

上院秘密委员会报告分别记 1812 年 4 月 28 日受袭、4 月 30 日死亡。 [1812 年 7 月 14 日报告](https://hansard.parliament.uk/Lords/1812-07-14/debates/9efd4d14-6d0c-472b-9816-9e05612b2743/ReportFromTheSecretCommitteeAppointedToEnquireIntoTheLateDisturbances)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [LOC-west-riding.md:25](../cards/locations/LOC-west-riding.md#L25) | ` 4 月 28 日工厂主霍斯福尔遭伏击身亡 ` | ` 4 月 28 日工厂主霍斯福尔遭枪击，4 月 30 日伤重去世 ` |
| [L2_1811_1817_classic_luddism.md:51](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L51) | ` 27日为另一行动；不据“枪杀”简写认定当日死亡。 ` | ` 27日为另一行动。上院秘密委员会报告记其于4月30日死亡。 ` |

### P0-04 罗福尔兹异文已在同一引证出现，但被记作未见

Binfield Y11 编者注明确转述 Grey 的 4 月 12 日口径。上院报告也采用 12 日凌晨，并称至少另收到一名伤者死亡的消息。11 日夜是同一事件的编年主键，具名二人和报告中的未具名消息须各自归源。见 Binfield `ch14_yorkshire_documents.md#L749-L763`、Thomis `ch07_whereas_part_6.md#L436-L444`。[上院秘密委员会报告](https://hansard.parliament.uk/Lords/1812-07-14/debates/9efd4d14-6d0c-472b-9816-9e05612b2743/ReportFromTheSecretCommitteeAppointedToEnquireIntoTheLateDisturbances)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [EVT-1812-rawfolds-mill.md:54](../cards/events/EVT-1812-rawfolds-mill.md#L54) | ` 本轮Binfield、Thompson、Thomis和Navickas札记均采用1812-04-11夜。主键据此记录，不把跨午夜可能出现的次日口径另算一次袭击；具体小时与跨日边界本轮不强定。 ` | ` Thompson、Thomis等用4月11日夜这一事件日期；Binfield所录Grey函和上院秘密委员会报告用4月12日，后者明确作凌晨。主键采用11日夜。上院报告另载收到第三名伤者死亡的消息，未在此确认身份。 ` |
| [L2_1811_1817_classic_luddism.md:84](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L84) | ` 本轮札记统一记1812-04-11夜；其他口径可能以跨午夜计入次日。 ` | ` Thompson、Thomis采用4月11日夜；Binfield载Grey信作4月12日，上院秘密委员会报告明确记12日凌晨。 ` |

### P0-05 春季巡回审判拼接了两种作者分母

Thomis列 5 位被判流放者，Roberts 正文另述 7 名定罪及流放者，其年龄处另对 5 名定罪者算均值。Thomis的五人算术均龄为 18.4 岁。Roberts两处文段分别在 PDF 第28、36页。见 Thomis `ch07_whereas_part_6.md#L284-L289`、Roberts `ch01_pages_26-50.md#L83-L89` 与 `#L305-L310`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [POL-1812-frame-breaking-act.md:48](../cards/policies/POL-1812-frame-breaking-act.md#L48) | `` 判处 5 名年轻毁机者（16–21 岁，均龄 18 岁）流放 7–14 年（Thomis `p. 180`；Roberts 2017 `[PDF p. 36]`） `` | ` Thomis附录列出5名判流放者，年龄16–21岁，刑期7–14年；Roberts正文章节另述7人定罪并流放，并以5名定罪者计算约18岁的均龄（Roberts PDF pp. 28、36） ` |
| [L2_1811_1817_classic_luddism.md:25](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L25) | ` Roberts札记同时概括7名被告流放和5名定罪者均龄18岁，分母暂不合并。 \| H，附录；R，PDF p. 36及第四节4.1 ` | ` Roberts正文另记7人定罪并流放，又以5名定罪者计算约18岁的均龄，两处统计各自归源。 \| H，附录；R，PDF pp. 28、36 ` |
| [L2_1811_1817_classic_luddism.md:94](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L94) | ` Roberts札记概括7人，又以5名定罪者算均龄。 ` | ` Roberts正文另记7名定罪并流放者（PDF p. 28），另以5名定罪者计算均龄（PDF p. 36）。 ` |

### P0-06 约克郡起绒设备数误作厂数，剪绒就业异文被不对称陈述

Thomis 明记 5 至 72 个是 gig-mills，100 至 1,462 是机械驱动的剪；3,378 人中 1,170 人为 totally employed。Thompson 则记 1,170 人无工可做。可保留两作者异读，但直接用一处给人群贴标签会污染数据。见 Thomis `ch06_whereas_part_5.md#L684-L693`、Thompson `ch20_第十四章_替天行道.md#L479`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [LOC-west-riding.md:24](../cards/locations/LOC-west-riding.md#L24) | ` 1806–1817 年起绒厂由 5 家飙升至 72 家，机械剪由 100 把增至 1,462 把。 ` | ` 据 Thomis 转引，1806–1817 年约克郡起绒机由 5 台增至 72 台，机械驱动的剪由 100 把增至 1,462 把。 ` |
| [LOC-west-riding.md:51](../cards/locations/LOC-west-riding.md#L51) | ``   - 机械替代进程：1806–1817 年约克郡起绒厂从 5 家增至 72 家，机械剪从 100 把增至 1,462 把；1817 年幸存 3,378 名剪绒工中至少 1,170 人失业、1,445 人半就业（Thompson 1963 `ch20#L317-L319, L479`；Thomis 1970 记为 1,170 全职、1,445 兼职，引述时须双核口径）。 `` | `   - 机械替代及就业口径：Thomis记1806–1817年起绒机5至72台、机械驱动的剪100至1,462把。对于1817年存留的3,378名剪绒工，Thompson记1,170人无工作，Thomis记1,170人充分就业，两者均记1,445人部分就业。确切就业分类待核原表。 ` |

### P0-07 诺丁汉乡村统计把毁机次数、辅助抗议与普查样本焊接

151 起是 1811 年 3–4 月及 1811 年 10 月–1812 年 2 月东米德兰报告事件，123 起为郡内单列的毁机事件，16 起在市区。近四分之一是报告事件中辅助抗议的占比。1,160 为 23 处可匹配普查地点的中位人口。22.4% 和 27.7% 的地点集合不同。见 Roberts `ch00_pages_1-25.md#L224-L273`、`#L306-L357`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [LOC-nottinghamshire.md:45](../cards/locations/LOC-nottinghamshire.md#L45) | ` 证明 123 起事件中 87% 在乡村、近四分之一为纵火等乡村恐怖辅助行动 ` | ` 指出郡内 123 起毁机事件仅 16 起发生在诺丁汉市，同时另在报告事件中识别出近四分之一的辅助抗议 ` |
| [CON-task-scape.md:33](../cards/concepts/CON-task-scape.md#L33) | ` 诺丁汉城西北五英里内 4 个核心针织村（Radford, Basford, Arnold, Bulwell）中位人口仅 1,160 ` | ` 可与普查匹配的 23 个涉案地点中位人口为 1,160，四个高频村镇位于诺丁汉城西北邻近地区 ` |
| [CON-task-scape.md:43](../cards/concepts/CON-task-scape.md#L43) | ` 全郡 123 起事件仅 13% 在市区 ` | ` 两轮高峰期郡内 123 起毁机事件中 16 起发生在诺丁汉市 ` |
| [DEB-rural-vs-industrial-luddism.md:39](../historiography/debates/DEB-rural-vs-industrial-luddism.md#L39) | ` 诺丁汉郡 123 起事件仅 13% 在市区 ` | ` 两轮高峰期诺丁汉郡 123 起毁机事件中仅 16 起（约 13%）在市区 ` |
| [DEB-rural-vs-industrial-luddism.md:48](../historiography/debates/DEB-rural-vs-industrial-luddism.md#L48) | ` 诺丁汉郡 123 起事件仅 16 起（13%）在市区，高频中心为中位人口仅 1,160、农业户占 22.4%–27.7% 的 Radford/Basford/Arnold/Bulwell 四村 ` | ` 郡内 123 起毁机事件仅 16 起在诺丁汉市。与普查匹配的 23 处中位人口为 1,160；具职业资料的涉案教区农业户占 22.4%，Arnold、Basford 与 Bulwell 三地合计为 27.7% ` |

### P0-08 晚期单教区济贫值被用来解释早期暴发

£5.53 与 £1.42 是唯一有可比资料的 Hucknall Torkard 每名受济者支出，年份是 1813、1816–17。Roberts 明说现有资料不能判断 1811–12 与十年前孰高，三村另有人均支出统计。见 Roberts `ch01_pages_26-50.md#L377-L407`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-task-scape.md:32](../cards/concepts/CON-task-scape.md#L32) | ` 极度吝啬的教区济贫（Hucknall Torkard 年均每受助人由 £5.53 跌至 £1.42） ` | ` 地方济贫支出偏低（Hucknall Torkard 是唯一可比较人均受济支出的针织村，1813 年为 £5.53，1816–17 年为 £1.42） ` |
| [DEB-rural-vs-industrial-luddism.md:51](../historiography/debates/DEB-rural-vs-industrial-luddism.md#L51) | ` 目前诺丁汉郡（Roberts 2017）已有完整的 1803–1817 人均济贫与圈地面积量化序列 ` | ` Roberts（2017）提供诺丁汉郡若干教区的离散年份济贫数据及阶段性圈地统计 ` |

### P0-09 集装箱化的赔偿案件数被写成工伤发生率

Mueller 引的 92.3% 是 1958–1967 年美国码头雇主报告的工人赔偿案件数量增幅。原句虽用事故率引入，此数字没有暴露工时或人数分母。见 `mueller_2021_breaking_things_at_work/ch09_breaking_things_at_work_the_luddites_are.md#L187-L195`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [DEB-automation-productivity-bandwagon.md:46](../historiography/debates/DEB-automation-productivity-bandwagon.md#L46) | ` 集装箱化工伤暴增 92.3% ` | ` 美国码头集装箱化期间雇主报告的工人赔偿案件数在 1958–1967 年增长 92.3% ` |

### P0-10 全经济工资涨幅区间误归因于 CPI

Acemoglu 与 Johnson 比较了不同名义工资构造和不同平减指数。1770–1833 年，Kelly 等基于农业工资的全经济估计用 Allen 或 Clark 价格序列分别为 +8% 或 +13%，另用 Feinstein 和 Clark 的全经济工资序列得到 +21% 与 +40%。幅度上下界不能当作同一名义序列的 CPI 敏感性。 [Acemoglu 与 Johnson，NBER 工作论文，正文第 13 页、注 38](https://www.nber.org/system/files/working_papers/w32416/w32416.pdf)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [DEB-automation-productivity-bandwagon.md:36](../historiography/debates/DEB-automation-productivity-bandwagon.md#L36) | ` 全经济长周期实际工资涨幅因 CPI 口径悬殊（8%–40%） ` | ` 1770–1833 年全经济实际工资估计对名义工资序列与价格平减方法均敏感 ` |
| [CONCEPT_GENEALOGY_INDEX.md:39](../glossary/CONCEPT_GENEALOGY_INDEX.md#L39) | ` 强调 1770–1833 长周期全社会实际工资存在正增长（+8% 至 +40%） ` | ` 1770–1833 年 Kelly 等以农业工资构造的估计按 Allen 或 Clark 价格平减分别增长 8% 或 13%，Feinstein 与 Clark 的全经济工资序列估计分别增长 21% 与 40% ` |
| [CONCEPT_GENEALOGY_INDEX.md:39](../glossary/CONCEPT_GENEALOGY_INDEX.md#L39) | ` Allen/Feinstein 与 Clark 两种 CPI 平减口径差异 ` | ` 名义工资序列、覆盖人群、价格平减指数与起止年 ` |

### P0-11 把英国逐步扩大选举权写成 19 世纪中期普选

Acemoglu 与 Johnson 讨论议会选举权扩张及工会制度化，没有把 1850 年代记为普选确立。英国 1918 年扩大到几乎所有成年男性及部分女性，1928 年男女取得同等议会选举资格。见本地译本 `ch07_6_李嘉图和汤普森在今天的启示.md#L77-L87`。 [英国议会，选举权沿革](https://www.parliament.uk/about/living-heritage/transformingsociety/electionsvoting/womenvote/overview/thevote/)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [DEB-automation-productivity-bandwagon.md:46](../historiography/debates/DEB-automation-productivity-bandwagon.md#L46) | ` 1850 年代后英国铁路/重工业创造新任务叠加普选权与工会合法化 ` | ` 19 世纪中叶起铁路与重工业创造新任务，以及其后多阶段的选举权扩大与工会制度化 ` |

### P0-12 Glendinning 姓名承袭 Jones 的拼误

宣言作者署名 Chellis Glendinning。Jones 本地文本将姓氏写成 Glendenning，作为文献作者引用时应按本人署名。 [Glendinning，1990 年宣言](https://theanarchistlibrary.org/library/chellis-glendinning-notes-toward-a-neo-luddite-manifesto)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-neo-luddism.md:31](../cards/concepts/CON-neo-luddism.md#L31) | ` Chellis Glendenning ` | ` Chellis Glendinning ` |
| [CON-neo-luddism.md:52](../cards/concepts/CON-neo-luddism.md#L52) | ` Chellis Glendenning ` | ` Chellis Glendinning ` |
| [DEB-luddism-to-neo-luddism-continuity.md:37](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L37) | ` Chellis Glendenning ` | ` Chellis Glendinning ` |
| [DEB-luddism-to-neo-luddism-continuity.md:42](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L42) | ` Glendenning 宣言 ` | ` Glendinning 宣言 ` |
| [DEB-luddism-to-neo-luddism-continuity.md:46](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L46) | ` Chellis Glendenning ` | ` Chellis Glendinning ` |

### P0-13 将 1815 年手工织工估值与 1813 年动力织机当作同年对照

Acemoglu 与 Johnson 将 2,400 台动力织机系于 1813 年，把约 200,000 名手工织工估值系于 1815 年。见 `ch05_4_早期工业革命中的劳动需求与工资.md#L47-L56`、`#L123-L138`。 [正式论文](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-091823-025129)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [L2_1811_1817_classic_luddism.md:77](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L77) | ` 1813年全英动力织机约2400台，而手织工约20万人、后续仍增长 ` | ` 1813年英国动力织机约2400台；Acemoglu与Johnson另估1815年约20万名手工织工，至1820年增为约24万 ` |

### P0-14 Jones 两处直引的路径和范围漏记

首段实到 ch07 第 627 行，跨 PDF pp. 188–189，尾段在 ch08，原书 p. 209。引文内的省略省去了距离感一句，没有改变作者讨论技术如何被理解的论旨。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md:8](../historiography/claims/CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md#L8) | ` local_source_path: sources/monographs/jones_2006_against_technology/ch07_pages_176-200.md#L614-L708 ` | ` local_source_path: sources/monographs/jones_2006_against_technology/ch07_pages_176-200.md#L614-L627 `<br>` # 第二处直引：sources/monographs/jones_2006_against_technology/ch08_pages_201-225.md#L923-L927 ` |
| [CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md:29](../historiography/claims/CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md#L29) | ` ch07_pages_176-200.md#L614-L622 ` | ` ch07_pages_176-200.md#L614-L627 ` |

### P0-15 Navickas 两处原文直引落在声明区间外

两引都在同一文件，但首引实际位于第 588–591 行（PDF p. 22），次引第 601–608 行（PDF p. 23）。第一处是 Navickas 支持下引 Reay，第二处明确用 Poole 限定纵火动机。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-navickas-2011-incendiarism-ancillary-continuum.md:8](../historiography/claims/CLM-navickas-2011-incendiarism-ancillary-continuum.md#L8) | ` #L331-L444 ` | ` #L331-L608 ` |
| [CLM-navickas-2011-incendiarism-ancillary-continuum.md:35](../historiography/claims/CLM-navickas-2011-incendiarism-ancillary-continuum.md#L35) | `` `[PDF p. 22]` `` | `` `[PDF p. 22, ch00_pages_1-25.md#L588-L591]` `` |
| [CLM-navickas-2011-incendiarism-ancillary-continuum.md:37](../historiography/claims/CLM-navickas-2011-incendiarism-ancillary-continuum.md#L37) | `` `[PDF p. 23]` `` | `` `[PDF p. 23, ch00_pages_1-25.md#L601-L608]` `` |

### P0-16 Navickas 论断卡存在悬空学者外键

当前 `historiography/scholars/` 和别名表均无 `SCH-hobsbawm-eric`。可在同一张卡的原文上下文以作者姓名保留学术关系，再移除悬空机器外键。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-navickas-2011-incendiarism-ancillary-continuum.md:19](../historiography/claims/CLM-navickas-2011-incendiarism-ancillary-continuum.md#L19) | ` qualifies: ` | ` qualifies: [] ` |
| [CLM-navickas-2011-incendiarism-ancillary-continuum.md:20](../historiography/claims/CLM-navickas-2011-incendiarism-ancillary-continuum.md#L20) | ` - SCH-hobsbawm-eric ` | ` （删除该列表行） ` |

### P0-17 Binfield 转喻直引漏出范围，且两段分析被拼作连续直引

第一引起于第 663 行，在第 676 行结束首段，其后一整段被显式省略再接 693–694 行。第二引实际在 893–896 行。PDF 页码分别为 72–73、78。该卡引的是 Binfield 导论，不是对行动者来信的直接抄录。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-binfield-2004-northwest-metonym-oblique-threats.md:8](../historiography/claims/CLM-binfield-2004-northwest-metonym-oblique-threats.md#L8) | ` #L442-L694 ` | ` #L442-L896 ` |
| [CLM-binfield-2004-northwest-metonym-oblique-threats.md:31](../historiography/claims/CLM-binfield-2004-northwest-metonym-oblique-threats.md#L31) | ` prevailed... McConnel ` | ` prevailed. […] McConnel ` |
| [CLM-binfield-2004-northwest-metonym-oblique-threats.md:31](../historiography/claims/CLM-binfield-2004-northwest-metonym-oblique-threats.md#L31) | `` `[pp. 41–42 / PDF pp. 72–73]` `` | `` `[pp. 41–42 / PDF pp. 72–73, ch07_introduction_part_2.md#L663-L676, L693-L694]` `` |
| [CLM-binfield-2004-northwest-metonym-oblique-threats.md:33](../historiography/claims/CLM-binfield-2004-northwest-metonym-oblique-threats.md#L33) | `` `[p. 47 / PDF p. 78]` `` | `` `[p. 47 / PDF p. 78, ch07_introduction_part_2.md#L893-L896]` `` |

### P0-18 Randall 比较案例的就业置换口径被改写

原文将毛纺预备与整理的一组具体机器合并估算，将 14/15 限于冬季脱粒作业人员，自动走锭机的 1842 比率以八年前实际用工为比较基准。这些是不同来源的估计，不能当作全体农工或毛纺某道工序的普遍比例。见 Randall `ch00_pages_1-24.md#L314-L334`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-randall-1995-work-structure-and-community-tradition.md:27](../historiography/claims/CLM-randall-1995-work-structure-and-community-tradition.md#L27) | ` 毛纺预备与整理机械合计置换约 3/4 劳动力，自动走锭机 1834 年置换 2/3、1842 年 1 人顶 4 人，脱粒机冬季置换 14/15 农工 ` | ` Randall合并多种毛纺技术估计置换此前相关用工的约四分之三。1834 年的资料称自动走锭机置换三分之二纺纱工，1842 年改良后据称一人可完成八年前四人的工作。脱粒机估计涉及冬季脱粒作业，最高可置换其中十五分之十四的用工 ` |
| [DEB-automation-productivity-bandwagon.md:39](../historiography/debates/DEB-automation-productivity-bandwagon.md#L39) | ` 毛纺预备整理置换 3/4、自动走锭机置换 2/3 ` | ` Randall汇列不同历史估计：多种毛纺技术合计置换约四分之三相关用工；1834年资料称自动走锭机置换约三分之二纺纱工 ` |

### P0-19 把特定誓约的主持刑罚推广到所有秘密宣誓

1812 年 7 月 9 日法第 I 条分别规定主持或协助主持特定誓约可判死刑，非被迫的宣誓者可判流放。特定誓约指向叛国、谋杀或其他可判死的重罪。 [52 Geo. III c. 104 原件](https://www.legislation.gov.uk/ukpga/Geo3/52/104/pdfs/ukpga_18120104_en.pdf)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [POL-1812-frame-breaking-act.md:49](../cards/policies/POL-1812-frame-breaking-act.md#L49) | `` `1812-07`：议会进一步立法将非法秘密宣誓定为死罪 `` | `` `1812-07-09`：52 Geo. III c. 104 第 I 条规定，主持或协助主持旨在使宣誓人实施叛国、谋杀或其他应处死刑重罪的誓约者可判死刑，非被迫宣誓者可判流放 `` |

### P0-20 以编辑导论充作一手证据等级

本卡两条原文直引的说话者都是 Binfield，出处是 2004 年编辑导论，论证依据中才有 N4/N5 等 1812 年文告。按项目分级，导论中的作者分析属 A；如单独引用历史文书，可另标一手来源。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-binfield-2004-northwest-metonym-oblique-threats.md:7](../historiography/claims/CLM-binfield-2004-northwest-metonym-oblique-threats.md#L7) | ` source_tier: S ` | ` source_tier: A ` |

## P1

### P1-01 重刑的因果解释写成了普遍观测结果

Thomis讨论重刑妨碍作证的可能性。Roberts另记对报复的恐惧和奖励效果有限。法案辩论与请愿相近，Thomis附录把亨森运动起点记在 2 月 11 日，早于 14 日提案。Y5 也写于 3 月 20 日御准前。见 Thomis `ch05_whereas_part_4.md#L891-L1000`、`ch07_whereas_part_6.md#L274-L289` 与 Roberts `ch01_pages_26-50.md#L95-L100`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [POL-1812-frame-breaking-act.md:26](../cards/policies/POL-1812-frame-breaking-act.md#L26) | ` - **震慑失效与“线人枯竭”悖论**：法案虽然刺激诺丁汉针织工于 1812 年 2 月暂歇毁机并紧急组建亨森主导的跨郡请愿委员会，但其严酷量刑随即产生显著反效果——一方面，普通民众、邻居乃至同情工人的自由派人士因不愿把贫困乡邻送上绞刑架而彻底拒绝作证告密，加剧了当局的情报孤立；另一方面，1812 年春约克郡与兰开夏的卢德行动正是在死罪威胁下爆发，反而强化了当地的保密纪律与秘密宣誓（如致史密斯先生信 Y5 直接要求废除“绞死毁机者的法案”）。 ` | ` - **威慑与取证**：Thomis认为死刑威胁可能降低邻里作证意愿。Roberts还记录证人害怕报复。亨森于2月11日启动行业规范运动，毁机法案于2月14日提出。春季北方抗争持续，各地秘密宣誓的形成还须结合原有组织和取证材料。 ` |
| [POL-1812-frame-breaking-act.md:31](../cards/policies/POL-1812-frame-breaking-act.md#L31) | ` 1812-02 起 \| 针对诺丁汉郡约千台织袜机被毁而紧急立法，却在当地反致社区与目击者因忌惮死刑而噤声 ` | ` 1812-03-20 至 1813-12-20 \| 诺丁汉郡毁机促成立法；Thomis认为死刑威胁可能妨碍取证 ` |
| [POL-1812-frame-breaking-act.md:32](../cards/policies/POL-1812-frame-breaking-act.md#L32) | `` `triggered-petition` \| 1812-02 至 1812-07 \| 死刑法案极大震动诺丁汉针织工，促使亨森迅速组建半合法委员会跨郡动员并向议会请愿 `` | `` `parallel-legislative-response` \| 1812-02 至 1812-07 \| 亨森的行业规范运动与死刑法案的议会进程并行 `` |
| [POL-1812-frame-breaking-act.md:33](../cards/policies/POL-1812-frame-breaking-act.md#L33) | ` 标志国家全面转向死刑威慑，但在约克郡与兰开夏未能阻止攻厂爆发反而强化地下宣誓保密 ` | ` 扩大特定毁坏行为的死刑适用范围；春季北方骚乱持续，秘密宣誓的成因仍有争议 ` |
| [POL-1812-frame-breaking-act.md:41](../cards/policies/POL-1812-frame-breaking-act.md#L41) | ` 死刑法在实证上产生了严重的“反威慑/情报枯竭”效应——公众因不忍致贫民于死地而断绝告密，诺丁汉春季巡回法庭法官贝利（Judge Bailey）仍多判流放而非死刑 ` | ` Thomis认为死刑威胁可能削弱告密意愿；3月17日巡回法庭仍按当时适用的法律判流放 ` |

### P1-02 将劳作景观解释升为一组事件的共同动机

Navickas 把 1811 年霍伯里拆墙、1812 年荒原活动和不同纵火案放在共同的地方背景中比较，强调纵火多因。Roberts 的燃料费是一年月薪等值的示意，圈地面积为全郡统计，不能直接当作个体反事实损失。见 Navickas `ch00_pages_1-25.md#L499-L542`、`#L597-L623`，Roberts `ch01_pages_26-50.md#L426-L451`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-task-scape.md:26](../cards/concepts/CON-task-scape.md#L26) | ` 在圈地与济贫收缩挤压下爆发复合暴力与空间重夺 ` | ` 用于比较圈地、地方济贫与乡村生计条件如何影响抗争 ` |
| [CON-task-scape.md:31](../cards/concepts/CON-task-scape.md#L31) | ` 均是对土地使用价值与公地空间的实体与象征重夺 ` | ` 是 Navickas 用来考察习惯利用与地方抗争关系的案例，各案的身份和动机须依档案分别判断 ` |
| [CON-task-scape.md:32](../cards/concepts/CON-task-scape.md#L32) | ` 失去拾柴权相当于损失 1 个月工资 ` | ` Roberts 以全年自购燃料约当一个月工资说明拾柴权的价值 ` |
| [CON-task-scape.md:39](../cards/concepts/CON-task-scape.md#L39) | ` 直接引爆空间重夺与生计危机 ` | ` 被用以解释通行权冲突和生计选择收缩，具体案件仍需分别取证 ` |
| [DEB-rural-vs-industrial-luddism.md:47](../historiography/debates/DEB-rural-vs-industrial-luddism.md#L47) | ` 均属保卫土地使用价值的同一底层抗争 ` | ` 可在习惯利用和地方地形的框架下比较，各案参与者及动机须分别检验 ` |
| [LOC-nottinghamshire.md:25](../cards/locations/LOC-nottinghamshire.md#L25) | ` 迫使年轻已婚针织工陷入工资与生存退路双重锁死 ` | ` 据 Roberts 的解释，这些条件可能使处于家庭负担高峰的针织工更难维持生计 ` |

### P1-03 将 Y5 的句法校勘提升为整个区域的议会路线决裂

Binfield 确认补字加强议会行动与放下武器的条件连结，但明言作者是否仍期待暴力促成议会行动、战斗是地方还是全国均未判定。该信体现单个行动者的修辞。见 `ch08_introduction_part_3.md#L279-L309`、`#L327-L346`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [DEB-luddite-ideology-and-rhetoric.md:50](../historiography/debates/DEB-luddite-ideology-and-rhetoric.md#L50) | ` 暴露出约克郡对议会请愿路线的决裂 ` | ` 显示信中作者拒绝继续请愿；作者是否仍期待议会介入及其所谓斗争的地域范围，Binfield保留异解 ` |
| [DEB-luddite-ideology-and-rhetoric.md:39](../historiography/debates/DEB-luddite-ideology-and-rhetoric.md#L39) | ` 人为制造了与议会立法的连续性假象 ` | ` 强化了以议会立法为条件的读法，而原稿保留多种解释 ` |
| [LOC-west-riding.md:46](../cards/locations/LOC-west-riding.md#L46) | ` 揭示剪绒工在“诺丁汉修辞”下已出现议会路线与武装斗争的断裂 ` | ` 指出原稿拉开了信中行动者与下院行动的距离，作者是否仍期待议会介入尚未判定 ` |
| [DEB-luddism-economic-vs-political.md:45](../historiography/debates/DEB-luddism-economic-vs-political.md#L45) | ` 约克郡在 1809 废法后决裂议会请愿 ` | ` 约克郡部分文告借诺丁汉法权，Y5作者宣告停止请愿，但仍提及下院立法 ` |
| [POL-1812-frame-breaking-act.md:43](../cards/policies/POL-1812-frame-breaking-act.md#L43) | ` 显现该法案已令约克郡卢德文本对议会途径彻底绝望 ` | ` Binfield认为补字强化了立法的条件性。Y5写于御准前，信中拒绝继续请愿，但作者是否仍期待下院介入尚不明确 ` |

### P1-04 生产率争鸣将因果推测和论战靶子写成定论

论文将纺织就业与收入的变化视为李嘉图转向的可能背景，并指出扩大新任务和互补行业招聘是可并行或替代的需求机制。Kelly、Clark 等工资序列不能替多位经济史作者证明普遍的必然论。 [期刊正式摘要](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-091823-025129) [NBER 工作论文正文](https://www.nber.org/system/files/working_papers/w32416/w32416.pdf)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [DEB-automation-productivity-bandwagon.md:36](../historiography/debates/DEB-automation-productivity-bandwagon.md#L36) | ` 1806–1820 棉纺业高生产率与加权实际工资腰斩并存促成李嘉图 1821 转向；共享繁荣须“新任务创造 + 集体谈判/选举权”双支柱 ` | ` 1806–1820 年棉纺织业生产率提升与加权实际周薪约减半并存，作者认为这类变化可能影响李嘉图 1821 年的转向；新任务与互补行业就业可能提高劳动需求，制度力量影响增益分配 ` |
| [DEB-automation-productivity-bandwagon.md:40](../historiography/debates/DEB-automation-productivity-bandwagon.md#L40) | ` 主张工业革命早期技术进步较渐进、长期必然通过价格下降与资本积累提高生活水平 ` | ` 相关经济史研究对工业化初期的总量增速和长期实际工资序列给出不同估计，需分别归属 ` |
| [CONCEPT_GENEALOGY_INDEX.md:39](../glossary/CONCEPT_GENEALOGY_INDEX.md#L39) | ` 主流传统经济学共识：总生产率/平均生产率提升必然自动转化为更高工资与共享繁荣 ` | ` Acemoglu 与 Johnson 批评的命题：平均生产率提高会自行推升工资并带来共享繁荣 ` |

### P1-05 把生态新卢德宣言缩成个人消费退出

Glendinning 的宣言以共同体、生态及集体行动为对象，明确肯定参与技术使用的人创造适合的新技术。Jones 对部分 1990 年代新卢德的消费文化批判属于接受史解释，不能充当宣言自述；Mueller 对政治减速的主张也无法证明各学派或整个时期都发生一轮转向。 [Glendinning 宣言，Principles 与 Technology by and for the People](https://theanarchistlibrary.org/library/chellis-glendinning-notes-toward-a-neo-luddite-manifesto)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-neo-luddism.md:25](../cards/concepts/CON-neo-luddism.md#L25) | ` 1990 年代生态/反消费主义个人哲学 ` | ` 1990 年代生态批判与共同体倡议 ` |
| [CON-neo-luddism.md:52](../cards/concepts/CON-neo-luddism.md#L52) | ` 强调道德退出、反工业文明与批判抽象“Technology” ` | ` 批评工业技术的社会生态后果。Glendinning 主张共同体参与设计与使用适合自身的新技术 ` |
| [DEB-luddism-to-neo-luddism-continuity.md:37](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L37) | ` 视 1811 年卢德为对抗工业文明与计算机时代“第二次工业革命”的先知，主张道德拒绝与生态退出，将当代人定位为直承历史卢德的“我们也是（we too）” ` | ` Sale借历史卢德批判当代工业化；Glendinning借历史类比倡议集体抵抗特定工业技术，并主张使用者参与创造新技术。其延续性主张属于行动者自我定位 ` |
| [DEB-luddism-to-neo-luddism-continuity.md:43](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L43) | ` 随着平台算法管理与 AI 替代引发新焦虑，学者纷纷跳出 1990 年代“消费者戒断屏幕”式的生态新卢德，转向职场权力关系 ` | ` 2020 年代部分作者聚焦职场权力关系，并以不同理论连接历史卢德与平台算法及 AI ` |
| [CONCEPT_GENEALOGY_INDEX.md:36](../glossary/CONCEPT_GENEALOGY_INDEX.md#L36) | ` 反工业文明、反消费主义与生态退出的个人哲学（Jones 界定为“逆向构词”） ` | ` 对工业技术社会生态后果的批判。Glendinning倡议集体行动及由使用者参与形成新技术。Jones从接受史上以“逆向构词”解释部分新卢德话语 ` |

### P1-06 算法管理的别名消除了不同概念的边界

Zuboff 的 informating 指数字系统在执行任务时生成可分析的过程信息，监控是其可能用途。Mueller 讨论的假自动化、幽灵劳工、影子工作分别涉及产品表述、劳动者分类和任务转移。互为关联词不意味着可用于替换同一对象。见 Mueller `ch10_breaking_things_at_work_the_luddites_are.md#L220-L246`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-algorithmic-management.md:7](../cards/concepts/CON-algorithmic-management.md#L7) | `   aliases: ["算法监控", "数字全景敞视", "Informating", "信息化", "波将金 AI", "Potemkin AI", "幽灵劳工", "Ghost Work", "影子工作"] ` | `   aliases: ["算法化管理"] ` |
| [CON-algorithmic-management.md:25](../cards/concepts/CON-algorithmic-management.md#L25) | ` 当代平台经济、数字职场与 AI 系统中，依托数据采集、实时追踪与自动派单/评估算法行使任务分配、绩效奖惩与分秒级劳动监控的管理体制；既延续早期工厂纪律与泰勒制去权逻辑，又催生波将金 AI、幽灵劳工与当代数字卢德抵抗。 ` | ` 平台和数字职场中，以数据和算法辅助或执行派单、排班、绩效评估及奖惩的管理方式。它可以增强雇主监控，也可与工人协商和任务辅助并存，其后果取决于具体设计和制度。 ` |
| [CON-algorithmic-management.md:51](../cards/concepts/CON-algorithmic-management.md#L51) | ` 将管理权力伪装为客观中立的数据指标 ` | ` 数字系统执行操作时同时生成有关过程的信息，管理监控是可能的用途之一 ` |
| [CONCEPT_GENEALOGY_INDEX.md:20](../glossary/CONCEPT_GENEALOGY_INDEX.md#L20) | ` Algorithmic Management / Informating / Potemkin AI / Ghost Work ` | ` Algorithmic Management；关联术语 Informating、Potemkin AI、Ghost Work ` |

### P1-07 把行业案例和条件推演列为算法应用总体的经验共识

Acemoglu 与 Johnson 对监控、替代和准租金的影响设定了条件。Pew 2018 询问的是四个具体情境下可接受性，假释为将评分用于辅助决策，并非全自动裁决。该调查也不估计职场工具的部署率。 [Acemoglu 与 Johnson 正式摘要](https://www.annualreviews.org/content/journals/10.1146/annurev-economics-091823-025129) [Pew 2018 原始报告](https://www.pewresearch.org/internet/2018/11/16/attitudes-toward-algorithmic-decision-making/)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-algorithmic-management.md:32](../cards/concepts/CON-algorithmic-management.md#L32) | ` 监控技术令雇主将博弈力量与准租金（quasi-rents）彻底收归己有，导致生产率上升与低学历群体实际工资贬值并存 ` | ` Acemoglu 与 Johnson 认为，若监控广泛用于约束劳动且工人缺少协商渠道，谈判优势及更多准租金可能流向雇主 ` |
| [CON-algorithmic-management.md:44](../cards/concepts/CON-algorithmic-management.md#L44) | ` - **经验共识**：当代算法与 AI 部署高度倾斜于替代人类任务与强化分秒级劳动监控，并未兑现“全自动化带来普遍闲暇”的承诺，反而在缺乏抗衡制度时加剧工资极化、工伤倦怠与隐私侵蚀；Pew 民调显示多数美国公众反对在假释、求职与金融评估中使用算法自动裁决。 ` | ` - **经验共识与观察范围**：已有案例记录算法辅助派单、绩效评估和劳动监控。部署范围与工资、健康后果须按行业及制度检验。Pew 2018 年调查显示，美国多数受访者认为四个指定情境中的用法不可接受，其中包括用风险评分辅助假释决策。 ` |

### P1-08 狭义运动的行动期、司法期与解释范围混用

Thomis 的操作化为 1811–1816 年有意识的毁机。编年卷记录 1817 年司法后续，Pentrich 另论。以同一时间称呼工匠行动会使两个口径共用一个概念。见 Thomis 原书 pp. 27–28 及 `EVT-1811-1816-luddite-risings.md`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-luddism.md:28](../cards/concepts/CON-luddism.md#L28) | ` 狭义指 1811–1817 年英格兰东米德兰、约克郡西区与兰开夏纺织工匠以虚构领袖“内德·卢德”名义发起的有组织毁机与劳资抗争 ` | ` 狭义指 1811–1816 年英格兰东米德兰、约克郡西区与兰开夏对特定机器的有组织破坏，相关司法追诉延至 1817 年；“内德·卢德”见于各地文告 ` |
| [CON-luddism.md:60](../cards/concepts/CON-luddism.md#L60) | ` 为现存最早署名“Ned Lud”的原件 ` | ` 是 Binfield 所编诺丁汉一带最早的一批卢德文献之一 ` |
| [CONCEPT_GENEALOGY_INDEX.md:33](../glossary/CONCEPT_GENEALOGY_INDEX.md#L33) | ` 1811–1817 英国熟练纺织工匠 ` | ` 1811–1816 年英格兰造袜、毛呢整理与棉织等行业工人 ` |

### P1-09 以一个战区独占技术替代，及以局部克制代表普遍毁机

西莱丁针对毛呢整理设备的冲突突出；兰开夏棉织区针对动力织机的行动有技术替代维度，也有粮价和政治要求。Randall 的选择性和分级行动适于其比较案例；Roberts 记录多起针对人的暴力。见 `L2_1811_1817_classic_luddism.md#L59-L77`、Roberts `ch01_pages_26-50.md#L75-L89`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [LOC-west-riding.md:19](../cards/locations/LOC-west-riding.md#L19) | ` 三大战区中唯一典型的高技能工匠（剪绒工）对抗起毛机与剪切机的技术替代战场 ` | ` 剪绒工集中反对起毛机、剪切机等毛呢整理设备的战区 ` |
| [LOC-west-riding.md:24](../cards/locations/LOC-west-riding.md#L24) | ` 结构分化与唯一经典技术替代战区 ` | ` 毛呢业工序结构与机械替代 ` |
| [LOC-west-riding.md:42](../cards/locations/LOC-west-riding.md#L42) | ` 约克郡西区是 1811–1816 年卢德运动中唯一以熟练工匠直接对抗省力新机械（起毛机、剪切机）为主轴的战区 ` | ` 约克郡西区的许多毁机行动集中于剪绒工反对特定毛呢整理机械；西北棉织区也发生针对动力织机的行动 ` |
| [CON-moral-economy.md:40](../cards/concepts/CON-moral-economy.md#L40) | ` 在工业道德经济框架内，毁机具高度选择性、分级升级且极少伤人，并获社区跨阶层与部分治安官同情 ` | ` Randall的若干行业案例显示有选择、分阶段的毁机和地方同情；Roberts同时记录东米德兰乡村纵火及针对个人的暴力 ` |

### P1-10 霍伯里袭厂的破坏范围超过对勘所能确认的结果

Navickas 写到起火，Thomis 具体记录器械、布匹和窗户受损。上院委员会也记载机器和大量财产被毁。可注明起火来源，不把记述提升为整厂确实焚毁。见 Navickas `ch00_pages_1-25.md#L229-L241`、Thomis `ch07_whereas_part_6.md#L428-L435`。 [1812 年上院报告](https://hansard.parliament.uk/Lords/1812-07-14/debates/9efd4d14-6d0c-472b-9816-9e05612b2743/ReportFromTheSecretCommitteeAppointedToEnquireIntoTheLateDisturbances)

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [L2_1811_1817_classic_luddism.md:46](../timeline/L2_chronicles/L2_1811_1817_classic_luddism.md#L46) | ` 约300人袭击并焚毁Horbury的Foster厂；厂主估600。 ` | ` 约300人袭击Horbury的Foster厂，厂主估600。Thomis记设备与布匹被毁，Navickas记厂房起火。 ` |
| [CON-task-scape.md:55](../cards/concepts/CON-task-scape.md#L55) | ` 约 300 人焚毁 Foster 毛呢厂 ` | ` 约 300 人袭击 Foster 毛呢厂；Navickas 记厂房起火 ` |
| [LOC-west-riding.md:25](../cards/locations/LOC-west-riding.md#L25) | ` 约 300 人攻焚霍伯里 Foster 厂 ` | ` 约 300 人袭击霍伯里 Foster 厂，毁坏部分生产设备和布匹 ` |

### P1-11 将 countercomputer 读成拒绝计算机，并将后来案例压回 1960 年代

Jones 用这一称呼追踪草根计算的反文化传统。Brand、Nelson 与社区计算案例体现争取设备接入和使用控制的另类计算实践。作者将两股传统称为某种程度上的镜像，同时指出它们的交叠。见 Jones `ch07_pages_176-200.md#L611-L637`、`ch08_pages_201-225.md#L910-L932`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CON-neo-luddism.md:30](../cards/concepts/CON-neo-luddism.md#L30) | ` 1960 年代反文化分化出偏执型生态反技术（Mario Savio, Edward Abbey, Thomas Pynchon）与反计算机黑客技术乌托邦（Stewart Brand, Ted Nelson）的镜像两面 ` | ` Jones比较1960年代以来反文化中对技术权力的批判与草根替代性计算实践，考察两者的共同想象及其交叠 ` |
| [DEB-luddism-to-neo-luddism-continuity.md:42](../historiography/debates/DEB-luddism-to-neo-luddism-continuity.md#L42) | ` 1960 年代反文化裂变为偏执型生态反技术（Savio, Abbey, Pynchon）与反计算机黑客乌托邦（Brand, Nelson）的镜像两面 ` | ` Jones追踪1960年代以来的反文化，比较对技术权力的疑虑与 Brand、Nelson 等人的草根计算构想，并考察两者的交叠 ` |
| [CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md:21](../historiography/claims/CLM-jones-2006-sixties-two-countercultures-and-liquid-technology.md#L21) | ` 二战后至 1960 年代发生了当代反技术观念的决定性语义跃迁：19 世纪具象的工业“机器（machinery）”被广岛核爆、军工复合体与大型计算机重塑为无形、无所不在、令人敬畏又偏执恐惧的“液态技术（liquid technology）”与“信息网络崇高（information-network sublime）”；正是在此背景下，1960 年代反文化分化出互为正负镜像的“两种反文化”——偏执型生态/新卢德主义与“适宜技术/反计算机（countercomputer）”黑客技术乌托邦。 ` | ` Jones考察战后语境中，工业时代的具体机器怎样逐步让位于对普遍、非物质化的技术系统的想象。他比较自1960年代发展出的两股反文化传统：对技术权力的批判与以个人和社群接入为取向的替代性计算，并指出其交叠。 ` |

## P2

### P2-01 Thompson 引文内层引号与本地中译不一致

三段文字均落实到所引行。第 28、32 行的内层引号从本地双引号改为单引号，约定严格逐字时可用 Markdown 引用块保留原标点。见 `ch03_前言.md#L9-L10`、`#L22`。

| 位置 | Target | Replacement |
| :--- | :--- | :--- |
| [CLM-thompson-1963-class-as-historical-relationship.md:28](../historiography/claims/CLM-thompson-1963-class-as-historical-relationship.md#L28) | ` ‘结构’ ` | ` “结构” ` |
| [CLM-thompson-1963-class-as-historical-relationship.md:28](../historiography/claims/CLM-thompson-1963-class-as-historical-relationship.md#L28) | ` ‘范畴’ ` | ` “范畴” ` |
| [CLM-thompson-1963-class-as-historical-relationship.md:32](../historiography/claims/CLM-thompson-1963-class-as-historical-relationship.md#L32) | ` ‘落伍的’ ` | ` “落伍的” ` |
| [CLM-thompson-1963-class-as-historical-relationship.md:32](../historiography/claims/CLM-thompson-1963-class-as-historical-relationship.md#L32) | ` ‘乌托邦式’ ` | ` “乌托邦式” ` |

## 无 P0/P1 缺陷的文件

- [EVT-1811-1816-luddite-risings.md](../cards/events/EVT-1811-1816-luddite-risings.md)　无 P0/P1 缺陷
- [EVT-1813-york-trials.md](../cards/events/EVT-1813-york-trials.md)　无 P0/P1 缺陷
- [CLM-randall-1995-state-shift-1809-defeat.md](../historiography/claims/CLM-randall-1995-state-shift-1809-defeat.md)　无 P0/P1 缺陷
