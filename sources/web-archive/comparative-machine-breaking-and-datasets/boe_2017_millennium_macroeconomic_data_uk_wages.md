---
title: "Bank of England — A Millennium of Macroeconomic Data for the UK（v3.1 开源历史宏观数据门户与 1750–1870 实际工资基准档案）"
author: "Ryland Thomas & Nicholas Dimsdale (Bank of England; originally with Sally Hills)"
source_url: "https://www.bankofengland.co.uk/statistics/research-datasets"
wayback_verified_url: "https://web.archive.org/web/20240526125949/https://www.bankofengland.co.uk/statistics/research-datasets/"
secondary_reference_url: "https://fred.stlouisfed.org/release?rid=389"
tertiary_reference_url: "https://ourworldindata.org/grapher/nominal-wages-consumer-prices-and-real-wages-in-the-uk-since-1750"
retrieved_at: "2026-11-24"
published_date: "2010 Q4（初版 Three Centuries）；2017（扩展版 A Millennium v3.1，更新至 2016 年）"
source_tier: "S级"
epistemic_tier: "S级"
archive_mode: "structured_research_dossier"
language: "en"
edition_note: "英国央行（Bank of England）官方历史宏观研究数据集门户说明及公开镜像（FRED Release 389 + Our World in Data 2017 整理版 CSV）核验档案。注：2026-11-24 直接连接 bankofengland.co.uk 出现 TCP 超时（HTTP 000），故官方说明文本核自 Wayback Machine 2024-05-26 公开快照，序列口径与基准数值核自圣路易斯联储 FRED（rid=389；CPIUKA / AWEPPUKA）与 Our World in Data 公开 CSV/JSON 元数据（下载日期 2026-11-24）。原始 28MB Excel 工作簿未整体下载，待有需要时可按官链获取。"
---

# 英国央行《千年英国宏观经济数据》（*A Millennium of Macroeconomic Data for the UK*）开源门户与工资口径档案

## 一、数据集官方元信息与演化脉络

- **数据集名称**：*A Millennium of Macroeconomic Data for the UK*（简称 OBRA / Millennium Dataset），**Version 3.1**（已更新至 2016 年，官方 Excel 工作簿约 28MB，路径 `https://www.bankofengland.co.uk/-/media/boe/files/statistics/research-datasets/a-millennium-of-macroeconomic-data-for-the-uk.xlsx`）。
- **起源与编者**：最初伴随 2010 年第四季度《英国央行季报》（*Bank of England Quarterly Bulletin*）论文 Sally Hills, Ryland Thomas & Nicholas Dimsdale, *"The UK recession in context — what do three centuries of data tell us?"* 发布，原称 *Three Centuries of Macroeconomic Data*；后由 Ryland Thomas 与 Nicholas Dimsdale 整合 Broadberry 等人中世纪/近代早期国民账户重构大幅前推至 13 世纪（个别基准估计回溯至 1086 年《末日审判书》），并更名为 *A Millennium of Macroeconomic Data for the UK*（页面联系人：`ryland.thomas@bankofengland.co.uk`）。
- **权威开放镜像与可编程接口**：
  1. **圣路易斯联储 FRED（Release ID `389`）**：<https://fred.stlouisfed.org/release?rid=389>（页面标题已核实：`A Millennium of Macroeconomic Data for the UK | FRED | St. Louis Fed`）。核心工资与物价序列包括：
     - **`CPIUKA`**（*Consumer Price Index in the United Kingdom*，年度，非季调，`2015=100`，更新至 2016 年值 `100.66`）：<https://fred.stlouisfed.org/series/CPIUKA>
     - **`AWEPPUKA`**（*Average Weekly Earnings Per Person in the United Kingdom*，年度，非季调，英镑/周，2016 年值 `£503.200`）：<https://fred.stlouisfed.org/series/AWEPPUKA>
     - 另有 `CPIIUKA`（CPI 通胀率）、`SAWEUKM` 等关联序列。
  2. **Our World in Data (OWID) 公开提取 CSV/JSON**：<https://ourworldindata.org/grapher/nominal-wages-consumer-prices-and-real-wages-in-the-uk-since-1750>（直接开放下载 `.csv` 与 `.metadata.json`，含 **1750–2015 年共 266 个年度观测值**，三列：`Spliced Consumer Price index 2015=100`、`Nominal Average Weekly Wages (£)`、`Real Average Weekly Wages (£ in 2015 prices)`）。

---

## 二、官方口径警示与版权说明（直接核自 FRED 序列注释）

FRED `CPIUKA` 与 `AWEPPUKA` 官方 *Notes* 栏明确给出以下方法论警示与使用许可：

1. **拼接序列（Spliced Series）的固有边界**：
   > 英国央行明确提示：“该序列系英国央行将多项学术研究与官方统计来源拼接而成……**敬请使用者查阅原始工作簿中对应工作表背后的假设；在许多情况下，采用替代性假设可能更为恰当**（*Users are advised to check the underlying assumptions behind this series in the relevant worksheets of the spreadsheet. In many cases alternative assumptions might be appropriate*）。”
2. **禁止把拼接总序列当成单一学派定论**：
   - 在工业革命核心窗口（1750–1850 年），英国央行总表将 Feinstein (1998)、Clark (2005)、Phelps Brown & Hopkins、Bowley、ONS 等不同历史阶段来源首尾拼接而成（OWID 2017 元数据亦注明 CPI 拼接用于处理商品篮子进出变化）。
   - 因此，该数据集极适合用于**宏观长时段趋势定位与年度物价冲击识别（如拿破仑战争与 1812 年饥荒通胀峰）**，但在回答“1790–1840 年实际工资究竟涨了 12% 还是 50%–75%”这一学派争论时，**严禁仅凭 BoE 单一拼接序列覆盖 Feinstein / Allen / Lindert-Williamson / Clark 各自独立的原始物价篮子与样本分母**。
3. **版权与引用许可**：FRED 注明用户可在自身研究中复现该系列，前提是适当标引英国央行及原始底表来源（*Copyrighted: Citation Required*）。

---

## 三、已核工业革命与卢德时期年度基准值（1750–1870，OWID 导出 BoE 2017 序列）

下表直接提取自 2026-11-24 下载核验的 OWID `nominal-wages-consumer-prices-and-real-wages-in-the-uk-since-1750.csv`（口径：全英拼接平均周薪，CPI 基准 `2015 = 100`，实际周薪按 2015 年英镑计价）：

| 年份 | 拼接 CPI（`2015=100`） | 名义平均周薪（`£`） | 实际平均周薪（2015 年 `£`） | 历史节点对照 |
| :---: | ---: | ---: | ---: | :--- |
| **1750** | `0.6605` | `0.286` | `43.32` | 工业革命前夕基准 |
| **1760** | `0.7199` | `0.277` | `38.51` | 纺织机械发明前夕 |
| **1770** | `0.8005` | `0.331` | `41.33` | 珍妮机/水力纺纱机推广初期 |
| **1780** | `0.8176` | `0.331` | `40.47` | 美国独立战争期间 |
| **1790** | `0.9763` | `0.349` | `35.72` | “恩格斯停顿”起点窗口 |
| **1800** | `1.7560` | `0.438` | `24.95` | 拿破仑战争粮价暴涨谷底（CPI 较 1790 年飙升 `+79.9%`） |
| **1810** | `1.8711` | `0.590` | `31.54` | 卢德运动前一年 |
| **1811** | `1.8168` | `0.608` | `33.47` | **诺丁汉卢德起爆年** |
| **1812** | `2.0566` | `0.608` | `29.57` | **卢德高潮与《破坏织机法》年**：名义周薪停滞、CPI 同比暴涨 `+13.2%`，实际周薪单年骤降 **`-11.7%`** |
| **1813** | `2.1080` | `0.617` | `29.27` | 约克巡回审判处决卢德分子年（CPI 达拿破仑战争极值附近） |
| **1815** | `1.6434` | `0.581` | `35.37` | 滑铁卢战后物价回落 |
| **1820** | `1.5155` | `0.554` | `36.58` | 战后通缩调整期 |
| **1830** | `1.2861` | `0.528` | `41.02` | **斯温船长暴动年**（刚回升至接近 1770–1780 水平） |
| **1840** | `1.4422` | `0.537` | `37.20` | 宪章运动高潮与“恩格斯停顿”末段（仍低于 1750/1780 基准） |
| **1850** | `1.0867` | `0.545` | `50.19` | **战后首次显著突破 1750 年水平**（较 1840 年大涨 `+34.9%`） |
| **1860** | `1.2063` | `0.608` | `50.41` | 维多利亚中期稳步上行 |
| **1870** | `1.2273` | `0.689` | `56.10` | 实际工资进入持续增长通道 |

---

## 四、与本库 `DATA-01` 及霍布斯鲍姆精读的对接说明

- **严禁与 `DATA-01` 表 2 机械焊接**：本表反映全英拼接平均周薪（受 Feinstein 传统影响，1790–1840 年呈现显著停滞且 1812–1813 年遭受战时剧烈通胀冲击），而 `DATA-01` 表 2 反映的是 1806–1820 年**棉纺织单行业**（尤其是手织工实际工资跌至 1800 年峰值 25%）的灾难性崩塌。两套分母一为“全经济平均”、一为“受自动化直接替代的手织工部门”，并读恰可说明：**即便在全经济实际工资剧烈承压的 1811–1813 年，手织工/针织工的相对处境远比全英均值更加恶化**。
- **后续可扩充项**：若后续需要直接核查 Excel 工作簿内的 `A47` / `A48` 原始拼接公式与分来源注记，可从 BoE 官方媒体链接直接下载 `a-millennium-of-macroeconomic-data-for-the-uk.xlsx`。
