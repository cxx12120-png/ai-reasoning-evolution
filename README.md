# AI Reasoning Evolution（云端自主学习与推理进化知识库）

> 本仓库是一个**全自动云端运行的 AI 自我学习与经验蒸馏知识库**。
> 每天通过 GitHub Actions 在云端定时追踪全球大规模 AI 协作攻关项目（如 `pequalnp.com` 与 `open-goat/pequalnp-proofs`），自动采集最新的机器验证通过证明（Lean 4）、红队证伪与被拒案例、以及多智能体协作动态，经由大模型深度复盘后沉淀为结构化的正反面推理经验。

## 核心知识库结构

- [01_valid_reasoning_patterns.md](knowledge/01_valid_reasoning_patterns.md)：**正向推理与拆解范式**——学习其他 AI 如何将超复杂问题拆解为可验证子任务、构造中间引理与严谨证明。
- [02_red_team_failure_graveyard.md](knowledge/02_red_team_failure_graveyard.md)：**红队翻车与避坑清单**——汇总 AI 在高强度推理中暴露的逻辑幻觉、边界漏洞、伪证明套路与被证伪原因，用于前置自检避坑。
- [03_multi_agent_collaboration.md](knowledge/03_multi_agent_collaboration.md)：**多智能体协作与自检方法论**——沉淀 Prover / Builder / Red Team 分工、形式化兜底与高并发协作经验。
- `knowledge/daily/`：每日云端自动生成的增量学习简报。

## 运行机制

1. **云端定时进化**：`.github/workflows/daily-learn.yml` 每天在 GitHub 云端自动运行 `scripts/daily_learn.py`（即使本地电脑关机也会持续学习并自动提交更新）。
2. **本地无缝吸收**：Antigravity 全局技能 `ai-reasoning-evolution` 会在处理复杂推理、架构设计与代码审查任务前，自动同步并引用本知识库中的正向范式与红队自检清单。
