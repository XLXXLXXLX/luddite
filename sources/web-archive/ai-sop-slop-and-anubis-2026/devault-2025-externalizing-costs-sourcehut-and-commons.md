---
source_url: "https://drewdevault.com/2025/03/17/Please-stop-externalizing-your-costs-directly-into-my-face.html"
retrieved_at: "2026-11-28"
published_date: "2025-03-17"
author: "Drew DeVault"
edition_note: "基于公开检索索引整理的独立开源基础设施维护者个人博客（drewdevault.com）结构化卷宗，非全文镜像。作者 Drew DeVault 系轻量级开源代码托管平台 SourceHut（sr.ht）及编程语言 Hare 创始人。文中工时占比与故障频次系其作为平台直接运维者的第一手运营证言。"
epistemic_tier: "B级"
title: "Drew DeVault（drewdevault.com, 2025-03-17）：《请停止把你们的成本直接外部化到我脸上》与开源公地保卫战"
---

# Drew DeVault：AI 训练爬虫如何把私人资本成本转嫁给独立开源基础设施

## 1. 文献定位

2025 年 3 月 17 日，开源代码托管平台 **SourceHut** 创始人 Drew DeVault 在个人博客发表檄文《Please stop externalizing your costs directly into my face》（`<https://drewdevault.com/2025/03/17/Please-stop-externalizing-your-costs-directly-into-my-face.html>`），成为 2025–2026 年小型开源基础设施维护者控诉商业 AI 公司“数字圈地与成本外部化”的标志性一手文献。

## 2. 现场运维证言：无视契约的分布式掠夺

DeVault 以 SourceHut 一线系统管理员身份披露了商业大模型爬虫对代码托管站的破坏机制：

1. **每周 20% 至 100% 的核心维护工时被防爬吞噬**：在发文前相当长一段时间内，DeVault 每周不得不耗费 **20% 乃至高达 100% 的工作时间** 专门拦截失控的 LLM 抓取流量，导致平台正常的开源功能开发与维护被迫停摆；每周仍因突发爬虫洪峰引发**数十次短暂服务中断（dozens of brief outages per week）**。
2. **专挑高算力动态端点（Expensive Git Endpoints）暴力穷举**：与只缓存静态网页的传统搜索引擎不同，AI 训练爬虫完全无视 `robots.txt` 君子协定，对代码仓库中计算开销极高的动态视图——如逐行历史追溯（`git blame`）、全量提交日志（`git log`）、任意历史版本快照压缩包与差异比对（`diff`）——发起无节制并发请求，瞬间打满后端 CPU 与磁盘 I/O。
3. **类僵尸网络式的反追踪伪装**：爬虫运营方不再使用诚实标识的固定数据中心 IP 与专属 User-Agent，而是租用跨越**数万个子网（tens of thousands of subnets）的轮换住宅代理 IP（rotating residential proxies）**，并随机伪造普通人类浏览器的 User-Agent 字符串，使传统基于 IP 段封禁或速率限制的防火墙彻底失效。

## 3. 历史谱系比照：硅谷对开源公地的三次外部化掠夺

DeVault 将 2025 年的 AI 爬虫危机置于更长时段的技术政治经济学脉络中，指出这是商业机构反复将自身运营成本转嫁给非营利/小型开源公地（commons）的第三次重演：

1. **第一波**：加密货币矿工白嫖开源持续集成（CI）免费算力挖矿，迫使各大开源托管站全面收紧新用户 CI 审批；
2. **第二波**：大型商业模块镜像（如早期部分语言生态全局镜像抓取器）不顾小型自托管服务器负载高频拉取仓库；
3. **第三波（最具破坏性）**：估值百亿乃至千亿美元的 AI 巨头与数据经纪商，为逃避购买合规授权或搭建礼貌限速抓取架构的成本，纵容代理僵尸网络把小型独立 Git 托管站当成免费矿场暴力榨取，迫使 SourceHut 等站点不得不封锁整片云厂商 ASN 甚至考虑引入严苛访问门禁，最终损害开放网络（Open Web）本身的免许可可达性。
