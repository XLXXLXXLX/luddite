# AUD-011 · Wave 20 霍布斯鲍姆全集补齐、斯温郡级全表与生活水平大辩论对勘审计

> 审计说明：本报告整合异源模型 `Claude Sonnet 5.5`（会话 `d5ec69d1`）原典抽检发现与全量源文本逐行复核结果，严格遵循 Defect-Only 规范。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 5 | 4 | 5 |
| P1 | 2 | 2 | 2 |

## P0

### 1. 《斯温船长》附录一列数（17 类误作 14 类）、暴动/袭击合计（100 误作 103）与郡级骚乱数错位

`sources/monographs/hobsbawm_rude_1969_captain_swing/ch22_appendix_i_distribution_of_disturbances.md` 第 7、10、21、25、31、41–42、44、47 行：附录一实列 17 类骚乱指标（不含郡名与行总计），其中 `"Riots", Assaults` 列总计为 **100**（非 103），其余 8 小类（政治性 23、习艺所 13、罢工 11、入室盗窃 10、粮食骚乱 7、圈地 3、抗租 3、煽动 3）合计为 **73**（非 70）；郡级总量前六依次为汉普 208、威尔特 208、**伯克 165**、肯特 154、**苏塞克斯东西合计 145（东 81 + 西 64）**、**诺福克 88**（非“伯克 138、诺福克 138、苏塞克斯 113”）。

**data/DATA-01-luddism-wages-and-automation-series.md，第 387 行**

Target

~~~~text
**附录一全表总计（36 郡行 × 14 类事件）**：**`1,475` 起骚乱**——机器捣毁小计 **`443` 起**（脱粒机 **`390`**、其他农机 **`26`**、工业机器 **`27`**）；纵火 **`316` 起**；“抢劫/强索钱粮”（`robbery`）**`219` 起**；工资集会/罢工 **`162` 起**；斯温恐吓信 **`99` 封**；反什一税 **`63` 起**；暴动/袭击 **`103` 起**；济贫官冲突/救济院等 **`70` 起**。郡级并列榜首：**汉普郡 `208` 起**、**威尔特郡 `208` 起**（肯特 `154`、伯克 `138`、诺福克 `138`、苏塞克斯 `113`）。
~~~~

Replacement

~~~~text
**附录一全表总计（36 郡行 × 17 类事件）**：**`1,475` 起骚乱**——机器捣毁小计 **`443` 起**（脱粒机 **`390`**、其他农机 **`26`**、工业机器 **`27`**）；纵火 **`316` 起**；“抢劫/强索钱粮”（`robbery`）**`219` 起**；工资暴动 **`162` 起**；“暴动”与袭击（`"Riots", Assaults`）**`100` 起**；斯温恐吓信 **`99` 封**；什一税暴动 **`63` 起**；其余 8 类合计 **`73` 起**（政治性 `23`、习艺所 `13`、罢工 `11`、入室盗窃 `10`、粮荒 `7`、圈地 `3`、抗租 `3`、煽动 `3`）。郡级并列榜首：**汉普郡 `208` 起**、**威尔特郡 `208` 起**（其后伯克 **`165`**、肯特 **`154`**、苏塞克斯东西合计 **`145` [`81+64`]**、诺福克 **`88`**）。
~~~~

### 2. 《劳工们》铸铁工行脚费年份（1840 误作 1879）、1906 工资普查各业占比与伦敦煤气扩建资本开支口径错配

`sources/monographs/hobsbawm_1964_labouring_men/ch06_4_the_tramping_artisan.md` 第 412–415 行记载铸铁工在 **1840 年**（不足 3,500 会员）支出了近 `£11,500` 行脚费（7 年前即 1833 年仅 `£800`）；`ch17_15_the_labour_aristocracy_in_nineteenth-.md` 第 780–805 行记载 1906 年工资普查成年男工周薪 `≥40s.` 比例为印刷 `31.6%`、钢铁 `26.8%`、造船 `22.0%`、工程与锅炉 `21.2%`、棉纺 `18.6%`、黄麻 `2.2%`；`ch11_9_british_gas-workers_1873-19141.md` 第 485–492 行记载 `£127,000`（1880–84 年均）升至 `£320,000`（1890–92 年均）系**伦敦各煤气公司厂房与机器扩建年均资本开支（不含购地）**，而非单一公司人工费与设备费对比。

**data/DATA-01-luddism-wages-and-automation-series.md，第 390 行**

Target

~~~~text
**巡回工匠（Tramping）向失业津贴转型（铁模铸造工工会）**：巡回津贴 `1839–43` 占周期开支 **`~60%`** → `1879` 危机仅付巡回费 **`£11,500`** 而定居失业津贴（static donation）达 **`£57,500`**。**1906 年英国工资普查（成年男工前 `15%` 工人贵族门槛 `≥40s./周`）**：钢铁业 **`27%`**、工程机械与造船 **`21%`**、印刷 **`20%`**，而棉纺织成年男工 **`13.9%`**、制靴鞋仅 **`5%`**。**1889 燃气工新工联与资方反扑（南都会煤气公司）**：八小时三班制使冬季高峰人工费从 `£127,000` 升至 `£184,000`，资方随即投入 **`£320,000`** 铺设装卸焦机械以夺回车间控制
~~~~

Replacement

~~~~text
**巡回工匠（Tramping）危机与转型（铸铁工与蒸汽机工工会）**：铸铁工（不足 `3,500` 会员）行脚救济费由 `1833` 年 **`£800`** 飙至 **`1840` 年近 `£11,500`**（蒸汽机工救济人次由 `44` 飙至 `1841–42` 年 **`2,226`**），倒逼 1848–1851 年改行定居失业津贴（机械工失业行脚比由 1860s `35%` 降至 1910–14 年 `1%`）。**1906 年英国工资普查（成年男工周薪 `≥40s.` 工人贵族占比）**：印刷 **`31.6%`**、钢铁 **`26.8%`**、造船 **`22.0%`**、工程机械与锅炉 **`21.2%`**、棉纺 **`18.6%`** vs 黄麻仅 **`2.2%`**。**1889 煤气工罢工倒逼机械化（伦敦各煤气公司）**：八小时制使 `1888` 至 `1890–91` 碳化工资总额暴涨 **`+35%–53%`**（伦敦 **`+47%`**），直接推动伦敦煤气公司厂房与机器扩建年均资本开支（不含购地）由 `1880–84` 年 **`£127,000`** 跃升至 `1890–92` 年 **`£320,000`**
~~~~

### 3. 伦敦 76,500 吨死肉年销量漏列 Leadenhall 市场

`sources/monographs/taylor_1975_standard_of_living_debate/ch06_pages_151-175.md` 第 979–980 行：Hartwell 引 Poole 估算 `1850` 年 **Newgate 与 Leadenhall 两处市场**年销量合计 `76,500` 吨（`"yearly sales at Newgate and Leadenhall amounted to 76,500 tons"`），三处衍生文本漏列 Leadenhall。

**cards/concepts/CON-standard-of-living-debate.md，第 31 行；glossary/CONCEPT_GENEALOGY_INDEX.md，第 212 行；data/DATA-01-luddism-wages-and-automation-series.md，第 389 行**

Target

~~~~text
Newgate 铁路乡间肉市（年合销 `76,500` 吨）
~~~~

Replacement

~~~~text
Newgate 与 Leadenhall 等乡间宰杀肉市（1850 年两市合销 `76,500` 吨）
~~~~

### 4. Neale 巴斯序列账簿归属与 1801 缺值年份修正

`sources/monographs/taylor_1975_standard_of_living_debate/ch08_pages_201-225.md` 第 722–748 行与 `ch09_pages_226-250.md` 第 24–30、273–275 行：Neale 所据档案为巴斯 **Walcot 教区公路监督官账簿**（`Highway Accounts, Walcot`），非“修道院”；用 Schumpeter–Gilboy 指数（`1780 = 100`）测得 `1812` 谷底为 **`53`**，用巴斯本地零售指数（`1838 = 100`）测得 `1812 = 64`、`1832–35 = 112`、`1843–44 = 161–163`。

**data/DATA-01-luddism-wages-and-automation-series.md，第 389 行**

Target

~~~~text
Neale 巴斯修道院筑路日工序列（`1780=100`）：`1801` 跌至 **`57`**、`1812` 谷底 **`53`**，`1830s` 始回升逾 `120`
~~~~

Replacement

~~~~text
Neale 巴斯 Walcot 教区公路劳工序列：按 Schumpeter–Gilboy 指数（`1780=100`）于 `1812` 跌至谷底 **`53`**，按巴斯零售指数（`1838=100`）由 `1812` 的 **`64`** 回升至 `1832–35` 均值 **`112`**（仅复战前水平），至 `1843–44` 铁路施工期方跃升至 **`161–163`**
~~~~

### 5. `CON-tramping-artisan-and-labour-aristocracy.md` 将英文要义概括置于直引双引号内

`cards/concepts/CON-tramping-artisan-and-labour-aristocracy.md` 第 54 行虽注明“要义对照”，但外加英文双引号易被误认作逐字引文，应改为直接引述 `ch06_4_the_tramping_artisan.md` 原文并附精确行号。

**cards/concepts/CON-tramping-artisan-and-labour-aristocracy.md，第 54 行**

Target

~~~~text
   - Hobsbawm (1964 Ch. 4): `"Far from promoting the mobility of labour in the sense of the classical economists, tramping was designed to prevent the 'natural' equalization of wages by draining off local surpluses while maintaining local closed-shop standards."`（要义对照 `ch06_4_the_tramping_artisan.md`）
~~~~

Replacement

~~~~text
   - Hobsbawm (1964 Ch. 4): `"The Ironfounders in 1840 paid out the best part of £11,500 on tramping—for a total membership, in and out of jobs, of under 3,500. Seven years earlier they had only spent £800."` `[ch06_4_the_tramping_artisan.md#L412-L415]`（并论证行脚网旨在抽走地方过剩劳力以护持闭门标准工价而非古典经济学式的市场工资均等化）
~~~~

## P1

### 1. 《斯温船长》事件卡将附录 II 抵澳汇总 481 人写作“启航”

`sources/monographs/hobsbawm_rude_1969_captain_swing/ch23_appendix_ii_summary_of_repression.md` 第 7、43 行表头明确为 `Arr. in N.S.W. 149` 与 `Arr. in V.D.L. (Tasm.) 332`（合计 `481` 系附录 II 汇总抵埠人数，与第 14 章逐船核实的 `476` 人形成两套抵澳口径，非“启航”人数）。

**cards/events/EVT-1830-1832-captain-swing-riots.md，第 52 行**

Target

~~~~text
505 人判流放、481 人启航（新南威尔士抵达 149 人、塔斯马尼亚抵达 332 人；第 14 章逐船核实 476 名船册人员
~~~~

Replacement

~~~~text
505 人判流放、附录 II 汇总抵埠 481 人（新南威尔士 149 人、塔斯马尼亚 332 人；第 14 章逐船核实 476 名船册抵澳人员
~~~~

### 2. 生活水平大辩论概念卡 `[T2]` 并列平减涨幅时补齐对应时段

`sources/monographs/taylor_1975_standard_of_living_debate/ch01_pages_26-50.md` 第 105–120 行（`Table II, p. xxv`）：`+5%` 对应 `1790–1840`、`+14%` 对应 `1790–1850`，而 GRS 批发指数在两时段分别为 `+25%` 与 `+75%`。

**cards/concepts/CON-standard-of-living-debate.md，第 31 行**

Target

~~~~text
同一货币工资配 GRS 批发指数涨 `+75%`，改配 Wood 零售指数仅 `+5%`–`+14%`
~~~~

Replacement

~~~~text
同一货币工资配 GRS 批发指数在 `1790–1840` 涨 `+25%`、`1790–1850` 涨 `+75%`，改配 Wood 零售指数仅各涨 `+5%` 与 `+14%`
~~~~
