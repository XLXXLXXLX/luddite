---
id: CLM-acemoglu-gitmez-shadmehr-2026-long-run-convergence-to-repression
type: claim
scholar: SCH-acemoglu-daron
work_title: "Automation and Repression"
publication_year: 2026
source_tier: A
local_source_path: "sources/articles/acemoglu_gitmez_shadmehr_2026_automation_and_repression/ch06_automation_and_repression_in_the_long-ru.md#L452-L556"
original_pages: "pp. 29-36 (PDF pp. 31-38); also pp. 3-4 (PDF pp. 5-6)"
targets_cards:
  - THE-task-displacement-and-reinstatement
  - CON-technological-determinism
  - CON-algorithmic-management
debate: DEB-automation-productivity-bandwagon
supports:
  - CLM-acemoglu-restrepo-2019-historical-reinstatement-not-automatic
rebuts: []
qualifies:
  - CLM-acemoglu-johnson-2023-countervailing-powers-shared-prosperity
  - CLM-acemoglu-johnson-2024-endogenous-direction-ai-choice
---

## 核心论断命题（Thesis）
在纳入内生资本积累的连续时间动态经济中，只要起义威胁不是极弱（$\beta > \bar\beta(\infty)$），经济在长期内终将收敛于**镇压体制与全任务自动化**（$s_K \to 1$）——即便社会最初凭借温和再分配维系稳定，一旦资本存量积累越过临界门槛 $\tilde K$，资本主义国家也会从再分配切换为暴力镇压（“草叉终将遭遇枪炮”）；更为关键的是，**即便允许企业同时投资创造新的劳动密集型任务（new tasks），分散市场不仅会对新任务投资不足，而且在资本主义国家最优选择下，镇压门槛与长期收敛至镇压的结论依然丝毫不变**。

## 论证链条与经验依据（Reasoning & Evidence）
1. **连续时间资本积累与双体制动态对比**（`ch06#L32-L447`，`pp. 22–28 / PDF pp. 24–30`）：引入暖光遗赠偏好（$\log C + \phi'\log B$，储蓄/遗赠率 $\phi = \frac{\phi'}{1+\phi'}$，折旧率 $\delta > 0$），资本存量按 $\dot K(t) = \phi A(t) - \delta K(t)$ 演化。在镇压体制下，当 $\phi > \frac{\delta}{1-R}$ 时资本存量无界增长，极限增速为 $\phi(1-R)-\delta$ 且资本份额 $s_K \to 1$（Proposition 8，`ch06#L248-L275`）；在再分配体制下，当 $\phi > \delta/\underline G$ 且 $\alpha \ge \frac{1-\sigma}{\sigma}$ 时，资本存量亦无界增长，但随着 $s_K \to 1$，维稳所需税率攀升至 $\tau^s \to 1/2$，极限增速被压低至 $\frac{\phi}{2} - \delta$（Proposition 9，`ch06#L363-L385`）。
2. **长期收敛定理与体制切换**（`ch06#L452-L556`，`pp. 29–30 / PDF pp. 31–32`，Fig. 7）：在参数满足 $R < 1/\sigma$、$\alpha \ge \frac{1-\sigma}{\sigma}$、$\phi > \max\{\delta/(1-R), \delta/\underline G\}$ 与可行初值 $K(0) > \underline K$ 时（条件于政权存活），**Theorem 1** 将长期轨迹划分为三类：① 若 $\beta \le \bar\beta(\infty)$，经济永留再分配；② 若 $\beta \in (\bar\beta(\infty), \bar\beta(K(0)))$，经济始于再分配，待资本积累触及 $\tilde K$（满足 $\bar\beta(\tilde K) = \beta$）后切换至镇压；③ 若 $\beta > \bar\beta(K(0))$，经济自始至终处于镇压。Remark 7 进一步指出，国家比较的是**期望回报**而非条件存活增速，因此即便再分配下条件存活增速更高，国家仍可能切换至镇压；Remark 8 补充指出，若 AI 监控技术使镇压更具成本效益（压低 $R$，援引 Beraja et al. 2023“AI-tocracy”），收敛至镇压的趋势将被进一步强化（`ch06#L568-L570`, `ch07#L7-L11`）。
3. **引入新劳动密集型任务（New Tasks）的稳健性证明**（`ch07#L12-L472`, `ch08#L7-L11`，`pp. 31–37 / PDF pp. 33–39`）：允许活跃企业选择任务范围 $N_f \ge I$，同时引入遵循 Becker & Murphy (1992) 协调成本的递减对数凹函数 $(q(N))^{\frac{1}{\sigma-1}}$（Assumption 3，`ch07#L59-L67`）。在 $\sigma > 1$ 时证明：
   - **分散市场对新任务投资不足**：企业无视新任务提高劳动份额、降低起义风险的正外部性，导致 $\tilde N^d(I;K) < N^*(I;K)$（Lemma 9，`ch07#L336-L349`，Fig. 8）。
   - **“先做大蛋糕再缩放自动化”与镇压门槛不变性**：因要素份额仅取决于自动化任务占比 $I/N$，资本主义国家在镇压与再分配两种体制下均选择产出最大化任务广度 $\tilde N^Y(K)$ 并按比例设定自动化水平 $\tilde I^r = \tilde N^Y I^r$、$\tilde I^s = \tilde N^Y I^s$（Proposition 10，`ch07#L439-L458`）；由此直接推导出新任务存在时的镇压门槛 $\tilde\beta(K)$ **严格等于**基准模型的 $\bar\beta(K)$（Proposition 11，`ch07#L462-L464`），故 Theorem 1 的长期镇压收敛结论完全不变。

## 原文直引（Verbatim Quote）
> "In summary, our full dynamic model shows that so long as the threat of revolt is not very weak, the economy will ultimately converge to repression and the “pitchforks” will be met with “guns” from the capitalist state. As in the static model, with a weak threat of revolt, low-cost redistribution can significantly reduce the probability of successful revolt. Nonetheless, provided that the threat of revolt is sufficiently strong, as the capital stock grows, society converges to repression. This will be either because repression is chosen from the beginning, or more interestingly, because society starts with redistribution but later switches to repression once the capital stock reaches a certain critical level." `[p. 4 / PDF p. 6, ch01_introduction.md#L134-L141]`

> "In this section, we explore whether the presence of new labor-intensive tasks changes the fundamental complementarity between automation and repression. The short answer is that it does not. The decentralized economy underinvests in new tasks, which can be rectified by the capitalist state. But either way, the complementarity between automation and repression remains, and the economy converges toward repression, provided that the threat of revolt is not very weak." `[p. 31 / PDF p. 33, ch07_new_tasks.md#L22-L27]`

## 语境说明与局限提示
本论断出自论文第 6、7 节，是对 Acemoglu 自身前期“新任务复归效应”与改良主义“重定向技术”框架（Acemoglu & Restrepo 2019; Acemoglu & Johnson 2023, 2024）的重大理论限定：在存在任务协调成本 $q(N)$ 的模型设定下，仅凭内生新任务本身无法抵消资本积累驱动的自动化—镇压互补性。需注意两项技术边界：① Theorem 1 聚焦于“条件于此前未爆发成功起义”的随机路径，并要求储蓄率 $\phi$ 足够高以驱动持续资本积累（若 $\phi$ 过低，经济可能停留在内部稳态 $K_{ss}^r$ 或资本萎缩，见 Proposition 8）；② 第 7 节基准设定假定任务广度扩张受固定协调成本函数 $q(N)$ 约束且无外生持续增长的劳动增进型研发突破，若存在突破协调成本边界的新技术范式（或民主政治重塑研发方向），则超出该扩展模型的静态 $q(N)$ 边界。
