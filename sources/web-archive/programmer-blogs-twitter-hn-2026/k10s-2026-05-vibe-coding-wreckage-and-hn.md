---
source_url: "https://blog.k10s.dev/im-going-back-to-writing-code-by-hand/"
retrieved_at: "2026-11-28"
published_date: "2026-05-09"
author: "shiv（@shvbsle；署名出现在其 X 回复与仓库，博客页未另印全名）"
edition_note: "结构化摘录，不是全文镜像。博客页眉为 09 May, 2026；文首补记写人类干预截至 10/05/2026 仍需要。正文在 tenet 3 处截断，其后的原则、对社交媒体反应的回应和文末没有读全，不补写。HN 帖 https://news.ycombinator.com/item?id=48090029 只以作者链接保留，讨论串本次未读，不引用他人分数或评论。Mario Zechner 2026-05-11 的推荐帖由检索读到。这是一个人的业余项目复盘，不是行业普查。"
epistemic_tier: "B级"
title: "k10s，2026-05：七个月 vibe coding 之后的残骸"
---

# 他让自己离开循环，循环把架构吃了

主页：<https://blog.k10s.dev/im-going-back-to-writing-code-by-hand/>

页眉 *09 May, 2026*。作者把 HN 帖放在文首：<https://news.ycombinator.com/item?id=48090029>。给从 HN 来的人的说明：这开始于一个问题，自己完全离开循环，能把一块软件做多远。补记日期写 10/05/2026：人类干预仍然需要。

仓库：<https://github.com/shvbsle/k10s/tree/archive/go-v0.4.0>。234 次提交，大约 30 个周末，token 够用就用 Claude 做一次 vibe-coded 会话。他在归档这个 TUI，并从零重写。项目从 2025 年 9 月下旬开始，是给 NVIDIA 集群看 GPU 利用率的 k9s 类面板，Go，Bubble Tea。他写闲置节点每小时烧 32 美元，这是他的场景说明，不是电价数据。

七个月学到的东西，他写成比将要扔掉的 1690 行 `model.go` 更值钱。总句：“AI writes features, not architecture. The longer you let it drive without constraints, the worse the wreckage gets. The velocity makes you think you're winning right up until the moment everything collapses simultaneously.”

## 高涨的几周

头几周他用一句提示得到带实时更新的 pods 视图。基础的 k9s 克隆大约三个周末：资源视图、命令面板、watch、Vim 键。他感到大约是平常速度的 10 倍。卖点是 GPU fleet 视图。Claude 一次生成，看起来很好。他键入 `:rs pods` 回到 pods 视图，表是空的，实时更新停了。切到 nodes，看到的是 fleet 过滤器留下的旧数据。他称这是 god object 把自己吃掉的时刻，也是七个月里第一次坐下来读代码。此前他看 diff、确认能编译、测快乐路径，然后继续。

`Update()` 是大约 500 行、按 `msg.(type)` 分发的函数，110 个 switch/case。一个 `Model` 同时装着第三方 UI、Kubernetes 客户端、每种视图的状态、导航、缓存和鼠标。他数了九处手工 `= nil`：漏一处，上一视图的数据就漏进来。`m.currentGVR.Resource ==` 在这一个文件里出现 20 次以上，用作类型判别，比的是字符串。`s` 键在日志里是自动滚动，在 pods 里是进 shell，在容器里是进容器 shell，因为新功能被塞进最近的键处理。

他的补救不是再写一条提示，而是人先写架构：具体的接口、消息类型和所有权，然后放进 `CLAUDE.md`，让每次提示都能看见。他写 AI 会走最短路径，人的工作是让最短路径同时是正确路径。这是他准备写进规则文件的句子，不是已测量的遵守率。

## 速度把范围撑大

第三条他称为心理的，也是最危险的。工具一开始只要 GPU 面板。Vibe coding 让每样东西都显得便宜，于是 pods、deployments、services、命令面板、鼠标、contexts、namespaces 都加了进去。这一节在检索中被截断。后面的原则不进入本档。

## 传播，不是讨论串

Mario Zechner（@badlogicgames）2026-05-11 08:03 UTC 帖出该 URL，写道 “recommended reading. don't get confused by the title.” 检索返回大约 1064 赞、67 转帖、18 回复、16 引用、1269 书签。作者 @shvbsle 同日回复：已在文首加 tl;dr；他理想中的结果是自己当扔出 vision.md 的人，AI 交出生产级软件，自己去玩 Minecraft；“we are not there yet.”

HN 讨论串和 Lobsters 上“重写仍是 AI 辅助”的说法，本次没有打开，不引。仓库 README 在检索摘要里写 Go 版已不可维护、Rust 版手写重来，README 全文本次未读，不把摘要升成版本史。
