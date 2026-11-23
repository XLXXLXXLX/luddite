---
id: WB-parliamentary-statutes-and-policy-archives
retrieved_at: 2026-11-23
scout: web-scout
scope: >
  1812 年破坏织机法案的议会辩论、相关制定法与结社法沿革，以及平台工作算法管理与生成式人工智能的现行官方文本。
status: archived_batch
note: >
  字符数为整个 Markdown 文件的 Unicode 字符数，含 YAML。档案字符数另见下表，按各文件全文计。没有修改卡片、年表、术语表、inbox、talks，也没有修改 sources/WEB_REPOSITORIES.md。
---

# WB-parliamentary-statutes-and-policy-archives

2026-11-23 抓取。写目录只使用 `sources/web-archive/parliament-and-law/` 与本简报。没有修改卡片、争鸣卡、年表、书目或 `sources/WEB_REPOSITORIES.md`。遇到 HTTP 403、429、Cloudflare 或 AWS WAF challenge 的站点没有重试，也没有绕过。

Historic Hansard 的栏锚已从本地 HTML 重写进辩论档案。顶层 `<p class="procedural">` 原先把栏锚收成裸数字（如 `bur 967 thened`）。现作 `bur <a id="column_967"></a>**[col. 967]** thened`。HTML 在词中间插入栏锚时，两截保持分开，印刷连字符也不并回，例如 Ryder 14 日演说里的 `submit-` 与 `ting`。

## 总表

| 文件 | 字节 | 字符数 | 分级 | 状态 |
| --- | ---: | ---: | --- | --- |
| `1812-02-14-hc-frame-breaking-and-nottingham-peace-bills.md` | 44240 | 44035 | S级 | 全文，Historic Hansard |
| `1812-02-17-hc-frame-work-bill.md` | 37673 | 37454 | S级 | 全文，二读 |
| `1812-02-18-hc-frame-work-bill.md` | 14207 | 14048 | S级 | 全文，委员会 |
| `1812-02-18-hc-nottingham-peace-bill.md` | 5697 | 5593 | S级 | 全文，看守法案 |
| `1812-02-20-hc-frame-work-bill.md` | 18508 | 18381 | S级 | 全文，三读 |
| `1812-02-27-hl-frame-work-bill.md` | 37491 | 37329 | S级 | 全文，上院二读 |
| `1812-03-02-hl-protest-frame-work-bill.md` | 4001 | 3955 | S级 | 全文，贵族抗议 |
| `1812-07-secret-committee-hansard-vol23-ocr-window.md` | 20232 | 19502 | S级底本 / 引文降为 C级 | 未校对 OCR 窗口 |
| `1812-52-geo3-c16-frame-breaking-act.md` | 8594 | 8562 | S级法 / 转录未与御用印本核对 | 五条全文 |
| `1817-57-geo3-c126-punishment-destroying-frames.md` | 5243 | 5195 | S级法 / 转录未核对 | 替代死刑法 |
| `1800-39-40-geo3-c106-combination-act-partial.md` | 12203 | 12049 | S级法 / 残篇 | 站点自标不全 |
| `1814-04-27-hc-apprentice-laws.md` | 29034 | 28920 | S级 | 辩论全文，不是制定法 |
| `1824-05-21-hc-combination-laws-resolutions.md` | 7399 | 7358 | S级 | 委员会决议，不是制定法 |
| `1825-06-27-hc-combination-of-workmen-bill.md` | 16367 | 16290 | S级 | 下议院辩论，不是制定法 |
| `1825-07-04-hl-combination-of-workmen-bill.md` | 4860 | 4822 | S级 | 上议院辩论，不是制定法 |
| `2024-eu-directive-2024-2831-chapter-iii-algorithmic-management.md` | 45392 | 45003 | S级 | 英文本 OJ，第 2 条与第 III 章 |
| `ilo-generative-ai-and-jobs-publication-page.md` | 1729 | 1686 | S级目录 | 不是工作论文正文 |
| `nyc-dcwp-automated-employment-decision-tools.md` | 2477 | 2409 | S级机关说明 | 不是地方制定法 |

路径相对于 `C:\Users\lsaax\.t3\projects\luddite\sources\web-archive\parliament-and-law\`。绝对路径即该目录加文件名。

## 未取得

| 目标 | 结果 |
| --- | --- |
| legislation.gov.uk，含 52 Geo. 3 c. 16 的 PDF、1799 年结社法、54 Geo. 3 c. 96、5 Geo. 4 c. 95、6 Geo. 4 c. 129 | HTTP 202，CloudFront，`x-amzn-waf-action: challenge`，空正文。未绕过。 |
| eur-lex.europa.eu 的指令 HTML | 同一类 WAF challenge。正文改从出版物局 CELLAR 取得。 |
| 指令更正 OJ L 2025/90196（CELEX 32024L2831R(01)，2025-02-28）及合并本 `2024L2831/20241111` | 未取得。合并本 URL 曾返回 404。 |
| Historic Hansard 1812 年 6 月、7 月会期索引 | 页面在，日内链接为空。下议院索引从 5 月跳到 11 月。 |
| hansard.parliament.uk 1812-07-14 上院秘密委员会 | HTTP 403。未重试。 |
| 39 Geo. 3 c. 81（1799）全文 | statutes.org.uk 无转录。未从二手叙述还原。 |
| 学徒法 54 Geo. 3 c. 96 的维基共享 PDF | HTTP 429。未再请求。 |
| sagaftra.org 的 AI 资源页与 `AI TVTH.pdf` | HTTP 403。没有把检索摘要写成档案。 |
| amlegal.com 上的纽约市行政法典 | HTTP 403。Legistar 与市规则页本次未打开。 |
| OECD《The impact of AI on the workplace》出版页 | HTTP 403。 |
| leginfo.legislature.ca.gov 的 AB 5 | HTTP 403，Cloudflare challenge。 |
| 加州 DIR 独立承包人 FAQ | 一次 SSL `UNEXPECTED_EOF`，未再试。不要凭记忆写现行劳动法典条号。 |
| ILO Working paper 96 的 PDF | 目录页给出 `https://www.ilo.org/sites/default/files/2024-07/WP96_web.pdf`。PDF 本身没有下载。 |

## 一、1812 年议会争议

四次下议院日期、2 月 18 日的 Nottingham Peace Bill、2 月 27 日上院二读和 3 月 2 日抗议都来自 `api.parliament.uk/historic-hansard`，Open Parliament Licence v3.0。2 月 27 日同一页另有一份抄本在 `sources/web-archive/marxists-org/byron_1812_frame_breaking_bill_speech.md`。本目录保留自己的一份。拜伦文本是 Hansard 报道，不是后来的小册子修订稿。

Sir Francis Burdett 没有在这批 1812 年 2 月下议院档案里发言。2 月 14 日分组少数名单里有 `Burdett, Sir F.`，与 Sheridan、Whitbread 同列。少数 11，多数记为 38。他的发言标题出现在 1825-06-27 结社法档案，那是另一场辩论。

### 2 月 14 日，下议院，HC Deb vol 21 cc807–24

Ryder 把死刑升级直接接在 1788 年法之后。印刷文本把年份印成 `28t of the King, c. 55`，与后来制定法序言里的 28 Geo. 3 是同一部法。他的原句是：breaking of frames was made a minor felony, punishable with transportation for 14 years；That enactment had proved completely insufficient；the offence should now be made capital（[col. 811](C:\Users\lsaax\.t3\projects\luddite\sources\web-archive\parliament-and-law\1812-02-14-hc-frame-breaking-and-nottingham-peace-bills.md) 前后）。他接着说自己并不赞成增加死刑，并点名 Romilly。量刑理由不是犯罪次数，也不是缉捕困难：if the offence were permitted to be perpetrated as it had been, it would threaten serious danger to the state。他引 Hale：where offences grow enormous, frequent, and dangerous to a state … severe punishments, and even death itself, is sometimes necessary。近 1,000 架织机被毁，是他用来套这句的事实。

同篇还记下：11 月 14 日首次得到情报；11 月 14 日至 12 月 9 日向 Nottingham 派出 900 cavalry and 1,000 infantry；12 月 18 日悬赏，自 1776 年以来第一次；织机常被出租，机主有利害不去告发；孤立房屋；约五十人一伙。第二项动议是郡守、sheriff 或五名治安法官可以建立 21 岁以上男性居民的 watch and ward，费用由郡承担。

J. Smith（Nottingham）把首要原因说成贸易衰落，并说 There was no law existing against the destruction of lace frames。镇上约 40,000 人，体面居民分成 detachments of fifties，日夜待命，镇上因此大体保住了秩序。

Henry Martin：During the last month not a single outrage had been committed within that district known as the town and county of the town of Nottingham。他要求先设委员会。

Sheridan：不应 without serious antecedent examination of the necessity of making the offence capital。委员会拖延不必超过 three or four days。

财政大臣（Perceval）：Could a committee open the continent and send the goods as formerly to the foreign European markets? 他看不到调查有什么好处。

Whitbread：希望有一项 standing order，凡含死刑的制定都先经委员会。死刑 so far from its operating as a check upon crimes … had rather increased than diminished them。39th of Elizabeth 关于士兵水手乞讨的法起初是临时法，后来变成永久法。No frames had been broken in that town for the last month。他 not inclined to oppose the first reading，并说自己是第一个把这些骚乱提到议院的人（[col. 823](C:\Users\lsaax\.t3\projects\luddite\sources\web-archive\parliament-and-law\1812-02-14-hc-frame-breaking-and-nottingham-peace-bills.md)）。

### 2 月 17 日二读，2 月 18 日委员会，2 月 20 日三读

Romilly，2 月 17 日：全院同意两点，死刑只在其他刑罚都无效之后才用，以及眼前有必须尽快处理的恶。他认为所提办法 no remedy whatsoever。

2 月 18 日委员会进入对 maliciously breaking the frames, machinery, &c. used in making lace 处死刑的条款（[col. 851](C:\Users\lsaax\.t3\projects\luddite\sources\web-archive\parliament-and-law\1812-02-18-hc-frame-work-bill.md)）。Wynn 问：按条文，把老妇的 lace cushion 扔进火里是否构成死罪。总检察长引用 6 Geo. 3 对毛织与丝绒工场的先例，称没有那种例外。允许被告律师的条款，档案写明 The clause was rejected。Ryder 提议修改序言，以表明法案针对一次特定事态。同日另有较短的 Nottingham Peace Bill，是看守同伴，不是死刑法。

2 月 20 日三读，HC Deb vol 21 cc859–66。Sinclair 把 Bedford 议员（Whitbread）的话引为对照：nothing had been left untried。这句在 Sinclair 名下，不在 Hutchinson 名下。Hutchinson 反对的是：在成为法律之前，先要弄清它能否停止暴行，而他认为不能。

### 2 月 27 日上院，HL Deb vol 21 cc964–79

发言顺序：Liverpool、Byron、Holland、Lord Chancellor、Lauderdale、Harrowby、Grosvenor、Grenville，此后 Lord Chancellor、Grey、Liverpool 等再次发言。档案按议事身份写 Lord Chancellor；本批说明将其标为 Eldon。演说正文没有自报 Eldon 这个姓。

Liverpool：法案分两部分。第二部分强迫织机在其屋内被毁的人向治安法官报告，以促进缉捕；同时认为有必要把罪行定为死刑。他预料反对者会说死刑只会使缉捕更难、定罪更不确定。他的回答是较轻刑罚吓不住的场合，恐怖可以起作用。法案是临时的，日后可以复查。

Byron 的 Hansard 句，栏锚不在句内：When a proposal is made to emancipate or relieve, you hesitate, you deliberate for years, you temporise and tamper with the minds of men; but a death-bill must be passed offhand, without a thought of the consequences。引用这句不必碰到 `bur` / `thened` 的断词。断词在同篇更早：the town and county were bur **[col. 967]** thened。两截合起来是 burthened，本档案没有把它们拼回一个词。

Holland：the apprehension of such a law had already rendered the chances of detection less probable。他把法案收成一句：Whereas it has been found difficult to detect these offenders, we will render that detection still more difficult。Hanging our fellow-subjects was not a proper way of making experiments。他动议二读推迟三周。

Lord Chancellor：两部分应一起看，目的都是阻止犯罪。骚乱起于一种错误看法，以为机械改进损害了他们的利益；事实上改进对他们有利，而他们正在毁掉自己的舒适。缉捕已经很难；第二部分增加缉捕手段，第一部分以死刑的恐怖阻止犯罪。

Lauderdale 同意机械改进最终会增加劳动需求，但把当下困苦大量归于大臣的政策。他要求调查包括 Orders in Council、商业与通货。他举走私罪废除死刑的先例：陪审团不肯定罪。在同样的原则上，这里却在缉捕本已是主要困难时规定死刑。

分组是对「辩论延至星期一」的动议，不是对二读本身的点名：Contents 17，Not-Contents 32，多数 15。法案随即二读，并交付星期一的委员会。Lauderdale 要求传召法官，被否决。

### 3 月 2 日抗议，HL Deb vol 21 cc1084–6

抗议针对进入委员会。法案名称是 An Act for the more exemplary punishment of persons destroying or injuring any stocking or lace frames。理由是支持者自己也把法案说成：对从另一部法抄来的措辞所描述的一切罪行，不分差别地施加死刑，而那部法 in no instance 考虑过没收生命。朋友们也不能说明这些词会使哪些罪成为死罪。署名 LAUDERDALE、ROSSLYN。

### 秘密委员会

Historic Hansard 没有 1812 年 7 月的会期正文。Internet Archive 卷宗 `sim_great-britain-parliament-parliamentary-debates_1812-07-30_23` 的 djvu OCR 留了一个窗口。窗口从 Mr Leycester 报告下议院 Secret Committee on the Disturbed State of Certain Counties 开始，底本页码约在该卷 959 一带，日期按卷首属于 1812 年 7 月。同卷目录还指向约第 1029 页的上院报告（7 月 14 日）。OCR 有断词和假大写。在与页图核对之前，不要把窗口里的句子写进卡片。

### 可交给卡片的命题

- Ryder 在 1812-02-14 把死刑建立在 28 Geo. 3 c. 55 的十四年流放「完全不够」上，并引 Hale。他把「对国家的严重危险」和「缉捕困难」分开，后者被他说成不是本案的根据。
- 镇上的停顿有两个人作证。Henry Martin：过去一个月，Nottingham 的 town and county of the town 内没有一起暴行。Whitbread：那个镇上过去一个月没有织机被毁。Smith 说的是镇上以五十人一班守住了约四万人口的城市，并说毁蕾丝织机当时没有法律。死刑法案针对的是郡里仍在发生的事，以及蕾丝这一支。这可以拿去对现有政策卡里关于时间的判断，但不要把 Martin 的句子安到 Smith 或 Whitbread 头上，也不要把 Whitbread 的句子安到 Martin 头上。
- Sheridan、Wynn、Martin、Whitbread 要求先调查再立新死刑。Perceval 拒绝，理由是委员会不能重开欧洲市场。
- Whitbread 用 39 Eliz. 说明临时死刑法会变成永久法，并要求把「无委员会不得立死刑」写成常规。
- Holland 把法案写成「因为难于缉捕，所以使缉捕更难」，并称仅仅惧怕这样的法律已经降低了缉捕机会。Liverpool、Lord Chancellor、Harrowby 的回答是：死刑的恐怖加上加强缉捕，才能阻止犯罪。
- 3 月 2 日抗议把死刑条款写成从一部本来不以死罪为目的的法里抄来的词。这是制定法措辞之争，要和 Statutes Project 上的 1812 年法对读，不能只用 Hansard。
- 拜伦可引用的是上面那句 temporise / death-bill。不要用小册子异文代替这份 Hansard。

## 二、制定法沿革

### 52 Geo. 3 c. 16

档案是 The Statutes Project 的转录，页末写来源为 Luddite Bicentenary。御用印本 PDF 在 legislation.gov.uk，本次没有取到。括号日期是 [20th March 1812.]。标题写明延续至 1814 年 3 月 1 日。序言称 28 Geo. 3 的规定 ineffectual，并把范围扩到 framework lace。

第 I 条：昼或夜强行进入房屋、店铺或场所，意图割毁框内或机上的 framework-knitted pieces、stockings、lace 或其他货物，或意图破坏织机、工具；或未经所有人同意恶意毁坏这些货物或织机；或破坏为袜业或蕾丝业准备、纺羊毛或棉花的磨坊机器。定罪后 guilty of Felony, and shall suffer Death, as in cases of Felony without Benefit of Clergy。

第 II 条：非所有人的占有人，知悉毁坏后 24 小时内通知 12 英里内的所有人或其已知代理人，并在 48 小时内向附近治安法官宣誓接受讯问，否则为 misdemeanor，可处罚金和监禁。第 III 条是伪证。第 IV 条允许本会期修改或废除。第 V 条：延续至 1814 年 3 月 1 日，no longer。

这是转录，不是与 legislation.gov.uk 核对过的文本。卡片若引用刑罚句，应带上这个限制。

### 1817 年替代法，不是减轻

57 Geo. 3 c. 126，括号日期 [11th July 1817.]，来源 Butterworths, *Statutes of the United Kingdom*, 1817，经 Statutes Project。它点名两部前法：52 Geo. 3 c. 16，以及 54 Geo. 3 c. 42。后者废除了 1812 年法并另作规定。1817 年法第 I 条废除 54 Geo. 3 c. 42，但保留该法对 52 Geo. 3 c. 16 的废除，并保留本法通过前已做的事。第 II 条重订强行进入、毁机、毁货物和毁磨坊机器的罪，结尾仍是 shall suffer death as in cases of felony without benefit of clergy。第 III 条：效力至 1820 年 8 月 1 日。

因此 1817 年法是一部新的临时死刑法。它不是 1812 年文本的原样延期，也不是把死刑改掉。54 Geo. 3 c. 42 本身的条文没有单独归档，只出现在 1817 年法的引称里。

### 结社法

39 & 40 Geo. 3 c. 106（1800-07-29）只有残篇。站点自标 This text is incomplete。第 I 条废除 39 Geo. 3 c. 81，并使工匠之间为提高工资、改变工时、减少工作量、控制雇工或支配行业而订立的协议无效，主人与自己的工匠之间的合同除外。省略号是转录里原有的。第 II 条：两名治安法官在犯罪后三个月内可处不超过三个月的监禁，或不超过两个月的感化院苦役。第 V 条以后是方括号里的边注摘要，不是全文。1799 年法 39 Geo. 3 c. 81 没有转录，不要补写。

1824-05-21，HC Deb vol 11 cc811–4。Hume 报告工匠与机械特别委员会决议。第 8 点：statute laws that interfere in these particulars between masters and workmen, should be repealed；以及 the common law, under which a peaceable meeting of masters or workmen may be prosecuted as a conspiracy, should be altered。暴力与恐吓另以简易程序处罚。这是 5 Geo. 4 c. 95 的议会依据。该法正文未取得。

1825-06-27，HC Deb vol 13 cc1400–7。Wallace：工人协商工资可以留下；若掺进恐吓就 going too far。本法案维持这一区分，every thing beside was left to the operation of the common law。他认为去年的法案 went too far。本法案给治安法官 summary jurisdiction，取消事先告发，并 permitted a conviction upon the evidence of one witness only。

1825-07-04，HL Deb vol 13 cc1478–9。Liverpool：1824 年法若只废除旧的劳动制定法，本是恰当的；但它 at one sweep, repealed the whole of the common law respecting the relations of master and servant。1825 年法案废除上届那部法，同时保留对旧限制性制定法的废除，并把普通法恢复到原先状态。Lansdown 同意必须保护工人免于彼此强迫，也希望主人和工人都能协商工资涨落。制定法 6 Geo. 4 c. 129 的正文未取得。不要给 1824 年或 1825 年法编造条号。

### 学徒条款

1814-04-27，HC Deb vol 27 cc563–74。Serjeant Onslow 动议提出法案，废除 5 Eliz. 中 *An Act containing divers orders for artificers, labourers, servants of husbandry, and apprentices* 的一部分。他陈述法院曾把七年学徒解释得很宽，后来又放弃其中过激的一种读法。这是废除学徒资格条款的议会背景。54 Geo. 3 c. 96 的制定文本没有入库。检索摘要里的条号、御准日和 2004 年废除，都没有写进档案，也不应写进卡片。

## 三、算法管理与人工智能集体谈判

### Directive (EU) 2024/2831，第 III 章

英文本来自出版物局 CELLAR 的原始 OJ XHTML，不是 EUR-Lex 网页。ELI：`http://data.europa.eu/eli/dir/2024/2831/oj`。签署日 2024-10-23，OJ 日期 2024-11-11，生效 2024-12-01，CELLAR 通知里的转换期至 2026-12-02。档案含标题、第 2 条、自序言第 40 点起与算法管理有关的序言，以及第 III 章第 7–15 条。第 II、IV、V、VI 章和附件没有抄入。更正本没有用来补字。

第 2 条 (1)(g) 在这份英文 OJ XHTML 里停在逗号上：means workers' representatives and, insofar as provided for in national law and practice。下一款 (h) 紧接着开始。档案在该处加了编辑注。没有用记忆或更正本把句子补完。

第 2 条 (1)(a) 把数字劳动平台定为：服务至少部分以电子方式远程提供、应接受方请求、组织有偿个人劳动是必要且实质的组成部分，并使用自动监督或自动决策系统。第 2 条 (2) 排除以利用或分享资产为主要目的的服务，以及非专业转售货物。第 2 条 (1)(i) 的自动决策包括对收入、计价、安全、工时、培训、晋升和合同地位有显著影响的决定，合同地位含限制、暂停或终止账户。

第 7 条禁止：处理情绪或心理状态；处理私人交谈；在当事人未提供或从事平台工作时收集数据；预测基本权利的行使，包括结社自由、集体谈判与集体行动、知情与协商；推断种族或族裔、移民身份、政治意见、宗教、残疾、健康（含 HIV）、工会会员身份、性生活或性取向；把生物特征与数据库做一对多身份比对。自招聘程序开始即适用。也适用于以任何方式影响平台工作者的其他自动系统。

第 8 条：此类处理属于 GDPR 第 35 条 (1) 的高风险，影响评估应交给工人代表。

第 10 条是人类监督，不是对一切自动决定的禁止。第 10 条 (1)：至少每两年、并有工人代表参与，评估个别决定的影响。第 10 条 (2)：监督人员须有能力、训练和权限，including for overriding automated decisions，并在履行职责时免于解雇、纪律或其他不利待遇。第 10 条 (5)：Any decision to restrict, suspend or terminate the contractual relationship or the account of a person performing platform work or any other decision of equivalent detriment shall be taken by a human being。

第 11 条：无不当迟延的口头或书面说明，清楚平实的语言，以及一名人类联系人。限制、暂停、终止账户、拒绝支付、改变合同地位或同等决定，最迟在生效日给出书面理由。复查请求须在两周内得到有依据的书面答复。决定侵犯权利时，两周内纠正，或给予充分赔偿，并修改或停止使用该系统。不取代国内纪律与解雇程序，也不适用于 P2B 条例下的商业用户。

第 13 条：依 Directive 2002/14/EC，在引入或实质改变自动监督或自动决策系统之前进行知情与协商。代表可自选专家。该成员国工人超过 250 人时，平台承担相称的专家费用。第 14 条：没有代表时，直接书面通知平台工人。第 15 条：非工人平台劳动者的代表，只能在第 8、9、10、11 条的指定款项上、且只为非工人的数据保护行使权利。

可交给卡片的命题：第 10 条 (5) 是对限制、暂停、终止或同等损害决定的人类决定规则。第 7 条 (d) 禁止用数据预测工会活动、集体谈判和集体行动。第 13 条是引入系统前的代表协商，并在一成员国内超过 250 名工人时由平台支付专家费用。这些句子可以引用。第 2 条 (1)(g) 不能当成完整定义引用。

### 没有入库的集体谈判与雇佣分类文本

SAG-AFTRA 2023 年电视与戏剧合同的官方 AI 页和 PDF 返回 403。公开检索里关于数字复制人、48 小时通知和 2023-12-05 批准比例的句子，没有对应的已获取页面，本简报不把它们当作档案。会员区的 MOA 没有打开。

加州 AB 5 的立法网站被 Cloudflare 拦住。DIR 的 FAQ 没有成功取回。不要在没有文本的情况下写 Labor Code 的现行条号。

### ILO 与纽约市，只到机关页面

ILO 目录页：Working paper 96，Gmyrek、Berg、Bescond，2023-08-21，DOI `https://doi.org/10.54394/FHEM8239`。页面摘要写：GPT-4 暴露的主要效果是增强而不是自动化；影响在高收入国家和女性中更大，因为文书工作的比例；政策方向是工作质量、公平转型、社会对话和规制。相关简报 *Generative AI and Jobs: Policies to Manage the Transition* 的日期是 2023-10-11。PDF 未下载。页面上残留 Facebook、X、Linkedin 分享字样。

纽约市 DCWP 页面：Local Law 144 of 2021 禁止雇主或职业介绍所使用 AEDT，除非工具在使用前一年内做过偏见审计、审计信息已公开，并且已向雇员或求职者发出规定通知。执法自 2023-07-05 起。2023 年 6 月修订的幻灯片把通知说成使用前 10 个工作日。这是机关说明。行政法典正文在 amlegal 上被 403 拦住，没有入库。

OECD 雇主与工人调查的出版页返回 403，没有档案。

## 供并入 `sources/WEB_REPOSITORIES.md` 的行

读取该文件时，最后一号是 `REPO-21`。并发写作者可能已经继续编号。下面不占用号，合并时从当时的下一号排。`REPO-02`、`REPO-05`、`REPO-08` 已经覆盖 Historic Hansard、Internet Archive 和 ILO 总入口，不必重复总站。

| 建议编号 | 平台 / 档案馆名称 | 默认信源级 | 覆盖领域与核心馆藏 | 网址 |
| --- | --- | --- | --- | --- |
| 待编 | Publications Office CELLAR，OJ 英文表现 | `S级` | Directive (EU) 2024/2831 的 2024-11-11 英文 OJ。EUR-Lex HTML 当日为 WAF challenge。更正 OJ L 2025/90196 未取。第 2 条 (1)(g) 在该 XHTML 中句未完 | `http://publications.europa.eu/resource/cellar/564844cf-9fd2-11ef-85f0-01aa75ed71a1.0006.03/DOC_1` |
| 待编 | The Statutes Project | `S级`，转录须与御用印本核对后才能当制定法措辞 | 52 Geo. 3 c. 16 五条；57 Geo. 3 c. 126；39 & 40 Geo. 3 c. 106 残篇。1799 年法无转录。来源行分别是 Luddite Bicentenary 与 Butterworths 1817 | `https://statutes.org.uk/` |
| 待编 | NYC DCWP，Automated Employment Decision Tools | `S级`机关说明，不是地方制定法 | Local Law 144 of 2021：一年内偏见审计、公开审计信息、使用前通知。执法日 2023-07-05。amlegal 法典页 403 | `https://www.nyc.gov/site/dca/about/automated-employment-decision-tools.page` |
| 待编 | ILO Working paper 96 目录页 | `S级`目录 | Gmyrek, Berg, Bescond，2023-08-21。摘要称生成式 AI 的主要效果是增强而非自动化。PDF 未下载 | `https://www.ilo.org/publications/generative-ai-and-jobs-global-analysis-potential-effects-job-quantity-and` |

当日失败、不宜升为可用馆藏的入口：legislation.gov.uk（WAF）、eur-lex.europa.eu（WAF）、hansard.parliament.uk 1812-07-14（403）、sagaftra.org（403）、leginfo.legislature.ca.gov（Cloudflare）、OECD 该调查出版页（403）。
统计：本简报 Unicode 字符数 16040。
