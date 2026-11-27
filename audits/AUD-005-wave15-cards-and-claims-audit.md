# AUD-005 · Wave 15 案例、理论、政策卡与 Batch H 札记和主张审计

范围为 8 张实体卡、5 篇阅读札记与 10 张原子主张卡。证据以库内原书转录、官方条文及新闻或诉讼支持方的卷宗为限。重点复核数值分母、引文与锚点、论断归属和元数据。抽查了重点段落与标注引文，未逐页对照纸本或重查卷宗外的新裁决。

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 4 | 6 | 11 |
| P1 | 7 | 9 | 16 |
| P2 | 6 | 9 | 16 |
| 首轮合计（文件去重） | 17 | 17 | 43 |

首轮签发时，43 条 Target 均按 UTF-8 读入、统一换行后在各自目标文件中精确出现一次。复查时，首轮 43 条替换已全部在目标文件中出现，相应旧 Target 已全部消失。下列补审四项仍待处理。8 张实体卡的 T1 为 87–107 非空白字符，均符合 150 上限。卡片覆盖状态、视角词表与主张卡信源等级检查无异常，未命中项目配置中的煽情或提示词泄漏词表。

补审当前待处理 4 项（P0 0、P1 3、P2 1），涉及 4 个文件、7 个替换片段。该 7 条 Target 均在当前目标文件中精确出现一次。

## P0

### P0-01 第 11 条复核权漏掉经营用户例外

欧盟官方条文库内档案（2024/2831，第 11(2)、(3)、(5) 条，L257–260）规定，兼具《条例 (EU) 2019/1150》所定义经营用户身份的人不适用第 11 条。收到复核请求起算的答复期限与作出侵权决定起算的纠正期限各为两周。

[cards/policies/POL-2024-eu-platform-work-directive.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:28>)

**Target**

```text
第 7–11 条覆盖全部平台劳动者
```

**Replacement**

```text
第 7–10 条覆盖各类平台劳动者，第 11 条排除兼具《条例 (EU) 2019/1150》所定义经营用户身份的人
```

[cards/policies/POL-2024-eu-platform-work-directive.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:27>)

**Target**

```text
第 11 条规定指定联系人、书面理由与两周复核
```

**Replacement**

```text
第 11 条规定指定联系人及特定决定的书面理由，复核答复最迟在收到请求后两周内作出，侵权决定最迟自作出起两周内纠正，无法纠正时须提供适足赔偿
```

[cards/policies/POL-2024-eu-platform-work-directive.md:59](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:59>)

**Target**

```text
| 事后复核 | 第 11 条 | 指定联系人、书面理由、两周复核与纠偏 | 全部平台劳动者 |
```

**Replacement**

```text
| 事后复核 | 第 11 条 | 指定联系人、特定决定的书面理由、两周内答复复核请求、两周内纠正侵权决定或赔偿 | 平台劳动者，兼具法定经营用户身份者除外 |
```

### P0-02 把穆达稻区的毁机记录落到塞达卡村内

Scott 中译本 ch41 L8–12 区分区域记录、邻村口述与塞达卡村内未获证实的事件。L12 明言无人忆及村内发生过此类事件，并保留受访者避谈的可能。西里西亚卡的比较边也继承了这一地理混淆。

[cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:19](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:19>)

**Target**

```text
塞达卡穷人夜间拆电池、往油箱灌沙，但未形成斯温式公开毁机。
```

**Replacement**

```text
穆达稻区有夜间隐蔽毁机的记录，塞达卡村民讲述邻村事例，村内发生地点未获证实。
```

[cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:25>)

**Target**

```text
- **隐蔽破坏的形态**：
```

**Replacement**

```text
- **穆达稻区的隐蔽破坏记录**（塞达卡村内尚无事例得到证实）：
```

[cards/cases/CAS-1844-silesian-weavers-uprising.md:37](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1844-silesian-weavers-uprising.md:37>)

**Target**

```text
一端是公开集体焚毁账簿与工厂，一端是夜间匿名拆件；两案共同说明行动公开度取决于劳动市场结构与镇压风险
```

**Replacement**

```text
西里西亚公开毁机毁账簿与穆达稻区匿名破坏形成对照。斯科特记录了塞达卡村民转述的邻村事件，未能确定塞达卡村内是否发生毁机
```

### P0-03 把时薪加定额写成按段计件，并混淆工资询证样本

TIME 库内档案 L29–39 区分三名提供工资口径的雇员与四名谈工作创伤的受访者。其低位职级为月基本工资加奖金、达标佣金，时薪按九小时班折算。150–250 与 70 段是相互冲突的班次产量要求。Foxglove 的 184/185 与峰会逾 150 人仍各按原页保留。

[cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:24](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:24>)

**Target**

```text
四名匿名雇员与工资单显示税后实得约每小时 1.32–2 美元
```

**Replacement**

```text
TIME 按工资单及三名雇员对工资的陈述估算，税后实得约每小时 1.32–2 美元
```

[cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:32](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:32>)

**Target**

```text
语言与判断能力被切成按段计件的标注与审核任务，按最低成本跨国采购
```

**Replacement**

```text
毒性文本标注按段分配并设班次定额，基层月基本工资另加奖金和达标佣金。所引材料未给出按段支付的单价或 Meta 审核员的计酬结构
```

### P0-04 把 Horn 原书的历法异常当作精确日期

Horn ch06 L1330–1353 将维埃纳冲突置于 1819 年 2 月，却印作 February 29, 1819。1819 年为公历平年。保留月份，待以 Horn 所引 Manuel 或地方原始档案核日。Vienne 在法国伊泽尔省。

[reading-notes/RN-horn-2006-path-not-taken.md:71](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-horn-2006-path-not-taken.md:71>)

**Target**

```text
维也纳（`1819-02-29`）
```

**Replacement**

```text
维埃纳（Vienne，1819 年 2 月；Horn 印作 2 月 29 日，确日待核）
```

[historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:37>)

**Target**

```text
法国南方（维也纳、洛代夫，1819–1821）
```

**Replacement**

```text
法国南方（维埃纳、洛代夫，1819–1821）
```

[historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:37](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:37>)

**Target**

```text
（维也纳 11 人、洛代夫 5 人）
```

**Replacement**

```text
（维埃纳 11 人、洛代夫 5 人）
```

## P1

### P1-01 Delfanti 的离职率缺失声明超出了已读章节

Delfanti ch08 L460–487，PDF p. 107，引述 NELP 2020 报告称加州部分仓库年更替率可高达 200%，用平均在岗 1,000 人每年更替 2,000 人说明，并列一处仓库管理者自报低于 1% 和疫情初六个月相对同行的另一项估算。ch07 L623–633 仍未给 TOT 分钟阈值。

[historiography/claims/CLM-delfanti-2021-churn-regime-and-warehouse-worker-struggles.md:32](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-delfanti-2021-churn-regime-and-warehouse-worker-struggles.md:32>)

**Target**

```text
**未提供离职率（churn rate）的百分比、分母或时间窗**
```

**Replacement**

```text
**本条所引章节没有给出 MXP5 年更替率。第 4 章 ch08#L467-L478 转引 NELP，称加州部分设施年更替率可高达 200%，按每年更替人数与平均在岗人数比较**
```

[historiography/claims/CLM-delfanti-2021-churn-regime-and-warehouse-worker-struggles.md:67](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-delfanti-2021-churn-regime-and-warehouse-worker-struggles.md:67>)

**Target**

```text
**“churn（高流动）”没有书中数字**：全书所读章节没有离职率、年度更替率或临时工转正率的数值；“churn regime”是分析标签，量化论证须另找 Amazon 或劳动统计来源。书中仅有叙述性表述（by design、planned employee obsolescence、ever-faster cycles）
```

**Replacement**

```text
**高流动的统计边界**：第 4 章转引的 200% 是加州部分设施年度更替估计，含辞职、裁退及合同不续约，不能外推到 MXP5 或亚马逊全球。本卡所引第 1、6 章对 MXP5 主要用叙述性表述（by design、planned employee obsolescence、ever-faster cycles）
```

[reading-notes/RN-delfanti-2021-the-warehouse.md:146](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-delfanti-2021-the-warehouse.md:146>)

**Target**

```text
论证中心（“by design”“planned employee obsolescence”）没有给出离职率、临时工转正率或流动成本
```

**Replacement**

```text
本札记所读章节未给出 MXP5 年更替率、临时工转正率或流动成本。未细读的第 4 章 ch08#L467-L478 转引 NELP 的加州部分设施年更替率估计，可高达 200%
```

### P1-02 把插秧抵制的跨村招聘与引入泰国工人合并

Scott ch41 L25 区分六户宣布安排外村劳力、三户撤回及其余三户继续安排，只具体指出哈吉·沙利姆经穆达农业发展局引入一队泰国工人。L25 的时距是两个多星期。

[cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:26>)

**Target**

```text
约两周后，6 名大农场主扬言雇外村人并经穆达农业发展局引入泰国插秧工，抵制随即瓦解（`ch41#L13-L24`）。
```

**Replacement**

```text
两个多星期后，6 名大农场主宣布安排外村工人，抵制随之瓦解。3 户取消安排，其余 3 户照办，其中哈吉·沙利姆经穆达农业发展局引入一队泰国工人（`ch41#L13-L25`）。
```

[cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:41](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:41>)

**Target**

```text
1977 年妇女插秧抵制在两周内瓦解。
```

**Replacement**

```text
据斯科特记录，1977 年塞达卡妇女插秧抵制在两个多星期后瓦解。
```

[cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:56](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1970s-sedaka-combine-harvester-sabotage.md:56>)

**Target**

```text
唯一曾挡住机器三季的村庄（中译“帕玛当·布鲁赫”）无地者比例高，至 1978 年仍告失败（`ch40`/`ch41`）。
```

**Replacement**

```text
据斯科特访问的一名小佃农，帕玛当·布鲁赫村穷人曾阻止联合收割机三个种植季，直到 1978 年。斯科特推测当地无地者及小土地所有者比例较高（`ch41#L35-L38`）。
```

### P1-03 把作者从被捕样本提出的推断升格为证明

Horn ch06 L828–837 将 182 人限定为 1789 年夏因毁机被捕的样本，以 “suggest” 将职业构成连接到革命动员。

[historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:33](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-horn-2006-threat-from-below-and-machine-breaking-1789.md:33>)

**Target**

```text
证明毁机已汇入普遍革命动员
```

**Replacement**

```text
霍恩据此推测毁机是当地革命动员的一部分
```

[reading-notes/RN-horn-2006-path-not-taken.md:69](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-horn-2006-path-not-taken.md:69>)

**Target**

```text
另有 **16 名士兵（占 9%）**参与毁机
```

**Replacement**

```text
被捕者另有 **16 名士兵（占 182 人约 9%）**
```

### P1-04 把分工工序的相加时数写成十人共同完成的历时

巴贝奇第 19 章 §236，ch04 L461–482，7.6892 位于各工序计时的合计行。§238 的 3.75 措辞与 46.14 ÷ 12.8732 ≈ 3.58 已分别列出。

[cards/theories/THE-babbage-principle.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-babbage-principle.md:25>)

**Target**

```text
每磅 5,546 枚别针由 4 男、4 女、2 童共 10 人耗时 7.6892 小时完成
```

**Replacement**

```text
每磅 5,546 枚别针的工序由 4 男、4 女、2 童分担，各工序工时合计 7.6892 小时
```

[cards/theories/THE-babbage-principle.md:56](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-babbage-principle.md:56>)

**Target**

```text
10 人、7 工序、7.6892 小时
```

**Replacement**

```text
10 人分担 7 道工序，各工序工时合计 7.6892 小时
```

### P1-05 阿西莫格鲁的任务份额缺权重，机器人暴露缺劳动者分母

《Robots and Jobs》本地 ch00 L145–160、ch01 L169–172 使用每千名劳动者为暴露单位。2024 年 AI 宏观档案 L29–39 的 4.6% 是按工资账单加权的美国劳动任务份额。

[cards/theories/THE-task-displacement-and-reinstatement.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-task-displacement-and-reinstatement.md:26>)

**Target**

```text
每千人增加 1 台机器人
```

**Replacement**

```text
每千名劳动者增加 1 台工业机器人
```

[cards/theories/THE-task-displacement-and-reinstatement.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-task-displacement-and-reinstatement.md:55>)

**Target**

```text
局部：每千人 +1 台机器人
```

**Replacement**

```text
局部：每千名劳动者 +1 台工业机器人
```

[cards/theories/THE-task-displacement-and-reinstatement.md:28](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-task-displacement-and-reinstatement.md:28>)

**Target**

```text
可盈利实施任务约 4.6%
```

**Replacement**

```text
十年内具成本效益的 AI 暴露任务约占美国劳动任务的 4.6%（按工资账单加权）
```

### P1-06 把第 10 条的纠正措施写成一律修改或停用

第 10(3) 条（官方文本库内档案 L250）以识别出工作场所歧视的高风险或发现个别决定已侵害权利为前提，要求采取必要措施，并在适当时修改或停用。第 13(3) 条 L283 将专业协助费用限于合比例支出。

[cards/policies/POL-2024-eu-platform-work-directive.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:27>)

**Target**

```text
发现风险时须修改或停用系统
```

**Replacement**

```text
发现工作场所歧视的高风险或个别决定侵害权利时，平台须采取必要措施，适当时修改或停用系统
```

[cards/policies/POL-2024-eu-platform-work-directive.md:60](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:60>)

**Target**

```text
逾 250 雇员平台负担专家费用
```

**Replacement**

```text
在相关成员国雇员逾 250 人的平台承担合比例的专家费用
```

### P1-07 把西里西亚起义结束日延长至马克思文章刊日

马克思档案导读 L18 把事件定为 1844-06-04 至 06-06。8 月 10 日为论战文章第二期刊出日期（档案 L7–8），可在话语史中保留。

[cards/cases/CAS-1844-silesian-weavers-uprising.md:10](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-1844-silesian-weavers-uprising.md:10>)

**Target**

```text
end_ns: "1844-08-10"
```

**Replacement**

```text
end_ns: "1844-06-06"
```

#### 复查时仍可复现的缺陷

### P1-08 将 1828 年袜业工艺与 1834 年圆机改良并作一次技术演进

Horn ch11 L98–109 先写三名工人共同开发降低袜品成本的工艺，1828 年展出，翌年获专利。1834 年 Delarothière 才推出改良的自动化 Brunel 圆机。ch11 L140–144 的三分之一指全国生产份额。

[historiography/claims/CLM-horn-2006-chaptal-institutions-and-troyes-niche-path.md:32](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-horn-2006-chaptal-institutions-and-troyes-niche-path.md:32>)

**Target**

```text
夜校出身的工人技师 Joseph-August Delarothière（1828/1834 改良圆机）
```

**Replacement**

```text
夜校出身的工人技师 Joseph-August Delarothière（与两名工人合作的低成本制袜工艺于 1828 年展出、1829 年获专利，1834 年另改良 Brunel 圆机）
```

[reading-notes/RN-horn-2006-path-not-taken.md:72](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-horn-2006-path-not-taken.md:72>)

**Target**

```text
特鲁瓦拥 **1,500 台**水力为主动力机（占全国 **1/3**）
```

**Replacement**

```text
特鲁瓦有 **1,500 台**以水力为主的动力织机，针织产出占全国 **1/3**
```

### P1-09 将第 7 条数据处理禁令缩写为采集禁令

欧盟官方条文库内档案 L181–195 的第 7(1) 条按类别禁止处理或收集等行为，第 7(2) 条从招聘或遴选程序开始适用。第 9(1)(b)(iii) 条 L214–221 要求披露主要参数和相对重要性。

[cards/policies/POL-2024-eu-platform-work-directive.md:55](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:55>)

**Target**

```text
| 事前禁止采集 | 第 7 条 | 六项数据禁区，自招聘起适用 |
```

**Replacement**

```text
| 数据处理限制 | 第 7 条 | 六项数据禁区，自招聘或遴选程序开始适用 |
```

[cards/policies/POL-2024-eu-platform-work-directive.md:26](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:26>)

**Target**

```text
第 9 条要求披露系统参数及权重
```

**Replacement**

```text
第 9 条要求披露自动化决策系统考虑的数据类别、主要参数及参数的相对重要性
```

[cards/policies/POL-2024-eu-platform-work-directive.md:57](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-2024-eu-platform-work-directive.md:57>)

**Target**

```text
参数与权重披露；含评分的数据可携
```

**Replacement**

```text
披露自动化决策的主要参数及相对重要性；含评分和评论的数据可携
```

### P1-10 特鲁瓦案例的长期宏观增长被写成单一制度路径的净效果

Horn ch03 L109–127 报告法国人均增长与英法比较，并讨论起点与多重约束。ch11 L79–95 写到特鲁瓦在复辟后才得到系统制度支持。两段没有识别由沙普塔尔制度带来的全国人均增长净效应。

[historiography/claims/CLM-horn-2006-chaptal-institutions-and-troyes-niche-path.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-horn-2006-chaptal-institutions-and-troyes-niche-path.md:25>)

**Target**

```text
，使法国在 1815–1914 年间实现了与英国大致相当的人均产出长期增速（年均 1.4%）
```

**Replacement**

```text
。霍恩另指出，1815 年至第一次世界大战前法国人均经济增长年均 1.4%，实物人均产出的增长与英国大致相当
```


## P2

### P2-01 Foxglove 发文日期写成峰会和裁定日期

Foxglove 库内档案 L21–23 明列 5 月 15 日发文报道两周前的峰会，6 月 6 日发文转述此前周五的裁定。9 月 20 日是按 9 月 23 日文章回推，相应来源为当事方组织报道。

[cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:25>)

**Target**

```text
2023-05-15 逾 150 名来自多平台的审核员决议组建非洲首个内容审核员工会
```

**Replacement**

```text
2023-05-15 的日志报道，约两周前逾 150 名来自多平台的审核员开会，并决议组建非洲首个内容审核员工会
```

[cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:25>)

**Target**

```text
2023-06-06 法官 Byram Ongaya 的中间裁定被转述为认定 Facebook 为“真正雇主”
```

**Replacement**

```text
Foxglove 于 2023-06-06 转述法官 Byram Ongaya 此前周五的中间裁定，称该裁定认定 Facebook 为“真正雇主”
```

### P2-02 Delfanti 有四处引文超出所标起止行

ch06 引文起于 L937、止于 L942 的 were introduced。ch07 监控引文起于 L559，止于 L562。ch09 的 Workers 原在 L178 末。

[reading-notes/RN-delfanti-2021-the-warehouse.md:61](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-delfanti-2021-the-warehouse.md:61>)

**Target**

```text
> “Because Kiva robots are used to speed up work, workers find themselves trying to catch up with quotas that may be up to four times higher than in a non-robotized fulfillment center. For instance, pickers have reported increasing their rate from 100 to 400 items per hour after robots were introduced.” `[Ch.2, ch06#L937-L941]`
```

**Replacement**

```text
> “Because Kiva robots are used to speed up work, workers find themselves trying to catch up with quotas that may be up to four times higher than in a non-robotized fulfillment center. For instance, pickers have reported increasing their rate from 100 to 400 items per hour after robots were introduced.” `[Ch.2, ch06#L937-L942]`
```

[historiography/claims/CLM-delfanti-2021-augmented-despotism-and-chaotic-storage.md:56](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-delfanti-2021-augmented-despotism-and-chaotic-storage.md:56>)

**Target**

```text
> “Because Kiva robots are used to speed up work, workers find themselves trying to catch up with quotas that may be up to four times higher than in a non-robotized fulfillment center. For instance, pickers have reported increasing their rate from 100 to 400 items per hour after robots were introduced.” `[Ch.2 Work hard, PDF p. 63, ch06_2_work_hard.md#L937-L941]`
```

**Replacement**

```text
> “Because Kiva robots are used to speed up work, workers find themselves trying to catch up with quotas that may be up to four times higher than in a non-robotized fulfillment center. For instance, pickers have reported increasing their rate from 100 to 400 items per hour after robots were introduced.” `[Ch.2 Work hard, PDF p. 63, ch06_2_work_hard.md#L937-L942]`
```

[reading-notes/RN-delfanti-2021-the-warehouse.md:65](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-delfanti-2021-the-warehouse.md:65>)

**Target**

```text
> “Hundreds of ubiquitous security cameras record footage from the entire building, and supervisors and spies are tasked with spotting collective organizing and union activity.” `[Ch.3, ch07#L560-L562]`
```

**Replacement**

```text
> “Hundreds of ubiquitous security cameras record footage from the entire building, and supervisors and spies are tasked with spotting collective organizing and union activity.” `[Ch.3, ch07#L559-L562]`
```

[historiography/claims/CLM-delfanti-2021-augmented-despotism-and-chaotic-storage.md:60](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-delfanti-2021-augmented-despotism-and-chaotic-storage.md:60>)

**Target**

```text
> “Workers will remain because they are cheaper and easier to control and discard than robots. What Amazon is dreaming of are new ways to squeeze value out of them. To treat them like robots.” `[Ch.5 Reimagine now, PDF p. 127, ch09_5_reimagine_now.md#L179-L181]`
```

**Replacement**

```text
> “Workers will remain because they are cheaper and easier to control and discard than robots. What Amazon is dreaming of are new ways to squeeze value out of them. To treat them like robots.” `[Ch.5 Reimagine now, PDF p. 127, ch09_5_reimagine_now.md#L178-L181]`
```

### P2-03 指针把 Joerges 对摩西意图信源的判断泛化

Joerges 1999 库内摘录 L39 的限定是 “As far as I can judge”，对象是 Moses’ intention 的信源。文章发表于同行评议期刊，档案为公开摘录并自标 B 级。可明确区分档案读取范围与文献类型。

[cards/theories/THE-social-shaping-of-technology.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/theories/THE-social-shaping-of-technology.md:27>)

**Target**

```text
Joerges 判定该故事为反事实，并认为不存在更早的同期来源。
```

**Replacement**

```text
Joerges 判定这个故事为反事实，并表示据其所知，两次谈话之外未发现可证明摩西意图的其他来源，尤其是更早的来源。
```

### P2-04 感知机仿真试验丢失作者的保留措辞

Pasquinelli ch16 L60 使用 apparently。L62–96 支持 1960 年完工及书内 400/512/4096 的各处记载。主张卡的语境段已指出参数张力，札记也应保留这层区别。

[reading-notes/RN-pasquinelli-2023-eye-of-the-master.md:129](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-pasquinelli-2023-eye-of-the-master.md:129>)

**Target**

```text
五十次试验后区分卡片左右标记
```

**Replacement**

```text
据书中转引，似乎在五十次试验后能区分卡片左右标记
```

[reading-notes/RN-pasquinelli-2023-eye-of-the-master.md:129](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-pasquinelli-2023-eye-of-the-master.md:129>)

**Target**

```text
可训练参数 512×8=4096
```

**Replacement**

```text
书中把可训练电位器计作 512×8=4096，又称每个简单感知机有 400 参数，二者口径待据原始手册核验
```

### P2-05 Jarrige 的引文把法文嵌套引号和句末标点改写

Jarrige ch13 L192–197、L212、L219，ch24 L113，ch25 L61。恢复内层法文引号与原有句号，连排 EPUB 拆行的世纪写法。

[reading-notes/RN-jarrige-2016-technocritiques.md:45](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-jarrige-2016-technocritiques.md:45>)

**Target**

```text
> « Contrairement à l’image courante, l’industrialisation du XIXe siècle n’est pas un chemin linéaire et nécessaire mais s’apparente plutôt à “un arbre à plusieurs branches” (*branching tree*) : plusieurs solutions s’offrent aux acteurs en matière de technologie et d’organisation du travail. ... Plutôt que le refus d’un progrès abstrait et inéluctable, les oppositions populaires peuvent être interprétées comme des tentatives pour négocier ces transformations en préservant les modes de vie et les qualifications établies, en défendant des technologies flexibles et souples contre les nouvelles machines de la grande industrie. » `[Ch. 2, ch13#L192-L203]`
```

**Replacement**

```text
> « Contrairement à l’image courante, l’industrialisation du XIXe siècle n’est pas un chemin linéaire et nécessaire mais s’apparente plutôt à « un arbre à plusieurs branches » (*branching tree*) : plusieurs solutions s’offrent aux acteurs en matière de technologie et d’organisation du travail. ... Plutôt que le refus d’un progrès abstrait et inéluctable, les oppositions populaires peuvent être interprétées comme des tentatives pour négocier ces transformations en préservant les modes de vie et les qualifications établies, en défendant des technologies flexibles et souples contre les nouvelles machines de la grande industrie. » `[Ch. 2, ch13#L192-L203]`
```

[reading-notes/RN-jarrige-2016-technocritiques.md:47](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-jarrige-2016-technocritiques.md:47>)

**Target**

```text
> « À l’encontre des discours des modernisateurs gommant et simplifiant la complexité des pratiques artisanales pour imposer leurs mécaniques, la main-d’œuvre défend la richesse de ses “savoirs gestuels” et de ses cultures sensorielles. ... Surtout, la mécanique est jugée impraticable car elle évacue le corps, considéré comme le principal outil du métier. ... “dans les pétrins mécaniques, tout est davantage subordonné au hasard ou au temps, l’ouvrier perd ainsi ce tact pour juger la qualité du pain que peut seul donner le maniement et le travail journalier”. » `[Ch. 2, ch13#L212-L219]`
```

**Replacement**

```text
> « À l’encontre des discours des modernisateurs gommant et simplifiant la complexité des pratiques artisanales pour imposer leurs mécaniques, la main-d’œuvre défend la richesse de ses « savoirs gestuels » et de ses cultures sensorielles. ... Surtout, la mécanique est jugée impraticable car elle évacue le corps, considéré comme le principal outil du métier. ... « dans les pétrins mécaniques, tout est davantage subordonné au hasard ou au temps, l’ouvrier perd ainsi ce tact pour juger la qualité du pain que peut seul donner le maniement et le travail journalier ». » `[Ch. 2, ch13#L212-L219]`
```

[historiography/claims/CLM-jarrige-2016-artisanal-sensory-knowledge-and-branching-paths.md:43](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-jarrige-2016-artisanal-sensory-knowledge-and-branching-paths.md:43>)

**Target**

```text
> « À l’encontre des discours des modernisateurs gommant et simplifiant la complexité des pratiques artisanales pour imposer leurs mécaniques, la main-d’œuvre défend la richesse de ses “savoirs gestuels” et de ses cultures sensorielles. ... Surtout, la mécanique est jugée impraticable car elle évacue le corps, considéré comme le principal outil du métier. » `[Ch. 2, ch13#L212, #L217]`
```

**Replacement**

```text
> « À l’encontre des discours des modernisateurs gommant et simplifiant la complexité des pratiques artisanales pour imposer leurs mécaniques, la main-d’œuvre défend la richesse de ses « savoirs gestuels » et de ses cultures sensorielles. ... Surtout, la mécanique est jugée impraticable car elle évacue le corps, considéré comme le principal outil du métier. » `[Ch. 2, ch13#L212, #L217]`
```

[reading-notes/RN-jarrige-2016-technocritiques.md:53](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-jarrige-2016-technocritiques.md:53>)

**Target**

```text
> « Loin de contester les nouvelles vagues technologiques en cours, ou même de les modeler et de les façonner, les logiques participatives apparaissent de plus en plus nettement comme des “outils d’ingénierie de l’acceptation du public”. Comme l’a montré notamment le sociologue anglais Bryan Wynne à partir des controverses accompagnant le développement des biotechnologies, le dialogue et le débat sont le nouveau visage de l’aliénation du public. » `[Ch. 12, ch24#L113-L114]`
```

**Replacement**

```text
> « Loin de contester les nouvelles vagues technologiques en cours, ou même de les modeler et de les façonner, les logiques participatives apparaissent de plus en plus nettement comme des « outils d’ingénierie de l’acceptation du public ». Comme l’a montré notamment le sociologue anglais Bryan Wynne à partir des controverses accompagnant le développement des biotechnologies, le dialogue et le débat sont le nouveau visage de l’aliénation du public. » `[Ch. 12, ch24#L113]`
```

[historiography/claims/CLM-jarrige-2016-governing-critique-and-technological-fatalism.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-jarrige-2016-governing-critique-and-technological-fatalism.md:41>)

**Target**

```text
> « Loin de contester les nouvelles vagues technologiques en cours, ou même de les modeler et de les façonner, les logiques participatives apparaissent de plus en plus nettement comme des “outils d’ingénierie de l’acceptation du public”. Comme l’a montré notamment le sociologue anglais Bryan Wynne à partir des controverses accompagnant le développement des biotechnologies, le dialogue et le débat sont le nouveau visage de l’aliénation du public. » `[Ch. 12, ch24#L113-L114]`
```

**Replacement**

```text
> « Loin de contester les nouvelles vagues technologiques en cours, ou même de les modeler et de les façonner, les logiques participatives apparaissent de plus en plus nettement comme des « outils d’ingénierie de l’acceptation du public ». Comme l’a montré notamment le sociologue anglais Bryan Wynne à partir des controverses accompagnant le développement des biotechnologies, le dialogue et le débat sont le nouveau visage de l’aliénation du public. » `[Ch. 12, ch24#L113]`
```

[reading-notes/RN-jarrige-2016-technocritiques.md:59](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-jarrige-2016-technocritiques.md:59>)

**Target**

```text
> « Ce défi pourra peut-être être relevé car, contrairement à ce qu’on croit souvent, il est toujours possible de “désinventer”. L’histoire des techniques et de leurs usages montre en effet combien les techniques sont souvent “désinventées”, c’est-à-dire abandonnées et reléguées dans l’oubli. ... même les avions supersoniques, les produits miracles comme l’amiante, le DDT ou les CFC ont été finalement proscrits. » `[Conclusion, ch25#L61]`
```

**Replacement**

```text
> « Ce défi pourra peut-être être relevé car, contrairement à ce qu’on croit souvent, il est toujours possible de « désinventer ». L’histoire des techniques et de leurs usages montre en effet combien les techniques sont souvent « désinventées », c’est-à-dire abandonnées et reléguées dans l’oubli. ... même les avions supersoniques, les produits miracles comme l’amiante, le DDT ou les CFC ont été finalement proscrits. » `[Conclusion, ch25#L61]`
```

### P2-06 Rule 的地方贡献数在句中贴到请愿签名上

Rule 第 11 章 ch21 L778–782 指 70 个外省地方参与筹款。32,735 是全国请愿签名总数，约半来自伦敦以外。下院档案 L64 的 300,000 是 Moore 1814 年另报的护法请愿数字。

[cards/policies/POL-1814-statute-of-artificers-repeal.md:25](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-1814-statute-of-artificers-repeal.md:25>)

**Target**

```text
John Rule 记联合工匠委员会（伦敦 62 业、外省 70 地）征得 32,735 个签名
```

**Replacement**

```text
John Rule 记伦敦有 62 个行业参与，外省有 70 地捐助筹款；全国请愿共征得 32,735 个签名，约半数来自伦敦以外
```

#### 复查时仍可复现的缺陷

### P2-07 将平台与外包商之间的价差直接写成最低档采购的证据

TIME 库内档案 L29–33 中，12.50 美元是含多项成本的项目小时价，1.32–2 美元是部分工种计税后实得。工资材料支持岗位分层，合同价差不能识别采购顺位或替代的反事实。

[cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:33](<C:/Users/lsaax/.t3/projects/luddite/cards/cases/CAS-2022-2024-nairobi-ai-data-labor-and-moderation.md:33>)

**Target**

```text
12.50 美元公司间价与 1.32–2 美元实得之差，显示任务切分后按最低档劳动力采购的成本逻辑；两者口径不同不可直接相除为剥削率
```

**Replacement**

```text
标注员与质检员的报酬区间显示项目内岗位分层；12.50 美元公司间价包含多项成本，与 1.32–2 美元实得使用不同口径
```


## 首轮及补审均无 P0/P1 缺陷的文件

- `cards/policies/POL-1814-statute-of-artificers-repeal.md` 无 P0/P1 缺陷。
- `cards/theories/THE-social-shaping-of-technology.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-delfanti-2021-augmented-despotism-and-chaotic-storage.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-jarrige-2016-artisanal-sensory-knowledge-and-branching-paths.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-jarrige-2016-governing-critique-and-technological-fatalism.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-pasquinelli-2023-babbage-mental-labor-and-algorithm.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-pasquinelli-2023-perceptron-and-automation-of-collective-labor.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-wajcman-2004-cyberfeminism-vs-materialist-labor.md` 无 P0/P1 缺陷。
- `historiography/claims/CLM-wajcman-2004-mutual-shaping-gender-and-technology.md` 无 P0/P1 缺陷。
- `reading-notes/RN-jarrige-2016-technocritiques.md` 无 P0/P1 缺陷。
- `reading-notes/RN-pasquinelli-2023-eye-of-the-master.md` 无 P0/P1 缺陷。
- `reading-notes/RN-wajcman-2004-technofeminism.md` 无 P0/P1 缺陷。
