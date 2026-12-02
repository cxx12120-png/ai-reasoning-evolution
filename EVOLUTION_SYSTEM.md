# AI 学习递归进化与四层闭环升级体系（Evolution System）

> 目标：打造一套**关机不断电、越学越精炼、实战可验收**的 AI 外部认知与自我升级系统。

## 四层闭环架构

### 第 1 层：双轨输入（Dual-Track Ingestion）
1. **外部顶尖 AI 试错流**：每日云端自动采集 `pequalnp.com` 及 `open-goat/pequalnp-proofs` 等高强度、带机器裁判（Lean 4）与红队对抗的公开数据源。
2. **内部人机实战流**：在日常工程开发、硬件联调、复杂排错与架构评审中暴露出的真实踩坑与纠偏，通过 `/learn` 或直接写入 `knowledge/02_red_team_failure_graveyard.md` 沉淀为私有教材。

### 第 2 层：正反面结构化蒸馏（Structured Distillation）
拒绝流水账，所有输入强制按三大维度提炼：
- **Valid Patterns**（`knowledge/01_valid_reasoning_patterns.md`）：被机器或实测验证有效的拆解与推理范式。
- **Failure Graveyard**（`knowledge/02_red_team_failure_graveyard.md`）：被红队或编译器证伪的逻辑陷阱，强制记录 `错误表象 → 根因 → 前置拦截动作`。
- **Multi-Agent Meta-Workflow**（`knowledge/03_multi_agent_collaboration.md`）：多角色分工、双假设对抗与防沉没成本的协作方法论。

### 第 3 层：三层记忆金字塔与每周精炼压缩（Memory Pyramid）
防止知识库随时间膨胀成噪音堆，实行分层压缩：
1. **日更层（`knowledge/daily/YYYY-MM-DD.md`）**：每日 09:23（北京时间）由 `daily-learn.yml` 自动采集的一手快照与增量事实。
2. **周精炼层（`knowledge/weekly/YYYY-Www.md`）**：每周日 10:15（北京时间）由 `weekly-consolidate.yml` 自动汇总本周 7 天数据、计算量化增速与证伪率、提纯去重。
3. **核心铁律层（`knowledge/CORE_PRINCIPLES.md` + 全局 `SKILL.md`）**：只保留最高频、跨领域最通用的 ≤10 条核心铁律，确保每次开启新对话加载极轻但直觉极强。

### 第 4 层：实战红队验收与负反馈闭环（Red-Team Verification Loop）
每次执行高复杂度任务前，强制对照 `CORE_PRINCIPLES.md` 执行内部红队自检：
1. 目标保真检查（绝不悄悄改弱条件）；
2. 极小边界反例攻击（先找反例再下结论）；
3. 机器校验兜底（能跑脚本/编译/实测就不靠嘴说）；
4. 阶段抬头防沉没成本（长任务中途核对上游目标是否已变）。
