---
title: "Collective Action in Tech archive, frozen GitHub mirror"
author: "JS Tan, Nataliya Nedzhvetskaya, and Collective Action in Tech"
publication: "Collective Action in Tech / GitHub collective-action/tech"
published_date: "2023-03-18"
source_url: "https://github.com/collective-action/tech"
retrieved_at: "2026-11-23"
source_tier: "A级"
epistemic_tier: "A级"
archive_mode: "structured_research_dossier"
language: "zh"
notes: "计数来自 2026-11-23 下载的 actions.csv，与仓库 README 表内的 506 条、Last Updated 18/03/2023 11:00PM 一致。文件内最晚行动日是 2022-04-29。仓库 LICENSE 为 Unlicense，奉献的是软件；本档只报告自行点算的字段，不复制行动叙事。现行数据站 data.collectiveaction.tech 在检索日只渲染出空的计数句，没有显示数字，故 2026 年的在库总量不在本档。多标签字段的百分比不能把一行只算进一个类。"
---

# Collective Action in Tech：2023-03-18 冻结镜像的口径

> 归档说明：开放数据的研究档案。下面的数是对一份公共 CSV 的点算。它们描述的是“被这个档案收录的、有公开报道的科技业集体行动”，不是美国或全球科技就业的抽样框。

## 档案是什么

现行关于页写：Collective Action in Tech（CAIT）起初记录科技业的集体行动，后来成为工人讲述、共享资源和理论化这场运动的社区。关于页列举的学术使用包括 FAccT、*Oxford Handbook of AI Governance*、CSCW 与 *ILR Review*。它也写到 2023 年的 MIT Open Data Prize，以及与 Tech Workers Coalition 一起组织的 Circuit Breakers 会议（原 Labor Notes Tech）。维护者栏有 Ben Tarnoff、Clarissa Redwine、Cella Sum、Emily Mazo、JS Tan、Kristen Sheets、Michelle Bao。

GitHub 仓库 `collective-action/tech` 顶部声明：仓库已弃用并迁走，数据库见 https://collectiveaction.tech 。README 仍给引用格式：Tan, JS and Nataliya Nedzhvetskaya（2020），*Collective Action In Tech*。产业定义写在 README：核心业务是信息技术的公司；相邻的游戏与数字媒体排除在外。收录目标是公开报道的行动，并请读者用表单补录。这是一套依公开报道和众包补录建成的事件档案，漏报的是没有登上他们所用新闻源的行动。

2026-11-23 打开 https://data.collectiveaction.tech/ ，页上的计数句是 “Currently, there are collective actions documented.” 数字没有渲染出来。不把搜索引擎曾经索引到的 542 当作本日在库总量。

## 这份 CSV 的分母

`actions.csv` 506 行，全部有日期。最早 1969-03-04，最晚 2022-04-29。README 的 Last Updated 是 2023-03-18 23:00。因此 2022 年只覆盖到 4 月 29 日，不能把“26 条”读成 2022 全年。

| 年 | 行数 | 年 | 行数 |
| :--- | ---: | :--- | ---: |
| 1969 | 1 | 2014 | 12 |
| 1970 | 3 | 2015 | 8 |
| 1973–2011（有记录的各年） | 合计 22 | 2016 | 12 |
| 2012 | 6 | 2017 | 12 |
| 2013 | 8 | 2018 | 41 |
| 2019 | 116 | 2020 | 127 |
| 2021 | 111 | 2022（至 04-29） | 26 |

2017 年 1 月 1 日及以后 433 行。2020 年 1 月 1 日及以后 264 行，其中含截断的 2022 年。

作者自己的早先文章用的是更早的快照，不能与此表修订。2020-12-31 的站内文写：2020 年记录 119 起，对上一年的 114 起。冻结文件里这两年是 127 与 116。差额与“年底之后继续回补旧年”相容，本档不把哪一个数改成另一个。*卫报》2019-12-22，Nedzhvetskaya 与 Tan 写：2019 年公开报道的行动超过一百起，几乎是 2018 年的三倍，是 2017 年的九倍。冻结文件的 116 / 41 / 12 与这句的倍数同向，但不是他们在 2019 年 12 月所用的那份表。

## 多标签，所以不能加总成 100%

`struggles`、`actions`、`employment_types`、`companies`、`locations` 都是一行可有多个值。下面的数是“至少带有该标签的行数”，分母一律是 506。

议题：pay and benefits 232，working conditions 216，ethics 146，discrimination 73，unfair labor practices 71，job security 61，na 2。裁员没有单独字段。job security 是最接近的编码，61/506。它包含裁员，也包含其他就业稳定争议，本档没有逐条重读描述来拆开。

行动形式：protest 205，open letter 142，strike 112，union drive 56，union representation 48，legal action 38，resources 15，union contract 4。

雇佣类型：white collar workers 217，inhouse workers 204，blue collar workers 129，gig workers 118，contract workers 76，na 27。白领与内部雇员高度重叠。不能说“43% 是白领、40% 是内部雇员”然后把它们当成两群人。

地点：只含 usa 的 338 行，不含 usa 的 157 行，两地都有的 11 行，空地点 0 行。判定是地点字符串里是否出现 “usa”。这不是国籍，也不是工人的出生地。非美国的 157 行说明档案不是只收美国，美国仍是多数。

公司字段出现次数最高的是 amazon 108，google 64，uber 49，字面值 none 28，microsoft 27，facebook 27，lyft 19，instacart 16，apple 15。alphabet 另有 10，不并入 google，因为档案把它们分成了两个字符串。

标签里单独成词的 ai 有 14 行。含 surveillance 的标签 6 行。AI 与监控在这套标签里是少数。伦理 146 行是更大的桶，里面有军事合同、警务和歧视，不全是人工智能。

## 口径上不能做的减法

- 不能用 506 减“美国工会会员率”或减某公司员工总数。一行是一次被收录的行动，人数在 `workers` 字段，大量行动没有人数。
- 不能把 2022 年的 26 读成运动退潮。文件在 4 月 29 日停下，而 README 的更新日是次年 3 月。
- 2019 年《卫报》文中的 57%（2006–2019，由仓库、网约车、服务业等较无特权的工人领导）是作者当时的划分。本次没有用他们后来的雇佣类型字段重算这个 57%。
- 直播站点没有给出 2026 年的总数。冻结镜像不能代表 2023 年 4 月以后的裁员潮、生成式 AI 争议或 2024–2025 年的外包审核诉讼。那些行动若被现行库收录，不在这 506 行里。
