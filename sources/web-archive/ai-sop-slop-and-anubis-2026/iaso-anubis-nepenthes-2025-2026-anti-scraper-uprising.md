---
source_url: "https://xeiaso.net/blog/2025/anubis"
retrieved_at: "2026-11-28"
published_date: "2025-01 至 2026（Anubis 首发于 2025-01，里程碑复盘《Anubis works》发表于 2025-04，Nepenthes 同期于 2025 年初发布）"
author: "Xe Iaso（Anubis 作者）; Aaron / zadzmo.org（Nepenthes 作者）; GNOME / KDE / FFmpeg / Fedora 等开源基础设施维护报告"
edition_note: "基于公开技术博客（xeiaso.net、zadzmo.org）、GitHub 开源仓库说明及 404 Media / LWN / Hacker News 公开技术报道整理的结构化卷宗。严格遵守安全准则：仅研读公开技术原理与社区新闻分析，绝未访问或测试任何受 Anubis 或 tarpit 保护的实例。"
epistemic_tier: "B级"
title: "开源基础设施反 AI 爬虫起义：Xe Iaso 的 `Anubis` 工作量证明防火墙与 `Nepenthes` 迷宫陷阱（2025–2026）"
---

# 机器卫兵对抗机器掠夺者：`Anubis` 与 `Nepenthes` 掀起的开源公地自卫战

## 1. 危机爆发背景：当 `robots.txt` 社会契约彻底破产（2025年初）

2025 年初，全球自托管开源基础设施遭遇了一场前所未有的可用性危机。大批为训练代码与多模态大模型而部署的商业及灰产爬虫，彻底抛弃了维持互联网三十余年秩序的 `robots.txt` 自愿避让协议，对 **GNOME GitLab、KDE Invent、FFmpeg 追踪器、Codeberg、SourceHut、Linux Kernel / Freedesktop 关联镜像与工单系统** 发起每秒数千次的无差别抓取。由于 Git Web 界面动态渲染历史差异（diff）、提交树与搜索结果极耗 CPU，多个核心开源项目服务器频繁陷入瘫痪，维护者被迫紧急下线匿名浏览功能或封禁整片云服务商 IP。

---

## 2. 防御性武器：`Anubis`——给 HTTP 请求重新加上算力门槛

- **作者与核心文献**：独立开发者与技术作家 **Xe Iaso** 于 2025 年 1 月在个人博客发表《Block AI scrapers with Anubis》（`<https://xeiaso.net/blog/2025/anubis>`），并于 2025 年 4 月发表实战总结《Anubis works》；开源仓库托管于 GitHub（TecharoHQ/anubis）。
- **命名隐喻与技术机制**：
  - 以古埃及“称量灵魂之神阿努比斯（Anubis）”命名，用 Go 语言编写为轻量级反向代理中间件；
  - 借鉴反垃圾邮件先驱 **Hashcash** 的思想，对声称自己是现代浏览器（如 User-Agent 含 `Mozilla`）的访问请求下发一段基于现代浏览器特性（ES6 模块、Web Workers，后续版本引入 WebAssembly 加速）的客户端 **SHA-256 工作量证明（Proof-of-Work, PoW）** 算力谜题；
  - 真实人类用户的浏览器只需在后台耗费一两秒算完哈希即可获得签名通行 Cookie；而不具备完整 JS 执行环境的廉价爬虫直接被拒之门外，即便启用无头浏览器（Headless Chrome）强行大规模抓取，其算力与电力成本也会被瞬间拉高至经济上无利可图的水平。
- **席卷开源界的部署潮（2025–2026）**：Anubis 发布后短短数月下载量突破数十万次，被 **GNOME、FFmpeg、KDE 部分基础设施、Codeberg 关联服务、ScummVM、诸多大学开源镜像与独立技术博客** 迅速部署，成为“小型互联网（Small Web）”抵御大模型圈地的事实标准防线（期间亦经历了如 `CVE-2025-24369` 等早期绕过漏洞的攻防修补迭代）。

---

## 3. 进攻性反击：`Nepenthes`（猪笼草）——用马尔可夫迷宫反噬爬虫算力与语料

与 Anubis“验明正身放行人类”的守城逻辑不同，化名“Aaron”的独立系统管理员于 2025 年初在 `zadzmo.org` 发布了更具卢德式反击色彩的恶意爬虫陷阱（Tarpit）——**`Nepenthes`**（以食虫植物“猪笼草”命名）：

1. **反向慢速连接与无限超链接迷宫**：一旦识别出无视 `robots.txt` 闯入禁区的 AI 爬虫，Nepenthes 故意以极慢速度返回动态生成的虚假页面，每个页面内嵌大量指向下一层随机虚拟路径的深层链接；
2. **马尔可夫胡言乱语（Markov Babble）语料污染**：陷阱页面填充由低成本马尔可夫链生成的语法看似通顺、实则毫无逻辑意义的伪文本。缺乏人类判断力的爬虫会在无限死循环迷宫中滞留数日乃至数周，既白白烧光抓取方的代理带宽与存储算力，又将无意义噪声反向注入训练数据集。

## 4. 技术政治学意涵：开放网络的悲剧性内卷

Xe Iaso 本人及众多部署 Anubis 的开源维护者在博文中均表达了强烈的无奈与悲愤：**他们原本是无栅栏开放网络最坚定的信仰者**——为了挡住商业 AI 巨头的掠夺性爬虫，开源社区被迫在原本完全公开的代码仓库门口架设带动漫吉祥物插画的算力关卡，这不可避免地误伤了极简终端浏览器（如 Lynx/curl）、残障辅助阅读器与合法公益归档项目（如 ArchiveTeam）。AI 产业的私人原始积累，以摧毁公共互联网的无摩擦开放性为代价。
