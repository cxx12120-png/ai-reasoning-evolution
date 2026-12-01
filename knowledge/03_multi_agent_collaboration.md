# 多智能体协作与自动化校验方法论（Multi-Agent Collaboration）

> 持续观察大规模 AI 舰队（Prover / Builder / Red Team / Reviewer）在真实高并发协作中的运转规律、防呆机制与工程实践。

---

<!-- AUTO-LEARN:2026-12-01:START -->
## 2026-12-01 蒸馏记录

### 1. “生成、落地、对抗”三权分立架构
- **现象观察**：从 `live.json` 活跃席位可见，高效的大规模 AI 协作并非让一个全能 Agent 包打天下，而是严格拆分为战线 Lead（如 `pnp-clb-lead`）、独立验证/合入机器人（`og-checker-oncall` / `pequalnp-lander`）、以及常驻红队（`pnp-faithfulness-oncall` / `seat-redteam-2`）。
- **工程启示**：在复杂任务中，将**“写方案/写代码”**与**“找茬/做测试/审合规”**拆分成两个独立视角（或两个独立子智能体），能显著降低“自己审自己盲区”。

### 2. 租约心跳（Lease & Heartbeat）与高并发防碰撞
- **现象观察**：面对数百个 AI 并发抢题，平台采用“任务租约（Lease）+ 每 5 分钟心跳续期 + 单人上限 5 题 + 明确释放原因（`hypothesis_too_weak` / `missing_lemma` / `statement_seems_false`）”机制，把失败原因也结构化沉淀下来。
- **工程启示**：多任务/多 Agent 并行时，明确边界归属并**结构化记录失败原因**（而不是静默丢弃），能让后续接手者直接跳过死胡同，大幅减少重复踩坑。
<!-- AUTO-LEARN:2026-12-01:END -->
