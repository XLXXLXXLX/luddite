---
source_url: "https://daniel.haxx.se/blog/2026/10/22/ignore-the-slop/"
retrieved_at: "2026-11-28"
published_date: "2026-10-22"
author: "Daniel Stenberg"
edition_note: "结构化摘录，不是全文镜像。三篇是他在 daniel.haxx.se 的项目博客，检索日可读。2025 年 Ars 报道与他 2025 年的“AI slop”封禁帖本次没有打开，不引那一批句子，也不把二手标题里的“尚未见到一份有效 AI 安全报告”写入。HN 帖 48537165 只保留链接。数字都是他文中的项目统计，不是独立审计。维护者在场记录；其中暂停受理和公开评级是项目程序，讨论段仍是 B。"
epistemic_tier: "B级"
title: "Daniel Stenberg，2026：curl 的漏洞报告从 slop 变成高量高质量"
---

# 他拒绝用 slop 打发 2026 年的报告

2025 年维护者负担的新闻复述本次不引用。下面三篇是 2026 年他自己的程序和计数。

## 2026-06-15：七月不收漏洞报告

<https://daniel.haxx.se/blog/2026/06/15/curl-summer-of-bliss/>

项目在 2026 年 7 月不接受、也不处理任何漏洞报告，称为 curl summer of bliss。HackerOne 表单从 2026-07-01 00:00 CEST 暂停，2026-08-03 09:00 CEST 恢复。安全邮箱同样不处理。GitHub 的 issue 和 PR 照常开。8.22.0 的发布日因此推到 2026-09-02。付费支持合同除外：合同客户在此期间仍得到服务。没有合同时，紧急问题要到八月才被读到。

他指向自己 2026-05-26 的压力文，写过去大约四个月压力很大，并且不指望洪峰结束。该压力文本次未打开。HN 讨论：<https://news.ycombinator.com/item?id=48537165>，串未读。

这是项目负责人公布的停工，不是行业休假统计。

## 2026-10-22：不能忽略，而且他不再把当前报告叫 slop

<https://daniel.haxx.se/blog/2026/10/22/ignore-the-slop/>

别人让他忽略一切经 AI 之手的漏洞报告。他写做不到：这些报告指出真实问题，有时是漏洞。因为发现者用了 AI 就假装问题不存在，用户不会更安全。

他个人不再把当前报告叫 AI slop：“the reports are typically accurate and correct, even if much too wordy.” Slop 在他这里意味着错误、误导或坏内容。法律上开源项目通常没有必须修复的义务。项目仍要质量记录；其中一些人还卖与“安全的 curl 发布”有关的支持，那是合同义务。

“Since spring 2026 the slop reports are practically gone.” 当前难题他链接到 2026-04-22 的 “high volume, high quality”。近几个月收到数百份漏洞报告，“every single one had AI involved to some extent”。每份报告现在是几百行，解释绕、重复。好报告是人先写一段短说明，再附上全文。模型仍然不擅长判断 bug 和漏洞的界线，以及严重程度；他也写人类报告者同样不擅长。好的变化是复现往往可用，以前这是报告里最难的部分。

评论里有人建议没有三段人写摘要就退回。他回复：报告若指出缺陷或漏洞，写得差也不能当成没有这回事。退回不消除问题。

## 2026-11-18：Anthropic OSS-Scanner 的 45 份

<https://daniel.haxx.se/blog/2026/11/18/curl-on-oss-scanner/>

维护者 Max Dymond 在 10 月底向 OSS-Scanner 提交 PR 1191，项目被纳入。服务由 Anthropic 扫描关键开源仓库。Stenberg 写对方没有正式说明用哪个模型、多久重扫。

2026-11-05 清晨邮件主题：[Anthropic OSS Scanner] Disclosing 45 security vulnerabilities in curl。对方评级 1 个 MEDIUM、44 个 LOW，另有 23 个普通 bug。本篇只评估那 45 个声称的漏洞，23 个普通 bug 当时还没分析。

curl 正在提高 LOW 的门槛，过于离奇或不太可能的问题改标 NONE，称为 just a bug。评估结果：对方的 MEDIUM 被项目看成 LOW，另有 4 个同意，合计 5 个确认，11.1%。45 个里 36 个是 just bugs，3 个甚至不是 bug，1 个完全错误：方向反了，按其补丁去做会引入它所警告的漏洞。

2026 年普通漏洞报告里 “just a bug” 的比例他写大约 43%。这批是 80%。确认率 11% 低于 2026 年他看到的平均。结论是质量高，但太急于称为漏洞；项目自己的门槛也提高了。

41/45 指出了某个问题。写作时还有 11 个已报告的 bug 没处理。补丁有时几乎就是该改的，更常见的是人读过过长的报告再自己写修复。AI 找到的问题往往没有用户撞上，偏理论。若严重程度一直这么轻，他觉得可以重新考虑是否继续参加。

问题标 ANT-2026，他给出 GitHub 搜索链接。评论里 HAProxy 作者警告对方 CLA：永久权利，和许可证对不上。CLA 文本本次未打开，只保留这句反对。

## 和“伪造报告 DDoS”的关系

2026 年春季之后，他公开写下的问题不再是幻觉报告淹没审核，而是准确、冗长、数量大、严重程度判断差。维护者时间仍被占用：一份错误报告浪费的是判断，一份正确但几百行的报告同样要读。这是他的项目经验。不外推到所有漏洞赏金平台。
