# AUD-003 · Wave 8–9 异源交叉审计

| 严重级别 | 缺陷数 | 涉及文件数 | 替换片段数 |
| :--- | ---: | ---: | ---: |
| P0 | 5 | 13 | 18 |
| P1 | 7 | 10 | 23 |
| P2 | 1 | 2 | 3 |
| 合计（文件去重） | 13 | 21 | 44 |

同源错误在多卡传播时按一项缺陷计。所有 Target 按 UTF-8 读取并统一换行后在目标文件中精确唯一匹配。替换不得改动 `B4-01`–`B4-10` 的必留字符串，也不得把 `[T1]` 非空白字符推过 150。本次不审计 `timeline/` 与 `data/DATA-01`。已对上原文、因而不单列的口径包括：9,674 教区的 OLS 0.353–0.389、2SLS 6.361–6.557、一阶段 F 15.9–17.7、弱 IV F 2.3/2.6、13.6% 与 26.1%、广告覆盖约 11%；387 台、1,976/252/19/505/481、Norwich Union 1830-11-22；Denman 原文的受害人身份限制；Calhoun 1820 近 2:1、1833–34 持平、1840 工厂工人超过 2:1；Bonnell 1900 年行会率 28%/16% 与两书区分；钱乘旦后记中的南京出版社与 1985 年答辩；Kuhn 点位编程为 FORSUR 成本的 20%、耗时 1/4，以及 1972 年 2 月 DEA 探针 10 分钟；日本 1972 年开环 90%、空军 1 亿美元；Autor 的 1.7 万亿倍、3.5% GDP、60%→46%、柜员约 55 万；Benanav 表 2.1 端点、机器人密度与两种不同的 74%。词条第 70 行与争鸣表中已写成“基准模型估计自动化贡献为净 TFP 约 +0.30% / +0.304%”的句子不再报。

## P0

### P0-01 哈蒙德夫妇的审判规模被写成“少三分之一”且“只用特别法庭”

`ch19` 注 24 只说这组数字 considerably higher than those usually quoted（举例为 Hammonds, II, 111），因为通常估算漏计主要骚乱郡以外的审判，以及肯特、苏塞克斯、威尔特、汉普、伯克、白金汉、诺福克、埃塞克斯的后期审判。`ch06#L24` 没有“三分之一”，也没有说哈蒙德夫妇只靠特别法庭。

[historiography/claims/CLM-hobsbawm-rude-1969-swing-social-composition-and-repression.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hobsbawm-rude-1969-swing-social-composition-and-repression.md:29>)

**Target**

```text
较哈蒙德夫妇仅靠特别法庭的估算多出约三分之一
```

**Replacement**

```text
高于通常引用的数字（如哈蒙德夫妇第 2 卷第 111 页）。注 24 未给“三分之一”，也未说哈蒙德夫妇只用特别法庭；通常估算漏计主要骚乱郡以外的审判，以及肯特、苏塞克斯、威尔特、汉普、伯克、白金汉、诺福克与埃塞克斯的后期审判
```

[reading-notes/RN-hobsbawm-rude-1969-captain-swing.md:41](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-hobsbawm-rude-1969-captain-swing.md:41>)

**Target**

```text
导致将 1830 年动乱规模低估了约三分之一
```

**Replacement**

```text
使通常引用的 1830 年规模低于后来的全英统计。注 24 只说“低不少”，没有“三分之一”，也没有说他们只使用特别法庭
```

### P0-02 Cross 1957 的“90%”被改接到录放式小批量份额上

`ch15`：Ralph Cross（1957）说当时多数金属加工是直线简单运动，因此满足行业约 90% 需求的数控机床将比较简单；控制厂商估计点位系统占数控销量 80%–90%。同页另有“1971 年约 5,000 台连续轨迹机床中远超 90% 在航空及相关企业”。`ch12#L207` 的 1972 年日本 90% 是开环步进设计。`ch12#L145` 里 Diebold 对录放式适合小批量厂是定性判断。`ch12#L310` 的“成本 20%、时间四分之一”是 Kuhn 的车间点位编程对 FORSUR，不是录放实验；10 分钟是 1972 年 2 月 DEA 探针为车窗调节器制带。

[historiography/claims/CLM-noble-1984-nc-vs-record-playback-road-not-taken.md:32](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-noble-1984-nc-vs-record-playback-road-not-taken.md:32>)

**Target**

```text
契合占金属加工 **90% 以上**的小批量作业
```

**Replacement**

```text
被 Diebold 评为适合小批量厂。Ralph Cross（1957）的约 90% 指直线简单加工所需的较简单数控，点位系统或占数控销量 80%–90%，不是录放式的适用份额
```

[historiography/claims/CLM-noble-1984-nc-vs-record-playback-road-not-taken.md:53](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-noble-1984-nc-vs-record-playback-road-not-taken.md:53>)

**Target**

```text
对于占全行业 90% 的常规与小批量加工
```

**Replacement**

```text
对于 Cross（1957）所说约占行业需求 90% 的直线简单加工（不是录放式的市场份额）
```

[historiography/scholars/SCH-noble-david.md:23](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-noble-david.md:23>)

**Target**

```text
适用于 90% 以上小批量加工的亲技能 R/P 路线
```

**Replacement**

```text
亲技能 R/P 路线（Diebold 称其适合小批量厂；Cross 1957 的约 90% 指较简单的直线加工数控，不是 R/P 份额）
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:45](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:45>)

**Target**

```text
扼杀契合 90% 小批量加工的录放式（R/P，含福特 Kuhn 省 80% 成本案）
```

**Replacement**

```text
扼杀录放式（R/P；Diebold 称其适合小批量厂）。Cross（1957）的 90% 指直线简单加工所需的较简单数控，点位系统或占数控销量 80%–90%。福特 Kuhn 相对 FORSUR 省下约 80% 成本的是车间点位编程，不是录放实验
```

[historiography/debates/DEB-automation-productivity-bandwagon.md:69](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:69>)

**Target**

```text
契合占金属加工 >90% 的小批量作业，GE 1947 精度 0.001 英寸、福特 River Rouge Ralph Kuhn 车间编程成本仅为 FORSUR 的 20%/10 分钟探针录放因 UAW 管辖权遭腰斩
```

**Replacement**

```text
GE 1947 录放精度达 0.001 英寸。Cross（1957）的“90%”指直线简单加工所需的较简单数控，不是录放式覆盖的小批量份额。福特 Kuhn 的车间点位编程成本仅为 FORSUR 的 20%、耗时仅 1/4，后因 UAW 主张编程管辖权被腰斩；1972 年 2 月 DEA 探针录放为车窗调节器制带用了 10 分钟，遭管理层与 FORSUR 工程师封杀
```

### P0-03 1902 年“约 3% 工人”被倒成“97% 作坊/外包工”

`ch07` 注 11：1902 年莫斯科成衣业工人中只有一小部分（about 3 percent）被归为工厂就业。同书 `ch06` 注给出普查：工厂工人 1,823，全部类别合计 53,397。1897 年 6 月 2 日法一般不及不具备机器动力或不足 16 人的铺户。3% 的分母是工人，不是作坊，也不是单指外包工。

[glossary/CONCEPT_GENEALOGY_INDEX.md:76](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:76>)

**Target**

```text
工厂法排斥 97% 莫斯科成衣外包坊
```

**Replacement**

```text
1897 年工厂工时法覆盖不到多数成衣铺；1902 年莫斯科成衣业工人中仅约 3%（1,823/53,397）被归为工厂就业
```

[historiography/debates/DEB-luddism-economic-vs-political.md:47](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-luddism-economic-vs-political.md:47>)

**Target**

```text
工厂法排斥 97% 莫斯科成衣外包坊
```

**Replacement**

```text
1897 年工厂工时法覆盖不到多数成衣铺；1902 年莫斯科成衣业工人中仅约 3%（1,823/53,397）被归为工厂就业
```

[historiography/debates/DEB-luddism-economic-vs-political.md:66](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-luddism-economic-vs-political.md:66>)

**Target**

```text
工厂法将 97% 莫斯科成衣外包坊排除在外
```

**Replacement**

```text
1897 年工厂工时法覆盖不到多数成衣铺，1902 年莫斯科成衣业工人中仅约 3%（1,823/53,397）被归为工厂就业
```

[cards/policies/POL-1799-1800-combination-acts.md:27](<C:/Users/lsaax/.t3/projects/luddite/cards/policies/POL-1799-1800-combination-acts.md:27>)

**Target**

```text
1882–1897 年工厂法既将 97% 莫斯科成衣外包作坊排除在外
```

**Replacement**

```text
1897 年 6 月 2 日工厂工时法既覆盖不到无机器动力或不足 16 人的多数成衣铺（1902 年莫斯科成衣业工人中仅约 3%，即 1,823/53,397，被归为工厂就业）
```

[historiography/scholars/SCH-bonnell-victoria.md:20](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-bonnell-victoria.md:20>)

**Target**

```text
1882–1897 年工厂法将 97% 莫斯科成衣外包工排除在外
```

**Replacement**

```text
1897 年工厂工时法覆盖不到多数不成其为工厂的成衣铺；1902 年莫斯科成衣业全部工人中仅约 3%（1,823/53,397）被归为工厂就业
```

[historiography/claims/CLM-bonnell-1983-artisans-vs-factory-workers-organization.md:22](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-bonnell-1983-artisans-vs-factory-workers-organization.md:22>)

**Target**

```text
如莫斯科成衣业仅约 3% 归为工厂
```

**Replacement**

```text
如 1902 年莫斯科成衣业工人 53,397 人中仅 1,823 人（约 3%）被归为工厂就业
```

### P0-04 模型归因的 +0.304% 再次被写成全美净 TFP 本身

AUD-002 已把基准模型的 36 年净 TFP 增益 +0.304% 与观测 TFP（注 32 约 30%，Table 1 对照 35%）拆开。争鸣表第 39 行与词条第 70 行仍保持该拆分。新增综合段与两张实体卡把“仅 +0.30%”放回净 TFP 本身。下列替换保留 +0.304%、萨尔特舍巴登、1958–1967、赔偿案件与 92.3%，也不引入 `36 年净 TFP 仅` 或“盐湖巴登”。

[historiography/debates/DEB-automation-productivity-bandwagon.md:66](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-automation-productivity-bandwagon.md:66>)

**Target**

```text
令 36 年间自动化对全美净 TFP（仅 **+0.30%**）与总消费（+0.46%）贡献趋近于零
```

**Replacement**

```text
令基准模型归因于自动化的 36 年净 TFP 增益仅为 +0.304%、总消费增益仅为 +0.46%（同期美国 TFP 观测值约为 30%–35%，不是 +0.30%）
```

[cards/concepts/CON-deskilling-labor-process.md:34](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:34>)

**Target**

```text
使 36 年净 TFP 仅 +0.30%
```

**Replacement**

```text
使基准模型归因于自动化的 36 年净 TFP 增益仅为 +0.304%
```

[cards/concepts/CON-deskilling-labor-process.md:68](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-deskilling-labor-process.md:68>)

**Target**

```text
净 TFP 仅 +0.304%
```

**Replacement**

```text
基准模型净 TFP 增益仅 +0.304%
```

[cards/concepts/CON-technological-determinism.md:65](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-technological-determinism.md:65>)

**Target**

```text
净 TFP 仅 +0.30%
```

**Replacement**

```text
基准模型归因于自动化的净 TFP 增益仅约 +0.304%
```

### P0-05 Frey 的 12,000 驻军被接到 1830 年斯温暴动上

`ch04`：twelve thousand troops 针对 1811–16 年机器骚动，并与威灵顿 1808 年半岛军比较。同句没有斯温。斯温的兵力不要借用这个数。

[historiography/scholars/SCH-frey-carl.md:20](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-frey-carl.md:20>)

**Target**

```text
调兵 12,000 人镇压 1811–1816 卢德运动与 1830 斯温暴动
```

**Replacement**

```text
调兵 12,000 人镇压 1811–1816 年卢德机器骚动（Frey 以此对比威灵顿 1808 年半岛军；此数不覆盖 1830 年斯温）
```

## P1

### P1-01 9,674 教区的主回归被写成面板

主回归的观测单位是教区截面。教区×十年面板只用于重土占比的事前趋势。样本含英格兰与威尔士。区域固定效应是英格兰四个农业区加威尔士，见 P2-01。

[historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:29>)

**Target**

```text
9,674 个教区的新建微观面板数据
```

**Replacement**

```text
9,674 个教区的截面样本（主回归以教区为观测；教区×十年面板只用于重土占比的事前趋势）
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:78](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:78>)

**Target**

```text
英格兰与威尔士 9,674 教区面板
```

**Replacement**

```text
英格兰与威尔士 9,674 教区截面（主回归以教区为观测；教区×十年面板只用于事前趋势）
```

[historiography/scholars/SCH-caprettini-bruno.md:13](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-caprettini-bruno.md:13>)

**Target**

```text
英格兰9,674个教区面板
```

**Replacement**

```text
英格兰与威尔士9,674教区截面
```

替换后该 `[T1]` 非空白字符为 131。

[historiography/debates/DEB-rural-vs-industrial-luddism.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:42>)

**Target**

```text
建构英格兰与威尔士 9,674 教区面板
```

**Replacement**

```text
建构英格兰与威尔士 9,674 教区截面（主回归以教区为观测；教区×十年面板只用于事前趋势）
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:62](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:62>)

**Target**

```text
在 9,674 个英格兰与威尔士教区面板中
```

**Replacement**

```text
在 9,674 个英格兰与威尔士教区截面中（主回归以教区为观测；教区×十年面板只用于事前趋势）
```

### P1-02 劳动份额渠道被写成已经识别的结果

`ch05` 把分配效应写成对文献的解释：脱粒机节省劳动，地主利润上升，劳动所得份额下降。文中没有估计教区劳动收入份额。2SLS 识别的是重土占比到骚乱次数。近工业城镇“系数约为远离组的三分之一”仍是作者的 OLS 分组结果，不要改掉。

[historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:29](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:29>)

**Target**

```text
可通过压低劳动收入份额直接引爆大规模暴力抗争
```

**Replacement**

```text
被作者解释为省力技术提高地主利润、降低劳动所得份额后可能激化抗争；正文并未估计教区劳动收入份额
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:78](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:78>)

**Target**

```text
正向生产率省力技术冲击压低劳动份额直引暴动
```

**Replacement**

```text
作者将正向省力技术冲击解释为可能降低劳动所得份额并伴随暴动；该文未估计教区劳动份额
```

[historiography/scholars/SCH-caprettini-bruno.md:19](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-caprettini-bruno.md:19>)

**Target**

```text
正向生产率省力技术冲击可通过压低劳动收入份额直引大规模社会动荡
```

**Replacement**

```text
作者将正向省力技术冲击解释为可能降低劳动所得份额并伴随社会动荡；该文未估计教区劳动份额
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:42](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:42>)

**Target**

```text
正向生产率省力技术通过压低劳动份额直引暴动
```

**Replacement**

```text
作者将正向省力技术解释为可能降低劳动所得份额并伴随暴动；该文未估计教区劳动份额
```

### P1-03 “全程零致死”拿掉了 Denman 的受害人范围

`ch16#L103-L105`：全过程中没有农场主、地主、监督官、牧师或治安人员（含 specials）丧生。同章写了殴打与拉夫。论断卡的证据条已保住这个范围，命题句和下游摘要没有。南部脱粒机退场近二十年、直至 1850 年代，与 `ch21` 相符，不要删。

[historiography/claims/CLM-hobsbawm-rude-1969-swing-pattern-and-rural-machine-breaking.md:19](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-hobsbawm-rude-1969-swing-pattern-and-rural-machine-breaking.md:19>)

**Target**

```text
高度克制（全程零致死）
```

**Replacement**

```text
高度克制（Denman：无农场主、地主、牧师、监督官或治安人员丧生，并非没有任何人身伤害）
```

[glossary/CONCEPT_GENEALOGY_INDEX.md:78](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:78>)

**Target**

```text
呈白昼盛装仪典与全程零致死
```

**Replacement**

```text
呈白昼盛装仪典，且无农场主、地主、牧师、济贫监督官或治安人员丧生
```

[historiography/scholars/SCH-hobsbawm-eric.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-hobsbawm-eric.md:25>)

**Target**

```text
强征扩散与全程零致死为核心
```

**Replacement**

```text
强征扩散为核心，且无农场主、地主、牧师、监督官或治安人员丧生
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:41>)

**Target**

```text
强征扩散与全程零致死为核心（纵火边缘反相，“Captain Swing”系城市新闻建构）
```

**Replacement**

```text
强征扩散为核心，且无农场主、地主、牧师、监督官或治安人员丧生（纵火边缘反相，“Captain Swing”系城市新闻建构）
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:61](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:61>)

**Target**

```text
强征扩散与全程零致死为核心（纵火边缘反相，“Captain Swing”系城市报刊建构
```

**Replacement**

```text
强征扩散为核心，且无农场主、地主、牧师、监督官或治安人员丧生（纵火边缘反相，“Captain Swing”系城市报刊建构
```

[cards/concepts/CON-machine-breaking.md:34](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-machine-breaking.md:34>)

**Target**

```text
白昼盛装仪典且全程零致死
```

**Replacement**

```text
白昼盛装仪典，且无农场主、地主、牧师、监督官或治安人员丧生
```

### P1-04 15%–20% 的麦价跌幅被写成每次秋收的通例

附录里 15%–20%、3–4 周是 1820–1823 年 12 个沿海地区的举例。支撑“用机抢卖”的序列是 1827–1830 年从高点到秋收后稳定不足 6 周，1831–1834 年则超过 9 周。后果论断卡已写清 1820–1823，不要改那一句。

[glossary/CONCEPT_GENEALOGY_INDEX.md:78](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:78>)

**Target**

```text
秋收 3–4 周麦价暴跌 15%–20%
```

**Replacement**

```text
1820–1823 年 12 个沿海地区的小麦在秋收后约 3–4 周内下跌 15%–20%（附录举例，不是 1827–1834 的一般序列）
```

[historiography/scholars/SCH-hobsbawm-eric.md:25](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-hobsbawm-eric.md:25>)

**Target**

```text
秋收 3–4 周麦价暴跌 15%–20%
```

**Replacement**

```text
1820–1823 年 12 个沿海地区的小麦在秋收后约 3–4 周内下跌 15%–20%（附录举例，不是 1827–1834 的一般序列）
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:41](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:41>)

**Target**

```text
附录 IV 破解“卢德国王真名实为斯温”悖论——秋收 3–4 周麦价暴跌 15%–20%
```

**Replacement**

```text
附录 IV 破解“卢德国王真名实为斯温”悖论——1820–1823 年 12 个沿海地区的小麦在秋收后约 3–4 周内下跌 15%–20%（举例，不是 1827–1834 的一般序列）
```

[historiography/debates/DEB-rural-vs-industrial-luddism.md:61](<C:/Users/lsaax/.t3/projects/luddite/historiography/debates/DEB-rural-vs-industrial-luddism.md:61>)

**Target**

```text
附录 IV 更破解“卢德国王真名实为斯温”悖论——秋收 3–4 周麦价暴跌 15%–20%
```

**Replacement**

```text
附录 IV 更破解“卢德国王真名实为斯温”悖论——1820–1823 年 12 个沿海地区的小麦在秋收后约 3–4 周内下跌 15%–20%（举例，不是 1827–1834 的一般序列）
```

### P1-05 50 万公民武装的存量年被滑到 1797

Randall：入侵威胁从 1797 年起打破对大规模武装的顾虑；Colley 的约 50 万是 1803 年的存量。`INS-british-army` 已写成“至 1803 年”，这两处没有。

[glossary/CONCEPT_GENEALOGY_INDEX.md:75](<C:/Users/lsaax/.t3/projects/luddite/glossary/CONCEPT_GENEALOGY_INDEX.md:75>)

**Target**

```text
至 1797 后 50 万公民武装军事化
```

**Replacement**

```text
至 1803 年约 50 万公民被武装（1797 年是入侵威胁迫使扩军的起点，不是 50 万的存量年份）
```

[cards/concepts/CON-moral-economy.md:34](<C:/Users/lsaax/.t3/projects/luddite/cards/concepts/CON-moral-economy.md:34>)

**Target**

```text
1797 后 50 万公民武装军事化
```

**Replacement**

```text
1797 年后扩军、至 1803 年约 50 万公民被武装
```

### P1-06 Frey–Berger–Chen 的选举反事实被写成直接决定

`ch19`：若 2012 年后工厂机器人数量不增加，密歇根、宾夕法尼亚、威斯康星本会倒向克林顿；作者写明 counterfactuals must always be taken with a grain of salt。机器人较大衰退以来增加 50% 仍可保留。论断卡已用反事实句式，学者卡没有。

[historiography/scholars/SCH-frey-carl.md:21](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-frey-carl.md:21>)

**Target**

```text
直接决定密歇根、宾夕法尼亚与威斯康星三州在 2016 年大选倒向特朗普
```

**Replacement**

```text
给出反事实：若 2012 年后美国工厂机器人数量不增加，密歇根、宾夕法尼亚与威斯康星本会倒向克林顿；作者要求对反事实保持保留
```

### P1-07 诺布尔的两段解职被并成 1984 年因本书同时发生

本地《Forces of Production》正文没有这段履历。把 MIT 与史密森尼学会写成初版当年、且都因为这本书，超出可核文本。

[historiography/scholars/SCH-noble-david.md:17](<C:/Users/lsaax/.t3/projects/luddite/historiography/scholars/SCH-noble-david.md:17>)

**Target**

```text
1984 年初版当年作者即因本书遭 MIT 及史密森尼学会解雇。
```

**Replacement**

```text
本书正文未记载作者任职与解职，不可写成 1984 年初版当年因本书同时被 MIT 与史密森尼学会解雇。
```

## P2

### P2-01 “5 大农业区域”抹平了威尔士

`ch03` 注 9：固定效应是 four regions of England plus Wales，区域按 Caird（1852）的农作相似性划分。组数是 5，其中一组是威尔士。

[historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:34](<C:/Users/lsaax/.t3/projects/luddite/historiography/claims/CLM-caprettini-voth-2020-threshing-machines-and-swing-riots.md:34>)

**Target**

```text
及 5 大农业区域固定效应
```

**Replacement**

```text
及英格兰四农业区加威尔士的区域固定效应
```

[reading-notes/RN-caprettini-voth-2020-rage-against-the-machines.md:32](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-caprettini-voth-2020-rage-against-the-machines.md:32>)

**Target**

```text
及 5 大农业区域固定效应
```

**Replacement**

```text
及英格兰四农业区加威尔士的区域固定效应
```

[reading-notes/RN-caprettini-voth-2020-rage-against-the-machines.md:66](<C:/Users/lsaax/.t3/projects/luddite/reading-notes/RN-caprettini-voth-2020-rage-against-the-machines.md:66>)

**Target**

```text
加 5 大农业区域固定效应
```

**Replacement**

```text
并加入英格兰四农业区加威尔士的区域固定效应
```

## B4 金丝雀建议

下列五条供写入 `benchmarks/suites/b4_domain_canaries.jsonl`，`origin` 用 `audit_regression:AUD-003`。本审计不改该文件。新规则不得删除 `B4-09` 已要求的 `+0.304%`、`萨尔特舍巴登`、`1958–1967`，也不得把近工业城镇系数“三分之一”禁掉。

1. 斯温镇压口径：在 `CLM-hobsbawm-rude-1969-swing-social-composition-and-repression` 与 `RN-hobsbawm-rude-1969-captain-swing` 禁止“多出约三分之一”和“仅靠特别法庭”与哈蒙德或 1,976 同窗出现。必须保留“通常引用的数字”更低，以及漏计主要骚乱郡以外审判和后期审判。
2. 莫斯科成衣业：禁止“97%”与“成衣”及“坊/作坊”同窗，除非同段有“工人”“约 3%”“1902”和“1,823”。
3. Caprettini 样本：`9,674` 与“面板”同窗时，同段必须有“截面”或“事前趋势”。禁止“5 大农业区域”作为固定效应名称；应能见到英格兰四区加威尔士。
4. 斯温压缩句：词条 `#29`、`SCH-hobsbawm-eric`、`DEB-rural-vs-industrial-luddism` 中，“15%–20%”必须与“1820”同窗；“全程零致死”禁止单独出现，同段须有农场主、地主、牧师、监督官或治安人员之一。不要禁止“二十年”或“1850”。
5. 诺布尔 90% 与 TFP 回退：`CLM-noble-1984-nc-vs-record-playback-road-not-taken`、`SCH-noble-david`、`DEB-automation-productivity-bandwagon` 中，“90%”若与“录放”或“R/P”及“小批量”同窗，同段必须区分 Cross 的直线简单加工或点位销量。另在争鸣卡禁止 `36\s*年间自动化对全美净\s*TFP（仅`，且该综合段须保留“基准模型”与“+0.304%”。
