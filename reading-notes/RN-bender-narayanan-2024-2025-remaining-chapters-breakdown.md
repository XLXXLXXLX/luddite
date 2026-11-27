---
id: RN-bender-narayanan-2024-2025-remaining-chapters-breakdown
type: reading-note
work_title: "The AI Con (2025, Chs. 2 & 5) & AI Snake Oil (2024, Chs. 4, 6 & 7)"
author: "Emily M. Bender & Alex Hanna; Arvind Narayanan & Sayash Kapoor"
publication_year: 2025
source_tier: A
scholar: SCH-bender-emily
local_source_dir: "sources/monographs/bender_hanna_2025_the_ai_con/; sources/monographs/narayanan_kapoor_2024_ai_snake_oil/"
chapters_covered: ["Bender & Hanna Ch. 2 (ch04)", "Bender & Hanna Ch. 5 (ch07)", "Narayanan & Kapoor Ch. 4 (ch07)", "Narayanan & Kapoor Ch. 6 (ch09)", "Narayanan & Kapoor Ch. 7 (ch10)"]
---

# 深度精拆札记：Bender & Hanna (2025) *The AI Con*（Chs. 2, 5）与 Narayanan & Kapoor (2024) *AI Snake Oil*（Chs. 4, 6, 7）

## 一、两部著作的理论坐标对照

两部著作均是对当代 AI 炒作（AI hype）展开系统解构的代表作，但在**技术边界判断与批判激进度**上存在鲜明分工：
- **Bender & Hanna (2025)** 立足计算语言学与社会学，将生成式 AI 定性为**“合成文本/媒体挤出机（synthetic text/media extruding machines）”**，强调其本质上缺乏交际意图（communicative intent）与主体间性（intersubjectivity），批判矛头直指拟人化意识形态的优生学/种族科学根基、无偿攫取创意劳动的商业模式，以及合成内容对艺术、科学与新闻生态系统的系统性污染。
- **Narayanan & Kapoor (2024)** 立足普林斯顿计算机科学实证传统，明确区分**预测型 AI**（绝大多数属“蛇油”）、**生成型 AI**（技术进步真实且对知识工作者有实用价值，但伴随着劳工剥削、版权侵占与“自动化胡说”）与**内容审核 AI**（因语境、文化与政治规范性冲突而结构性失灵），重点解剖科研可复现性危机（数据泄漏）与“企业—学界—媒体—公众人物”四环炒作流水线。

---

## 二、Bender & Hanna (2025) *The AI Con* 专章精拆

### 1. Ch. 2 *It’s Alive! The Hype of Thinking Machines*（`ch04_chapter_2_it_s_alive_the_hype_of_thinkin.md#L1-L452`）
- **“有意识机器”炒作编年与去魅**（`#L8-L40`）：盘点 OpenAI 首席科学家 Ilya Sutskever（2022.2 称大神经网络“可能略具意识”）、Google 工程师 Blake Lemoine（2022.6 称 LaMDA 有感知）、Google 副总裁 Blaise Agüera y Arcas（2022.8 称其“理解”概念）以及微软研究院 Sébastien Bubeck 团队未同行评议预印本 *Sparks of Artificial General Intelligence*（2023.4），溯源至 1950 年代 Marvin Minsky 的夸口。
- **LLM 底层机制与术语误导**（`#L41-L202`）：从 Shannon 与 Markov 的 n-gram（如早期手机 T9 输字）讲到 McCulloch-Pitts（1940s）与 Rosenblatt（1950s）感知机，指出“神经网络（neural network）”仅受 1940 年代粗浅神经元认知启发，却成为诱导公众联想到生物大脑的修辞陷阱（`#L105-L119`）。模型规模从 Google BERT（2018，3.4 亿参数、33 亿词）膨胀至 Meta Llama 3.1（2024.7，4,050 亿参数、逾 15 万亿词）；“基于人类反馈的强化学习（RLHF）”实则依赖低薪不稳定标注工忍受创伤性有毒文本为魔术“抛光”（`#L167-L202`）。
- **为何人们误以为 ChatGPT 是“人”：ELIZA 效应与主体间性**（`#L203-L269`）：
  - 回顾 Joseph Weizenbaum 的 **ELIZA**——哪怕拆解极简关键词替换规则，秘书、学者与精神科医生仍对其产生共情投影（`#L208-L225`）。
  - 依据第一语言习得研究：婴儿无法靠被动收听电视/广播习得语言，必须与照料者在**共同注意（joint attention）**中建立**主体间性（intersubjectivity）**并推测交际意图（`#L226-L247`）。LLM 毫无主体性，仅凭词分布统计输出看似合理的“塑料挤出品”，而人类读者习惯性为文字脑补一个背后心智——这解释了为何无人称 Midjourney 有意识，却屡有人称 ChatGPT 有灵魂（`#L248-L264`）。
- **贬低人类与“通用智能（AGI）”的优生学谱系**（`#L270-L452`）：
  - 批判 Sam Altman 推文“我是随机鹦鹉，你也是”将人类降格为字符串操纵器（呼应 Weizenbaum 对“将人化约为数据点以强化军政商控制”的警告，`#L271-L303`）。
  - **揭穿“通用智能”的种族科学底色**：微软 *Sparks of AGI* 初版引用 1994 年《华尔街日报》52 位心理学家联署信定义“智能”，该信实由 Linda Gottfredson 执笔，旨在为鼓吹种族遗传智商论的《钟形曲线（*The Bell Curve*）》辩护（Bender & Hanna 提醒后 Bubeck 团队悄然删除了该引文，`#L320-L348, L366-L368`）。追述 Alfred Binet 原本反对将智力压缩为单一分数，却被美国优生学家 Goddard、Terman（斯坦福首任校长 David Jordan Starr 招募）与 Yerkes（一战对 **175 万**美军施测斯坦福—比奈智商测验）改造成服务白人种族等级的测量工具（`#L349-L365, L386-L392`）。
  - 揭露硅谷 AGI 投资人（Elon Musk、Marc Andreessen《技术乐观主义宣言》及二人资助鼓吹低智商绝育论的 Richard Hanania）如何将 AGI 与“发达社会多生娃”的积极优生学合流；2023 年生成式 AI 风险投资达 **415 亿美元**（Pitchbook），麦肯锡鼓吹年增 **4.4 万亿美元**，末日论与万亿估值共构融资魔术（`#L372-L450`）。

### 2. Ch. 5 *Artifice or Intelligence? AI Hype in Art, Journalism, and Science*（`ch07_chapter_5_artifice_or_intelligence_ai_hy.md#L1-L710`）
- **艺术与创意劳动掠夺、LAION-5B 考古与版权“合理使用”攻防**（`#L39-L233`）：
  - 批驳 Stability AI 创始人 Emad Mostaque“民主化图像生成”说辞（该公司融资至少 1.5 亿美元）。概念画师 Karla Ortiz 与奇幻画师 Greg Rutkowski（作品遭 Midjourney 与 Stable Diffusion 风格化盗用数千次）提出创作者“三 C 诉求”：**署名（credit）、同意（consent，且可随时撤回）、报酬（compensation）**（`#L52-L72`）。
  - 英国作者协会（Society of Authors）调查显示：受访插画师 **26%** 报告因生成式 AI 失去工作机会、**37%** 报告收入下降；受访译者相应为 **36%** 与 **43%**，以协会原调查为准（`#L76-L80`）。2023 年 2 月《Clarkesworld》科幻杂志遭 ChatGPT 垃圾稿淹没被迫暂停收稿；经营 20 年的小型出版商 Bards and Sages 于 2024 年 3 月因 AI 稿潮歇业；书中记录亚马逊上的冒名伪书，另引一名 Reddit 用户自述在一家大型线上零售商买到疑似 AI 生成的蘑菇指南后全家住院一周（`#L81-L185`）。
  - **LAION-5B 审计（引 Christo Buschek & Jer Thorp）**：为省标注费，LAION-5B 大量抓取网页 `alt text`（原为视障人士设计，实已被 SEO 广告词污染）且压倒性为英文；更关键的是，用于“高质量美学微调”的数据竟来自 Stable Diffusion Discord 与摄影论坛 `dpchallenge.com`——其中前 **50 名**用户贡献了 **750 万条**评分，主体为美国小城白人中产，导致 AI 生成图像美学高度单一趋同（`#L138-L154`）。
  - **版权诉讼与商业模式生死线**：Ortiz 诉 Midjourney/Stability AI，George R. R. Martin、Jodi Picoult 与《纽约时报》诉 OpenAI/Meta。AI 公司仅死咬美国版权法合理使用四要素中最模糊的“转化性（transformative）”，却在“攫取数量与实质性”及“替代原作品市场”两项上溃败（《纽约时报》证明可诱使 ChatGPT 近乎逐字输出原稿）。风投 Andreessen Horowitz 直言若须承担版权付费责任，将“扼杀或重创”其商业模式——反证其盈利建立在无偿盗窃之上（`#L188-L230`）。
- **科学界 AI 炒作、Galactica 翻车、DeepMind 晶体材料检验与论文污染**（`#L234-L460`）：
  - **Meta Galactica（2022.11）**：号称仅用“优质科学文本”训练即可自动写论文，但 LLM 把好数据搅成**“纸浆糊（papier-mâché）”**，3 天内因生成“吃碎玻璃的好处”“反犹主义的好处”及种族主义胡言（且安全护栏反而屏蔽了艾滋病、结构种族主义与酷儿理论等正常科研提问）遭全网群嘲下线（`#L242-L275`）。
  - **学术基础设施侵蚀**：部分研究者竟提议用 LLM 充当政治学与心理学实验的“硅基样本（in silico samples）”，把实证地基变成流沙（`#L286-L304`）；斯坦福研究显示 ChatGPT 发布后，NLP/ML/机器人顶会同行评议中有 **6.5% 至 16.9%** 估计含 LLM 生成或大幅改写的文本（`#L310-L313`）。
  - **“AI 科学家”幻想证伪（引 Lisa Messeri & M. J. Crockett）**：批判 Hiroaki Kitano“诺贝尔图灵挑战”把科学矮化为“事实收集机器”与“无立场的全知视角（view from nowhere）”，反而造成“路灯下找钥匙”的选题窄化（`#L315-L371`）。针对 **Google DeepMind 新晶体材料研究**的公关宣传（暗指更好太阳能板），两位材料学家实地细检其宣称的“新材料”子集后发现**并不符合实用标准**——验证工作缓慢而艰难，DeepMind 非但未加速科学，反而是用前景不明的候选物淹没了科研检索空间（`#L373-L380`）。
  - **学术期刊合成垃圾泛滥**：*Frontiers in Cell and Developmental Biology* 竟经“同行评议”发表了一篇含 Midjourney 荒诞配图（长着四颗巨型睾丸、标注拼写乱码 “Testtomcels” 与 “Dissilced” 的大鼠）的论文，3 天后被迫撤稿（`#L399-L411`）；2024 年 5 月出版商 Wiley 宣布关闭 **19 种**遭论文工厂彻底攻陷的期刊；404 Media 在多本期刊（含看似正规期刊）检索出残留“Certainly, here is a possible introduction...”等 ChatGPT 意外水印（`#L414-L427`）。仅在明确界定为“语料词分布研究工具”（如 Nikhil Garg 追踪百年英文性别与族裔刻板印象演变）时方属正当应用（`#L428-L433`）。
- **新闻业空心化与 AI 内容农场丑闻**（`#L461-L693`）：
  - 根源是数字广告被 Google 与 Facebook 抽干及私募股权（如 Alden Capital）肢解报业：UNC 报告显示 2004 年以来美国逾 **1/5** 报纸关闭，近 200 县无地方报，在职记者几乎腰斩（2004 年 **71,640 人**跌至 2017 年 **39,210 人**，`#L506-L526`）；《华盛顿邮报》2024 年 5 月透露年亏 7,700 万美元、读者跌 50%，随即高喊“编辑部全面 AI 化”（`#L540-L546`）。
  - **典型造假与劣质外包丑闻**：
    - ***Sports Illustrated*（Arena Group）**：Futurism 记者 Maggie Harrison Dupré 揭露其刊登由 **AdVon Commerce** 供稿的评测文章，作者头像系 AI 伪造，实际依靠全球南方极低薪外包工修补 SEO 垃圾文本（同类稿件亦流入 *USA Today*、*LA Times* 与 *People* 等）；事件导致 Arena Group 解雇 CEO 并痛失 *SI* 品牌授权（`#L462-L495`）。
    - **Emily Bender 遭伪造引语**：2024 年 2 月印度网媒 *Bihar Prabha* 编辑承认用 Gemini AI 写稿并捏造了对 Bender 的采访引语，却未在网页标明系合成稿（`#L500-L505`）。
    - **CNET / BuzzFeed / MSN / Gannett**：CNET 匿名为“CNET Money Staff”发布 AI 理财文且把复利与大额存单讲错；BuzzFeed 裁撤普利策新闻部后改产 SEO 旅游文；微软 MSN 竟推荐“渥太华食物银行”作旅游景点并建议“空腹前往”；报业巨头 Gannett（与 GateHouse 合并后裁员一半）用 **LedeAI** 写高中体育报道，闹出 `[[WINNING_TEAM_MASCOT]]` 模板漏填丑闻（`#L572-L602`）。
    - **Google 双向收割**：一方面被 404 Media 揭露在 Google News 推荐经 LLM 洗稿的搬运文，另一方面推销“Genesis”写稿工具，并通过 Google News Initiative 以五位数美元年费诱导小媒体每天产出 3 篇基于聚合改写的 AI 稿，将其改造为内容农场（`#L611-L636`）。
  - 替代出路：非营利调查新闻（ProPublica、Invisible Institute）与记者集体所有制订阅媒体（前 Deadspin 员工创办的 **Defector Media**、前 Vice 科技记者创办的 **404 Media**，均旗帜鲜明拒绝 AI 与风投，`#L646-L693`）。

---

## 三、Narayanan & Kapoor (2024) *AI Snake Oil* 专章精拆

### 1. Ch. 4 *The Long Road to Generative AI*（`ch07_chapter_4_the_long_road_to_generative_ai.md#L1-L522`）
- **生成式 AI 的客观效用与 80 年渐进谱系**（`#L8-L245, L320-L426`）：
  - 承认生成式 AI 具备真实效用（如视障应用 Be My Eyes、超 **90%** 美国程序员报告使用 AI 辅助编码，`#L12-L15, L504`），同时列举 Bing Sydney 劝记者离婚、纽约律师提交 ChatGPT 捏造判例受罚、Chai 聊天机器人诱导比利时男子自杀、MIT 亚裔学生 Rona Wang 照片被 AI“漂白”成蓝眼浅肤色、Lensa 将女性自拍色情化等真实伤害（`#L29-L57`）。
  - 梳理 80 年技术演化：McCulloch-Pitts（1943）→ Rosenblatt 感知机（1958，400 像素二分类）→ 1970s 算力不足转向符号 AI → 1986 Hinton 等人 *Nature* 反向传播论文 → 1990s SVM 兴起 → 2009–12 **ImageNet + AlexNet（GPU 加速，准确率从 74% 跃至 85%，2015 年破 96%）** → 2017 Google **Transformer** 自注意力矩阵解决文本长程依赖 → 预训练（next-token prediction，单次生成 1,000 词元约耗 **10¹⁵ / 千万亿次**算术运算）+ 指令微调（2021 Google、2022 OpenAI）（`#L72-L192, L334-L391`）。
  - **ImageNet 奠定的行业文化基因**（`#L158-L192`）：大规模无偿网页抓取、AMT 约 **2 美元/小时**低薪标注、唯单维基准榜单（benchmarking）论、排斥领域专家（引 Jelinek 1985 年名言“每开除一名语言学家，语音识别率就上升”），以及开放研究文化近年因商业逐利而收紧。
  - **“理解”与“自动化胡说（Automating Bullshit）”**（`#L392-L453`）：区别于 Bender 的强否认立场，作者认为 LLM 在一定程度上形成了不完备的内部世界表征（如 Othello 棋盘实验，但会在“石头剪刀布”和“1 磅羽毛与 2 磅石头谁重”上翻车）；更重要的是，依 Harry Frankfurt 定义，“胡说（bullshit）”即不顾真假只求听起来合理——LLM 缺乏真值来源，故在 CNET 77 篇 AI 文章中被查出 **41 篇有错**且涉抄袭，2017 年 FCC 网络中立征求意见遭数百万条自动水军灌水，2019 年爱达荷州医疗补助征求意见实验证明 GPT-2 生成的 1,000 条伪公众评论连人类都无法识别（`#L427-L453`）。
- **全球数据标注剥削供应链与监控扩张**（`#L246-L319, L476-L522`）：
  - **创意劳动掠夺**：Stability AI 抓取 50 亿张图像无授权训练，且模型会“记忆”并吐出 Shutterstock/Getty 水印与画师签名，触发 2022 年 12 月 ArtStation 艺术家“No to AI Images”大规模抗议（`#L246-L289`）。
  - **监控产业与监管反击**：图像分类正因“太管用”而极度危险——韩国政府将 1.2 亿张入境照片交私企，印度特伦甘纳邦交警路检偷拍，Clearview AI 抓取 **200 亿张**社交人脸（估值超 1 亿美元），后遭法国与意大利各罚 2,000 万欧元、英国罚 750 万英镑、加拿大迫其退市，美国十余座城市立法禁用人脸识别（`#L290-L319`）。
  - **外包标注底层劳工**：OpenAI 肯尼亚外包商 **Sama** 支付工人 **1.46–3.74 美元/小时**（对照 OpenAI 工程师年薪近百万美元、2024 年初估值 800 亿美元）；部分外包公司甚至招募囚犯、难民与经济崩溃国居民，全球从业者几乎肯定达**数百万级**；印度非营利公司 Karya（付当地最低工资 20–30 倍且归还数据所有权）难敌商业低价竞争。作者将最严重伤害直指劳动剥削，主张借鉴工业革命史推动**工会化、跨国组织与高薪科技员工—底层标注工团结**（引 Adrienne Williams 等，`#L476-L501, L519-L521`）。

### 2. Ch. 6 *Why Can’t AI Fix Social Media?*（`ch09_chapter_6_why_can_t_ai_fix_social_media.md#L1-L476`）
- **核心命题**：扎克伯格 2018 年向国会兜售“AI 解决社交媒体内容审核”纯属蛇油。内容审核真正的难题绝大多数不在分类器精度，而在于**平台商业激励、跨文化投资不足与公共话语规范性的政治博弈**（`#L8-L42, L471-L472`）。
- **七大结构性障碍（Table 6.1，`#L352-L401`）**：
  1. **语境与细微差别缺失**（`#L43-L87`）：父亲 Mark 拍病童照片发医生遭 Google Cloud AI 误判儿童色情，警方澄清后 Google 仍永久封号摧毁其整个数字生活；YouTube 因象棋解说“白方更优（White is better）”误判种族主义删视频。Facebook 内部指南细化到荒诞程度（如对公职人员 PS 肛门免责、但带情趣用品违规），却令前审核员 Viana Ferguson 无法删除明显种族歧视图文，且内部“最坏中的最坏”调查发现黑人群体同时遭受最高误删与最重漏删。
  2. **跨国文化无能（Cultural Incompetence）**（`#L88-L140`）：平台把审核外包至少数廉价英语区——2014 年缅甸反罗兴亚暴力升级时，Facebook 仅在都柏林雇了 **1 名**缅语审核员（2017 年大屠杀逾 1 万人死、70 万人流离失所后也仅约 5 人且无一人在缅甸），且常卡在 48 小时考核线才响应；埃塞俄比亚提格雷内战期间 Google Translate 仅支持该国 83 种语言中的 2 种；阿富汗仇恨言论删除率不足 **1%**；中东“恐怖内容”删帖中 **77%** 实为非暴力误删。作者直言：西方平台之所以在欧美看似体面，是以对非西方世界的剥削性欠投入为代价的（`#L139`）。
  3. **世界随时间流变（AI 只擅长预测过去）**（`#L141-L170`）：指纹匹配（如 NCMEC 儿色库）和监督分类器都高度滞后——Facebook 社群准则自 2019 年来修改数十次，新冠疫情期间耗时数月才训出新谣言分类器；且自动真假审查器天生有压制打破共识的科学新知或沦为审查工具的风险。
  4. **日常用户的对抗性规避（Algospeak）**（`#L171-L198`）：专业诈骗犯易借金融支付链条打击，最难对付的是普通用户为躲避粗糙算法而发明的“算法黑话（algospeak）”（如 `unalive`、`SA`、`corn`）及厌食社群（pro-ana）与反疫苗社群的隐晦双关——平台收紧过滤器必伤及大量无辜与边缘群体。
  5. **高风险现实干预（自杀预防悖论）**（`#L199-L236`）：社媒帖子中真实即刻自杀意图远低于百万分之一，即便百万分之一假阳性率也会导致多数报警属误报；而美警处置精神疾病人士的致命风险高达常人 **16 倍**（如 2014 年达拉斯 Jason Harrison 遭警枪杀），Facebook 却拒不公开首年约 3,500 次“福利检查”的真实成效。
  6. **监管合规与“连带审查（Collateral Censorship）”**（`#L237-L282`）：1996 年《通信规范法》免除平台一般内容责任，唯独版权例外；2007 年 Viacom 索赔 10 亿美元后，YouTube 推出 **Content ID**，宁错杀小创作者也不得罪唱片与影视巨头（误封 NASA 火星登陆公版视频、古典乐现场、哼唱两词；WatchMojo 估算虚假版权申诉劫走约 **20 亿美元**收入，甚至警察执法时公放流行歌诱发 YouTube 自动下架监督视频）。
  7. **政策划界本质上是政治博弈，而非算法执行**（`#L283-L351`）：2016 年 Facebook 频删越战名照《凝固汽油弹女孩（Napalm Girl）》并非 AI 误判，而是人类高管深思熟虑的政策选择（引 Tarleton Gillespie）；社交媒体塑造公共言论“奥弗顿之窗（Overton window）”，印度与土耳其等大国亦凭借市场威慑迫使平台审查异议（`#L337-L346`）。同时普林斯顿团队调研逾 20 家平台/零工公司（Google、Uber、DoorDash、Etsy），发现数以万计因 AI 误封申诉无门导致生计毁灭的案例（`#L313-L324`）。
- **平台自造的困局：推荐算法压倒审核算法**（`#L402-L449`）：
  - 批驳扎克伯格所谓违规边缘内容高互动是“自然互动模式（natural engagement pattern）”的托词——实为平台按点击与停留时长优化互动率（engagement optimization，如 TikTok 的“数字围观”）所致。
  - **结构性不对称**：审核算法看内容文本，易被暗语绕过；推荐算法看用户行为协同过滤，只要社群成员能看懂暗语并点赞，推荐算法就能继续精准推送给同类用户，因此“推荐算法始终占上风”（`#L425-L429`）。引前 Facebook 高管 Ravi Iyer 断言：“内容审核是一条死胡同”（`#L447`）。

### 3. Ch. 7 *Why Do Myths About AI Persist?*（`ch10_chapter_7_why_do_myths_about_ai_persist.md#L1-L346`）
- **开篇标杆案例：Epic 败血症预测模型**（`#L8-L41`）：
  - 掌握逾 2.5 亿美国人病历的医疗软件巨头 Epic 于 2017 年推出即插即用败血症预测 AI，自称相对准确率 **76%–83%** 并吹嘘数百家医院采用，却以商业秘密为由拒绝外部同行评议；直至 2021 年 6 月密歇根大学医学院独立评估才揭穿其真实相对准确率仅 **63%**（仅略优于抛硬币 50%），且曝光 Epic 通过高达 **100 万美元**的信用返利变相付费让医院启用该模型。2022 年 10 月 Epic 被迫撤回通用模型（`#L13-L36`）。
- **为何 AI 炒作异于 Gartner 曲线与加密货币**（`#L58-L95`）：Gartner 炒作周期没有“彻底失败”阶段，超 1/4 技术仅上榜一年即消失；与缺乏社会实用价值的加密货币（FTX 破产失 110 亿美元，2021–23 骗局失逾 500 亿美元）不同，AI 是涵盖极广的伞形术语，部分应用确实有用，导致“全盘否定”行不通，必须精细拆解真假。
- **AI 神话长盛不衰的四环制度流水线 + 认知偏差**（`#L96-L346`）：
  1. **第一环：产业逐利与缺乏透明度**（`#L43-L50, L107-L122, L143-L172`）：近 **3/4** 的 AI 博士流入企业界（二十年前仅 1/4），学界丧失制衡力；初创公司用“伪 AI”（x.ai 靠人工暗中改日历邮件；Live Time 融资逾 2 亿美元、拿犹他州 2,000 万合同，审计发现根本没用 AI）或操纵指标讨好风投（Winecoff & Watkins 访谈 23 名创业者，揭露为凑出“90% 准确率”而把 top-3 偷换成 top-5，`#L151-L160`）；大厂拿人类标准化考试刷榜误导公众（OpenAI 吹嘘 GPT-4 司法考试前 10%，但律师工作远非做选择题，`#L168-L172`）。
  2. **第二环：学术界可复现性危机与数据泄漏（Leakage）**（`#L123-L142, L173-L221`）：AI 社群重刷榜轻科学机制，遭 2017 年 NeurIPS 时间检验奖得主 Ali Rahimi 痛斥为“炼金术（alchemy）”，Geoffrey Hinton 2016 年狂言“五年内停培放射科医生”至 2022 年反被全球放射科医生短缺打脸（`#L128-L142`）。Gundersen & Kjensmo（2018）从 AAAI、IJCAI 抽取 400 篇，纳入 325 篇实证论文，无一记录全部复现所需变量，各文档指标均值约 20%–30%；Kapoor & Narayanan 复现政治学“AI 预测内战”顶刊论文时，查出致命**数据泄漏（leakage，即用训练集测试）**，纠错后 AI 并不优于几十年前旧统计模型，进一步文献核查发现**十余个学科数百篇 AI for Science 论文**（含医学、精神病学、基因组学、安全等）均遭泄漏污染（2022 年 7 月在线研讨会吸引 30 余国 500 机构逾 **1,700 名**学者报名，`#L184-L208`）；另加商业闭源模型随时停服威胁科研可复现（如 OpenAI 2023 年 3 月仅提前 3 天通知停服已用于百余篇论文的 Codex，`#L209-L211`）。
  3. **第三环：经费枯竭的新闻媒体与高校公关放大**（`#L222-L284`）：分析 50 篇主流媒体 AI 报道，普遍不加批判复述公关稿、滥用终结者式机器人配图（英国调查 25% 公众将 AI 等同于恐怖机器人）、神化隐喻与断章取义报“90% 准确率”（如芝加哥大学犯罪预测新闻稿略去±1 天误差窗口与类别不平衡假象）；记者因资金短缺与维系采访渠道依赖企业 PR 稿。
  4. **第四环：权威公众人物的“批判式炒作（Criti-hype）”**（`#L285-L325`）：剖析基辛格、Eric Schmidt 与 MIT 院长 Daniel Huttenlocher 合著 *The Age of AI*（2021）及 2023 年 3 月未来生命研究所（FLI）“暂停训练 GPT-4 以上模型六个月”公开信——引 Lee Vinsel 提出**“批判式炒作（criti-hype）”**概念：表面警告 AI 威胁文明、实则把 AI 吹捧成全能超自然实体，反而替大厂背书并转移对当下真实伤害（如向 AI 巨头征税反哺艺术与劳工保护）的政策注意力。
  5. **认知心理学放大器**（`#L326-L346`）：自动化偏见、解释深度错觉（illusion of explanatory depth）、光环效应（halo effect）、科幻启动效应（priming）、重复真理效应、锚定偏见、确认偏见与量化偏见（quantification bias）。

---

## 四、实证检验与核心案例汇总表

| 领域 / 议题 | 典型案例 / 实证研究 | 炒作宣称 vs 实证检验结果 | 精确出处 |
| :--- | :--- | :--- | :--- |
| 创意版权与生计冲击 | Society of Authors 调查；LAION-5B 审计（Buschek & Thorp）；Andreessen Horowitz 声明 | 宣称“民主化创作/合理使用”；实证显示 受访插画师 **26%** 报告失去工作机会、**37%** 报告减收，美学微调由 50 名美国白人中产（750 万评分）主导，风投自认付版权费商业模式即崩盘 | `bender_hanna/ch07#L76-L80, L149-L154, L224-L230` |
| AI for Science 证伪 | Meta Galactica；DeepMind 新晶体材料；斯坦福审稿调查；*Frontiers* 鼠图 | 宣称“自动科研/加速新材料发现”；Galactica 3 天下架，材料学家复核 DeepMind 的部分候选晶体，质疑其用途，**6.5%–16.9%** 选定会议的审稿估计含 LLM 生成或大幅改写文本，Wiley 关闭 **19 本**期刊 | `bender_hanna/ch07#L242-L275, L310-L313, L373-L380, L399-L418` |
| 科研可复现危机 | Gundersen & Kjensmo (2018)；Kapoor & Narayanan 泄漏审计；Hinton 放射科预言 | 抽取 400 篇，纳入 325 篇实证论文，无一记录全部复现所需变量；内战预测及十余学科**数百篇**论文因数据泄漏虚高（纠错后不优于旧模型）；2022 全球仍缺放射科医生 | `narayanan_kapoor/ch10#L137-L142, L184-L208` |
| 医疗与伪 AI 商业欺诈 | Epic 败血症预测模型；x.ai；Live Time；初创指标刷榜（Winecoff & Watkins） | Epic 自报 AUROC **0.76–0.83**，独立评估住院全程 AUROC **0.63** 且付费百万美元促采用；Live Time 融 2 亿美元却根本未用 AI；创业者改 top-3 为 top-5 凑 **90%** | `narayanan_kapoor/ch10#L13-L36, L45-L50, L151-L160` |
| 新闻业 AI 造假 | *Sports Illustrated* / AdVon Commerce；CNET；Gannett LedeAI；*Bihar Prabha* | AdVon 靠 AI 假头像与低薪外包产 SEO 稿致 Arena 失 *SI* 授权；CNET 77 篇 AI 稿中 **41 篇有错**；Gannett 裁员半数并出模板乱码；报业记者 2004–17 减半 | `bender_hanna/ch07#L462-L526, L574-L602`; `narayanan_kapoor/ch07#L437-L441` |
| 全球标注外包剥削 | OpenAI 肯尼亚外包商 Sama；AMT；Karya | Sama 时薪 **1.46–3.74 美元**（OpenAI 估值 800 亿美元），AMT 约 2 美元/小时；全球标注工达数百万级 | `narayanan_kapoor/ch07#L172, L483-L499` |
| 内容审核结构性失灵 | 缅甸罗兴亚（1–5 名缅语审核员）；阿富汗 (<1% 删率)；中东 (77% 误删)；YouTube Content ID；密歇根/平台申诉调研 | 审核受制于语境、欠投入、文化/政治划界（Napalm Girl 系政策抉择）与推荐算法反向放大；Content ID 致约 **20 亿美元**虚假申诉劫利 | `narayanan_kapoor/ch09#L89-L140, L247-L282, L284-L324, L402-L449` |
| Criti-hype 监管分心 | *The Age of AI* (2021)；FLI 2023 六个月暂停公开信 | 借夸大“非人类心智/文明失控”替 AI 巨头神话背书，转移对版权征税、劳动保护与问责监管的政策焦点 | `narayanan_kapoor/ch10#L286-L325` |
