---
id: RN-wave57-rosenblat-2018-uber-3m-drivers-gray-suri-2019-mturk-imagenet-and-roberts-2019-ccm-sin-eaters
title: "Wave 57 深读札记（二）：Rosenblat (2018) 大衰退与Uber三百万司机计件规训、Gray & Suri (2019) MTurk API与ImageNet幽灵劳动及 Roberts (2019) 云端内容审核“食罪者”"
date: "2026-12-04"
sources:
  - "sources/monographs/rosenblat_2018_uberland/ch07_chapter_one.md#L5-L90"
  - "sources/monographs/gray_suri_2019_ghost_work/ch03_1.md#L5-L90"
  - "sources/monographs/roberts_2019_behind_the_screen/ch07_chapter_04.md#L5-L90"
claims:
  - CLM-rosenblat-2018-ch1-great-recession-10pct-unemployment-uber-3m-drivers-90k-myth-katz-krueger-15-8pct-and-piece-rate-control
  - CLM-gray-suri-2019-ch1-mturk-2005-100k-workers-api-abstraction-imagenet-2-5-years-2500-active-and-2-cent-tasks
  - CLM-roberts-2019-ch4-onlineexperts-260-home-moderators-sin-eater-brand-protection-saudi-arabic-and-younews-first-amendment
---

# Wave 57 深读札记（二）：Rosenblat (2018) 大衰退与Uber三百万司机计件规训、Gray & Suri (2019) MTurk API与ImageNet幽灵劳动及 Roberts (2019) 云端内容审核“食罪者”

## 一、Rosenblat (2018) *Uberland* 第一章：2007–2009 大衰退、“共享经济”中产神话与计件工资替代直接管理筛选（`ch07_chapter_one.md#L5-L90`）

1. **大衰退（`2009` 年 10 月失业率 `10%`、白领占失业者 `60%`）与 Uber `300` 万活跃司机的“9 万美元年薪”宣传**：
   - Alex Rosenblat 指出，Uber（`2010` 年春推出首个测试版，至 **`2018` 年 3 月全球拥有 `3,000,000` 名活跃司机**）的雇佣模式诞生于 `2007–2009` 年次贷危机与大衰退废墟之上：当时底特律与克利夫兰爆发法拍潮，`2009` 年 10 月美国全国失业率攀升至 **`10%`**（白领工人占失业人口的 **`60%`**，而最惨重的岗位流失集中在 `30` 岁以下蓝领青年）。
   - 硅谷平台借“创造就业”进行道德标榜（virtue-signaling），Uber 甚至早在 **`2014` 年**便宣称其司机年收入中位数超过 **`$90,000`**，将零工包装为通往中产阶级的自主创业之路。
2. **Katz & Krueger 零工占比（`10.07% -> 15.8%`）、全美前五大雇主中三家“租用工人”与计件工资的筛选替代功能**：
   - 经济学家 **Lawrence F. Katz 与 Alan Krueger** 测算美国从事替代性/零工工作（gig/contingent work）的劳动者比例从 `2005` 年 2 月的 **`10.07%`** 跃升至 `2015` 年末的 **`15.8%`**；`2017` 年底《华尔街日报》更指出**美国最大的 `5` 家雇主中有 `3` 家主营分发合同工**（“全球最大雇主不再卖东西，而是租用工人”）。
   - Rosenblat 揭示：**计件工资（piece rates）是更直接管理控制的替代品**——支付时薪的雇主严格筛选入职者，而按件计酬的 Uber 只要司机通过车检与背景审查即可无限吸纳，再通过算法管理将大众劳动标准化为随叫随到的离散单元。

## 二、Gray & Suri (2019) *Ghost Work* 第一章：亚马逊 MTurk（`2005`）用 API 调用人类、`2.5` 年构建 ImageNet 与 `2` 美分微任务（`ch03_1.md#L5-L90`）

1. **`2005` 年亚马逊推出 MTurk（首两年逾 `100,000` 人注册）与“用 API 雇佣人类”的去人格化抽象**：
   - Mary L. Gray 与 Siddharth Suri 追溯“幽灵工作”（ghost work）的起源：`2000` 年代初亚马逊为清理第三方卖家入驻带来的数百万重复商品目录，继在印美雇佣临时工后，于 **`2005` 年**公开发布 **Amazon Mechanical Turk（MTurk）**（以 19 世纪巡演逾 `80` 年的肯佩伦“土耳其下棋机器人”命名），在平台抽成基础上首次将“劳动力本身转化为按需服务”；推出**首两年内即有逾 `100,000` 人注册接单**。
   - MTurk 的核心突破是**通过应用程序接口（API）雇佣人类**：此前程序员编写代码仅由机器执行，而 MTurk API 允许程序员在代码中直接调用人类智能执行批处理微任务，同时把工人的全部人格属性抽象剥离为纯数字 ID（如同雇主只知道你的社保号而对其他一切一无所知）。
2. **李飞飞团队借 MTurk 历时 `2.5` 年（`2007–2009`）标注 ImageNet、实时在线 `2,500` 名工人与 `$0.02` 文本分类**：
   - **`2007` 年**李飞飞（Fei-Fei Li）团队改用 MTurk API 替代本科生标注百万级网络图像，历时**两年半（`2.5` years）**建成 **ImageNet** 金标准数据集，直接点燃 `2010–2017` 年深度学习革命——这正是“自动化最后一英里悖论”（人类训练了 AI，AI 成功后又产生定位与视频标注等新一波幽灵工作）。
   - 学者 **Panos Ipeirotis** 估算 MTurk 任意时刻通常有约 **`2,500` 名工人**实时在线找活或做题（其中约 `10%` 相当于全职投入）；书中跟踪的 `39` 岁传播学硕士、前技术撰稿人“Joan”每完成一条文本情绪分类仅获 **`2` 美分（`$0.02`）**（或“2016 选民调查”**`10` 美分**），顶尖收入者必须全天候保持“超常警觉”（hypervigilance）紧盯仪表盘抢单。

## 三、Roberts (2019) *Behind the Screen* 第四章：“我自称食罪者”——云端内容审核精品公司 OnlineExperts（`260` 名居家员工）与商业网站言论控制（`ch07_chapter_04.md#L5-L90`）

1. **加拿大云端审核公司 OnlineExperts（`2002` 年创立、`260` 名全居家员工零办公室）与从 `40` 岁以上退休人员向多语种品牌保护的转型**：
   - Sarah T. Roberts 访谈了旅居墨西哥的 `55` 岁加拿大前无线通信高管“Rick Reilly”（自称互联网**“食罪者” `"I Call Myself a Sin-Eater"`**，直言**“商业网站上根本不存在言论自由”**）：其执掌的 **OnlineExperts** 自 **`2002` 年**起从事商业内容审核（CCM），拥有 **`260` 名全职或兼职正式雇员**，但**全公司从 CEO 到审核员没有一间实体办公室**，全部居家通过 Google Sites 与通用聊天工具协同，且刻意不依赖自动化过滤工具，完全靠人工判断承担品牌保护与危机公关（删除负面评论、代客发帖）。
   - 该公司早期专门聘用 **`40` 岁以上人员与提前退休者**审核新闻网站评论（因年轻人缺乏新闻语境知识），随 Facebook 与 Twitter 品牌主页兴起转向年轻群体，并针对跨国客户对“社会文化与语言真实性”的要求，专门在加拿大与中东聘用阿拉伯裔审核员为**沙特阿拉伯新闻频道**执行完全不同于北美口径的审核规则。
2. **纽约 YouNews 审核员“Melinda Graham”与美国《第一修正案》言论自由幻象的碰撞**：
   - Roberts 同时记录了纽约 `40` 余岁酷儿女性审核员“Melinda Graham”在创业平台 **YouNews** 的经历：当她删除种族主义与恐同仇恨言论时，发帖者往往援引美国《第一修正案》（First Amendment）咆哮抗议，凸显商业内容审核在保护边缘群体免受骚扰与不透明的私人企业审查之间的深层张力。
