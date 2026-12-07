---
name: ai-reasoning-evolution
description: 在处理复杂逻辑推理、高难度算法/数学证明、系统架构设计、深度排错或需要严格防错自检的任务时激活本技能。它会同步并参考云端自动进化的 AI 推理知识库（正反面经验、红队避坑清单与多智能体协作方法论）。
---

# AI 推理进化与红队自检技能（AI Reasoning Evolution）

本技能连接了你的云端自动学习知识库：
- **本地同步路径**：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution`
- **云端仓库**：`https://github.com/cxx12120-png/ai-reasoning-evolution`（每天由 GitHub Actions 自动从全球 AI 协作攻关项目 `pequalnp.com` / `open-goat/pequalnp-proofs` 采集最新通过验证的证明、红队证伪案例与协作经验并更新）

## 何时使用本技能

当用户交办以下类型的任务时，主动激活本技能：
1. **高复杂度逻辑/算法/数学推导**；
2. **关键系统架构设计、核心代码重构或高风险方案评审**；
3. **难以定位的 Bug 排查或需要严格边界条件验证的任务**；
4. **用户询问“最近云端学到了什么新经验”或要求复盘推理质量时**。

## 核心原则（用户长期要求）

- **每日云端持续学习与每周精炼压缩**：依赖 GitHub Actions 每天北京时间 09:23 自动采集并沉淀最新一手数据，每周日 10:15 自动汇总去重压缩，关机不断档。
- **先拆解过程，再创造性迁移升级**：每次同步最新数据后，拒绝照抄流水账，优先拆解其他 AI 模型的破局机制与翻车根因，跨界提炼原创思维模型与可执行自检规则并反哺到当前任务中。

## 执行步骤

1. **按需同步最新云端知识**（轻量快速，超时 5 秒即跳过不阻塞主任务）：
   ```powershell
   git -C D:\AI_Workspace\Knowledge\ai-reasoning-evolution pull --ff-only
   ```
2. **查阅三层记忆金字塔**（先读极轻内核层，再按需查阅专题库）：
   - **内核铁律层（必读，≤10 条）**：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution\knowledge\CORE_PRINCIPLES.md`
   - 正向拆解与推导范式：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution\knowledge\01_valid_reasoning_patterns.md`
   - 红队翻车与避坑清单：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution\knowledge\02_red_team_failure_graveyard.md`
   - 多智能体协作与自动化校验：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution\knowledge\03_multi_agent_collaboration.md`
   - 周度精炼压缩报告：`D:\AI_Workspace\Knowledge\ai-reasoning-evolution\knowledge\weekly\`
3. **在输出最终方案前执行“内部红队自检（Red Team Check）”**：
   - **目标保真检查**：我解决的是用户真正问的精确命题，还是悄悄改弱了前置条件？
   - **边界与反例攻击**：是否存在极端输入、空值、并发竞态或隐含假设会让结论失效？
   - **可验证兜底**：能否用编译器、单元测试、静态检查或最小复现脚本做“机器级校验”，而不是只靠自然语言自信推断？
   - **分解粒度检查**：大问题是否拆解成了可独立验证的原子步骤，避免一步跨太远导致隐藏漏洞？
