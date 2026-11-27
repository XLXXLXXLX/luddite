# AUD-006 · Wave 14–15 事件卡、专题编年与原典/AI 论断卡异源审计

审计方：Anthropic 家族（Claude Opus 5.5）。被审：OpenAI 家族撰写的 4 张事件卡、2 卷 L2 编年，以及 Wave 14 的 10 张原典/AI 论断卡。本报告是唯一写入文件；下列 Target / Replacement 均未写回业务目录。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 0 | 0 | 0 |
| P1 | 2 | 3 | 4 |
| P2 | 4 | 4 | 4 |
| 合计（文件去重） | 6 | 6 | 8 |

8 条 Target 均按 UTF-8 读入、统一换行后，在各自目标文件中精确出现 1 次。

已对上原文、因而不单列的口径：

- **10 张论断卡的原文直引**：脚本把引文按省略号切段、规范化引号、软连字符与换行后，逐段回查 `sources/`。李嘉图（第 3 推论 `ch35#L183-L185`、15,000l.→7500l. 一段、“wholly annihilated”、“two days labour”）、斯密（制针 18 道工序与 48,000 枚、心智麻木段、“tacit, but constant and uniform combination”）、泰勒（soldiering、计划移交管理层、“fair day's work”、3 6/10 倍与 60%）、Brynjolfsson（15% 摘要、0.5 次/36%、12% 工时、离职降 40%、训练数据补偿）、Acemoglu（Hulten 定理段与 −0.72% 福利段）、ILO（文书 24%/58%、女性 3.7% 与男性 1.4%、高收入国 7.8%/2.9%、27 亿无网与 49% 企业停电）全部逐字命中。未命中的片段都是 PDF 软连字符（如 `ex­posed`、`corre­sponding`）造成的，不是措辞差异。
- **李嘉图算例**：£20,000 资本、£7,000 固定资本 + £13,000 流动资本、第 2 年 £7,500 必需品 + £7,500 机器、流动资本降到 £5,500（降 57.7%）、总产值 £15,000→£7,500，与第 31 章一致；“100 人或 1,000 人、£10,000 或 £20,000”与第 26 章一致。两卡都保留了章末反禁机立场与年度储蓄补偿，没有把李嘉图写成单向的卢德同路人。
- **Brynjolfsson 版本**：两卡都标 `arXiv:2304.11771v2`（2024 年 11 月），N=5,172、+15.2%（Table 2 col. 3 的 0.301）、最低五分位 +36%、1,636 人处理后样本与 Gemini 语言评分都能在本地 v2 文本中找到。
- **斯温司法与毁机分母**：1,976 人受审、252 判死、19 处决（16 人因纵火）、505 判流放/481 启航、22 郡 387 台脱粒机 + 26 台其他农机、1830-08-28 Lower Hardres 至 1832-09-03 剑桥郡，与精读笔记一致；事件卡把机器计数、受审人数和 9,674 教区回归样本分列为三种分母，Hammond 13 郡 457 人也注明覆盖范围不同。卡和编年都没有把 1820–1823 年沿海麦价跌幅写成 1830 年序列。Caprettini 与 Voth 的 26.1% / 13.6% 已注明是无条件对照。
- **WGA 2023 条款**：事件卡与编年只写“保留训练问题上的权利主张”和 2026 年许可通知，没有“绝对禁止训练”一类断言。WGA 批准票 8,435/8,525，SAG-AFTRA 78.33% 赞成、投票率 38.15%，与工会公告一致。
- **里昂与拔塞**：1831 年近 200 死与多数被告无罪、1834 年逾 300 死、1837 年大赦、1835 年 Faucher 讣文及 3 月 1 日反驳、乌斯特 75 人被捕、Reid 72 名宪章派中 49 名棉纺从业者、Peel 36 座锅炉，都与简报或精读笔记的口径一致；事件卡对斯托克波特与西约克郡的反差处理平衡。

未逐行复核、因此既不记通过也不记缺陷：Caprettini 与 Voth“近制造业中心组 OLS 系数约为远离组三分之一”；Hammond 第 13 章 p. 324 的 457 人；Delpech 1834 年“近 600 人受伤”；SAG-AFTRA FAQ 的行号；Brynjolfsson 团队首人上线时间 2SLS 的 +0.55；Ricardo 卡对 Noble 1995 的转述。

## P0

本批无 P0。

## P1

### P1-01 斯温事件卡把圈地缓冲写成已确证的结论，并挂在 Caprettini 与 Voth 名下

Caprettini 与 Voth 的圈地调节只赋值到登记区（N=6,715），高圈地子样本一阶段 F=2.6，所以只报告 OLS 分组，作者自己称为启发性证据。Hobsbawm 与 Rudé 还明确批评过 Hammond 夫妇的圈地单因解释。边表现在用肯定句写因果，口径超出了证据。

[cards/events/EVT-1830-1832-captain-swing-riots.md:37](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1830-1832-captain-swing-riots.md:37>)

**Target**

```text
早期圈地减弱了公地生计缓冲，农业雇工在机器冲击下可用退路更少。
```

**Replacement**

```text
Caprettini 与 Voth 在登记区层级（N=6,715）观察到高圈地地区机器与骚乱的关联更强，但该子样本一阶段 F 仅 2.6，只报告 OLS 分组，属启发性证据；Hobsbawm 与 Rudé 也反对把圈地当单一原因。
```

### P1-02 WGA 2026 第 72.G.2 条按“合同正文”转述，本地却只有 B 级会员指引

`RN-wga-sagaftra-2023-2026-ai-collective-bargaining.md` 第 27 行写明，WGA West 权益页是 B 级会员指引，`2023_mba_moa.pdf` 与 `2026_mba_moa.pdf` 原件没有下载入库；`sources/` 中也检索不到 `72.G`。事件卡和编年逐项列出许可条件，还声称“据合同正文”，来源层级被写高了。条件内容本身不必删除，但应标明是转述。

[cards/events/EVT-2023-hollywood-wga-sag-aftra-strikes.md:29](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2023-hollywood-wga-sag-aftra-strikes.md:29>)

**Target**

```text
2026 年 MOA 第 15 项修订第 72.G.2 条，明确许可须
```

**Replacement**

```text
据该说明及其链接的 2026 年 MOA（原件未入本地档案，本库现有依据为 B 级会员指引），MOA 第 15 项修订第 72.G.2 条，所述许可须
```

[cards/events/EVT-2023-hollywood-wga-sag-aftra-strikes.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-2023-hollywood-wga-sag-aftra-strikes.md:55>)

**Target**

```text
通知的触发条件与报酬讨论程序据合同正文。
```

**Replacement**

```text
通知的触发条件与报酬讨论程序按官方 MOA 链接转述，MOA 原件尚未下载入库，入库前不作合同原文逐字核验。
```

[timeline/L2_chronicles/L2_2023_2026_hollywood_collective_bargaining.md:15](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_2023_2026_hollywood_collective_bargaining.md:15>)

**Target**

```text
合同以有对价支付给公司
```

**Replacement**

```text
据会员指引转述（2026 MOA 原件未入本地档案），合同以有对价支付给公司
```

## P2

### P2-01 斯温事件卡的 2SLS 行没有给出 F 值和 11% 广告覆盖，“一阶段偏弱”说不清强弱

[cards/events/EVT-1830-1832-captain-swing-riots.md:54](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1830-1832-captain-swing-riots.md:54>)

**Target**

```text
近工业子样本一阶段偏弱，故将这一差异当作替代就业的机制佐证。
```

**Replacement**

```text
全样本一阶段 F 为 17.7（加区域固定效应后 15.9）；近工业子样本加区域固定效应后一阶段 F 仅 2.3，故分组只报告 OLS，这一差异只是替代就业的启发性佐证，不是 IV 因果估计。320 个发生毁机的教区中仅 36 个（11%）此前有报刊广告记录，测量误差是 2SLS 系数（6.361–6.557）远大于 OLS（0.353–0.389）的主要原因之一。
```

### P2-02 Brynjolfsson 技能压缩卡只写了 v1 的 14%，缺 v1 的样本量和低技能增幅

v1 的数字没有存入本地，所以要注明出处。

[historiography/claims/CLM-brynjolfsson-2024-genai-skill-compression-novice-gains.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-brynjolfsson-2024-genai-skill-compression-novice-gains.md:42>)

**Target**

```text
不同于 Acemoglu（2024）与 Autor（2024）所引 2023 年 4 月初稿（14%）
```

**Replacement**

```text
不同于 Acemoglu（2024）与 Autor（2024）所引 2023 年 4 月初稿（v1 / NBER w31161：N=5,179、平均 +14%、新手与低技能 +34%；v1 未入本地档案，数字据其摘要，不得与 v2 的 N=5,172、+15.2%、+36% 混用）
```

### P2-03 拔塞编年把“多家厂主接受停工”写成“大多未抵抗”

事件卡已经写明 Bradshaw 厂的冲突说明资方反应并不一致，编年的写法比事件卡和 Reid 与 Reid 的原意更绝对。

[timeline/L2_chronicles/L2_1830_1844_european_labor_conflicts.md:15](<C:/Users/lsaax/.t3/projects/luddite/timeline/L2_chronicles/L2_1830_1844_european_labor_conflicts.md:15>)

**Target**

```text
厂主面对订单萎缩大多未抵抗。
```

**Replacement**

```text
Reid 与 Reid 认为订单萎缩使多家厂主接受短暂停工，Bradshaw 厂的冲突说明资方反应并不一致。
```

### P2-04 里昂事件卡用“据此”虚构了市档案馆和 Delpech 之间的依据关系

[cards/events/EVT-1831-1834-lyon-canut-revolts.md:43](<C:/Users/lsaax/.t3/projects/luddite/cards/events/EVT-1831-1834-lyon-canut-revolts.md:43>)

**Target**

```text
里昂市档案馆据此对
```

**Replacement**

```text
里昂市档案馆也对
```

## 无 P0/P1 缺陷的文件

- `EVT-1831-1834-lyon-canut-revolts.md`、`EVT-1842-plug-plot-general-strike.md`、`L2_1830_1844_european_labor_conflicts.md`：只有 P2。
- 李嘉图 2 卡、斯密 2 卡、泰勒 2 卡、`CLM-acemoglu-2024-hulten-theorem-modest-ai-tfp-gains.md`、`CLM-ilo-2023-clerical-gender-and-income-country-asymmetry.md`、`CLM-brynjolfsson-2024-tacit-knowledge-codification-and-turnover.md`：直引逐字命中，无缺陷；`CLM-brynjolfsson-2024-genai-skill-compression-novice-gains.md` 只有 P2-02。
