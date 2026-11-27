# AUD-008 · Wave 17 美国编剧工会与演员工会聚焦对勘审计

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 0 | 0 | 0 |
| P1 | 4 | 6 | 7 |
| P2 | 0 | 0 | 0 |

## P1

### 1. 电子游戏实时生成报酬误挂 AMPTP 关系边

同卡第 39 行已将两轮 IMA 的对手列为游戏签约方。750% 的文本依据是游戏协议摘要（sagaftra_2025_ima_summary/ch00，第 396–405 行）。第 36 行把这一义务归给了影视谈判对手。

**cards/organizations/ORG-sag-aftra.md，第 36 行**

Target

~~~~text
| `ORG-amptp` | `ai-and-pension-bargaining` | 2023–2030（2023 & 2026 MOA / IMA） | 围绕EBDR/ICDR、Synthetic 10/15/20日非禁令仲裁（2030-06-30日落）、7.5x实时生成与2028养老金合并展开契约博弈 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-sagaftra-2023-2026-primary-moa-replicas-synthetics-and-pensions`, `CLM-svelch-sagaftra-2016-2025-video-game-strikes-and-voice-ai`（S/A/B级） |
~~~~

Replacement

~~~~text
| `ORG-amptp` | `ai-and-pension-bargaining` | 2023–2030（2023 & 2026 影视 MOA） | 围绕EBDR/ICDR、Synthetic 10/15/20日非禁令仲裁（2030-06-30日落）与2028养老金合并展开契约博弈 | `DEB-luddism-to-neo-luddism-continuity`, `CLM-sagaftra-2023-2026-primary-moa-replicas-synthetics-and-pensions`（S/A/B级） |
~~~~

### 2. 将劳资双方对基金的共同建议记为已授予福利

复工协议 sagaftra_2025_ima_strike_suspension/ch00 第 6、7 项均以 jointly recommend to the trustees 引出。协议能证明双方负有提出建议的义务，确认实际补授还需受托人决定或执行记录。

**cards/events/EVT-2024-2025-sag-aftra-video-game-strike.md，第 28 行**

Target

~~~~text
医保按罢工期
~~~~

Replacement

~~~~text
双方承诺向医保计划受托人共同建议：医保按罢工期
~~~~

**cards/events/EVT-2024-2025-sag-aftra-video-game-strike.md，第 28 行**

Target

~~~~text
**AFTRA Retirement Fund** 视
~~~~

Replacement

~~~~text
双方另承诺向 **AFTRA Retirement Fund** 受托人共同建议：视
~~~~

**timeline/L2_chronicles/L2_1912_2026_hollywood_unions_wga_sagaftra.md，第 65 行**

Target

~~~~text
撤回两宗 NLRB 指控并追溯医保/AFTRA 退休金积分
~~~~

Replacement

~~~~text
撤回两宗 NLRB 指控，并向两基金受托人共同建议追溯认定医保资格及退休金积分
~~~~

### 3. 编剧室最低人数和聘期的适用范围失真

2023 WGA MOA，wga_2023_mba_moa/ch01_a_theatrical.md 第 573–588 行，按订单集数规定三个编制档次，并明确聘期保障上限为编剧室实际存续期。表 17 仅列最高人数档，事件卡虽列足三档，仍遗漏聘期上限。

**data/DATA-01-luddism-wages-and-automation-series.md，第 330 行**

Target

~~~~text
6 编剧室保底 `20 周`
~~~~

Replacement

~~~~text
适用编剧室按订购集数（≤6、7–12、≥13）分别至少配 3、5、6 人（含主创），聘期取 20 周与编剧室存续期之较短者
~~~~

**cards/events/EVT-2023-hollywood-wga-sag-aftra-strikes.md，第 57 行**

Target

~~~~text
最低 `20 周`
~~~~

Replacement

~~~~text
聘期保障以 `20 周` 与编剧室存续期之较短者为限
~~~~

### 4. 编年结论扩大训练许可通知义务的触发范围

2026 WGA MOA，wga_2026_mba_moa/ch02_4_terms_and_conditions_for_high_budget_d.md 第 505–514 行，将许可对象限定为非关联第三方，亦分别规定书面通知与应工会请求会谈的条件。

**timeline/L2_chronicles/L2_2023_2026_hollywood_collective_bargaining.md，第 24 行**

Target

~~~~text
第三方有偿商业训练授权纳入“通知与保密协商”
~~~~

Replacement

~~~~text
向非关联第三方有偿许可使用合同涵盖的文学材料、训练面向公众且商业可得的生成式 AI 系统以生成新输出，纳入书面通知范围；工会提出请求时，公司须在适当保密协议下会谈，可讨论报酬
~~~~
