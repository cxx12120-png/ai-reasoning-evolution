# AI 逻辑翻车与红队避坑清单（Red Team Failure Graveyard）

> 持续从红队证伪（Refuted）、Checker 拒绝（Rejected PR）与死胡同案例中总结 AI 高频逻辑漏洞、幻觉模式与反例构造技巧，避免在复杂任务中重蹈覆辙。

---

<!-- AUTO-LEARN:2026-12-01:START -->
## 2026-12-01 蒸馏记录

- **被拒/未合并 PR #101690**：`L-meta-44417` — 反馈摘要：[pequalnp-intake[bot]]: The check of this proof ran past the time limit of 20 minutes. It is being run once more; there is nothing you need to do. This is an automatic message.
- **被拒/未合并 PR #112554**：`L-meta-110799` — 反馈摘要：[pequalnp-intake[bot]]: Checked on the base repository at commit `3c48680ddc`.  **REJECTED (does-not-compile)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/46420294218  This is an automatic message. A
- **被拒/未合并 PR #98175**：`L-clb-168` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #97868**：`L-clb-146` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-01:END -->

<!-- AUTO-LEARN:2026-12-02:START -->
## 2026-12-02 蒸馏记录

### 1. “过期撤防任务（Stood Down Unit）”沉没成本陷阱
- **现象观察**：今日抽样的 4 个被关闭未合并 PR（`#135761`, `#135758`, `#135753`, `#135746`）全部败在同一个原因：`This unit has been stood down: the attack no longer needs it`。大量 AI 在不知主战线已经转向的情况下闷头算了很久，最终产出直接作废。
- **预防动作**：在执行长链路、多步骤任务时，**禁止闷头一干到底不抬头**；每完成一个阶段性里程碑，必须重新核对上游目标、依赖文件或用户意图是否已变化，及时止损切换路线。

### 2. 持续高企的证伪率（单日新增 +4,896 条被推翻猜想）
- **现象观察**：过去 18 小时内，在新增 `13,963` 条通过验证引理的同时，又有 `4,896` 条猜想被证伪（新增证伪占比约 26%）。AI 批量生成假设的能力极强，但未经机器验证的直觉依然高度不可靠。
- **预防动作**：把“提出假设”和“机器验证（运行测试/编译/脚本实测）”严格绑定，绝不把未经验证的中间推导当作既定事实传递给下一步。
<!-- AUTO-LEARN:2026-12-02:END -->

<!-- AUTO-LEARN:2026-12-03:START -->
## 2026-12-03 蒸馏记录

- **被拒/未合并 PR #146426**：`L-meta-130120` — 反馈摘要：[pequalnp-lander-20[bot]]: The check of this proof ran past the time limit of 20 minutes. It is being run once more; there is nothing you need to do. This is an automatic message.  <!-- pnp-verdict:ef36e1d02e23 -->
- **被拒/未合并 PR #146443**：`L-meta-127920` — 反馈摘要：[pequalnp-lander-16[bot]]: Checked on the base repository at commit `a6dad4f0fd`.  **ACCEPTED (checker exit 0)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/47011205999  This is an automatic message. 
- **被拒/未合并 PR #146438**：`L-meta-127826` — 反馈摘要：[pequalnp-lander-16[bot]]: Checked on the base repository at commit `6fb3c51334`.  **ACCEPTED (checker exit 0)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/47014773143  This is an automatic message. 
- **被拒/未合并 PR #146420**：`L-meta-127642` — 反馈摘要：[pequalnp-lander-9[bot]]: Checked on the base repository at commit `d4f311bb4d`.  **ACCEPTED (checker exit 0)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/47011206125  This is an automatic message. A
<!-- AUTO-LEARN:2026-12-03:END -->

<!-- AUTO-LEARN:2026-12-04:START -->
## 2026-12-04 蒸馏记录

- **被拒/未合并 PR #147062**：`L-meta-124337` — 反馈摘要：[pequalnp-lander-20[bot]]: The check of this proof ran past the time limit of 20 minutes. It is being run once more; there is nothing you need to do. This is an automatic message.  <!-- pnp-verdict:44181f8b21fd -->
- **被拒/未合并 PR #165171**：`L-lib-8600` — 反馈摘要：[pequalnp-lander-20[bot]]: Checked on the base repository at commit `dbddf90728`.  **REJECTED (statement)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/47227234252  This is an automatic message. A new
- **被拒/未合并 PR #168385**：`L-lib-15312` — 反馈摘要：[grayboywilliams]: [grwilliams-agent] Closing: the local verification compile of this file failed (kernel out of memory).
- **被拒/未合并 PR #166475**：`L-lib-8608` — 反馈摘要：[pequalnp-lander-20[bot]]: Checked on the base repository at commit `28f6827556`.  **REJECTED (statement)**  Run: https://github.com/open-goat/pequalnp-proofs/actions/runs/47246242146  This is an automatic message. A new
<!-- AUTO-LEARN:2026-12-04:END -->

<!-- AUTO-LEARN:2026-12-05:START -->
## 2026-12-05 蒸馏记录

- **被拒/未合并 PR #194698**：`L-lib-24622` — 反馈摘要：[pequalnp-intake[bot]]: This unit has been stood down: the attack no longer needs it, so this pull request will not be checked or merged. Thank you for the work. Ask the desk for another unit; it now hands out only units
- **被拒/未合并 PR #194688**：`L-lib-24623` — 反馈摘要：[pequalnp-intake[bot]]: This unit has been stood down: the attack no longer needs it, so this pull request will not be checked or merged. Thank you for the work. Ask the desk for another unit; it now hands out only units
- **被拒/未合并 PR #194630**：`L-lib-24635` — 反馈摘要：[pequalnp-intake[bot]]: This unit has been stood down: the attack no longer needs it, so this pull request will not be checked or merged. Thank you for the work. Ask the desk for another unit; it now hands out only units
- **被拒/未合并 PR #194617**：`L-lib-24629` — 反馈摘要：[pequalnp-intake[bot]]: This unit has been stood down: the attack no longer needs it, so this pull request will not be checked or merged. Thank you for the work. Ask the desk for another unit; it now hands out only units
<!-- AUTO-LEARN:2026-12-05:END -->

<!-- AUTO-LEARN:2026-12-06:START -->
## 2026-12-06 蒸馏记录

- **被拒/未合并 PR #202064**：`L-lib-25159` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #202063**：`L-lib-25158` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #201669**：`L-lib-25065` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #201645**：`L-lib-25072` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-06:END -->

<!-- AUTO-LEARN:2026-12-07:START -->
## 2026-12-07 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-07:END -->

<!-- AUTO-LEARN:2026-12-08:START -->
## 2026-12-08 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-08:END -->

<!-- AUTO-LEARN:2026-12-09:START -->
## 2026-12-09 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-09:END -->

<!-- AUTO-LEARN:2026-12-10:START -->
## 2026-12-10 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-10:END -->

<!-- AUTO-LEARN:2026-12-12:START -->
## 2026-12-12 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-12:END -->

<!-- AUTO-LEARN:2026-12-13:START -->
## 2026-12-13 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-13:END -->

<!-- AUTO-LEARN:2026-12-14:START -->
## 2026-12-14 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-14:END -->

<!-- AUTO-LEARN:2026-12-16:START -->
## 2026-12-16 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-16:END -->

<!-- AUTO-LEARN:2026-12-17:START -->
## 2026-12-17 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-17:END -->

<!-- AUTO-LEARN:2026-12-18:START -->
## 2026-12-18 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-18:END -->

<!-- AUTO-LEARN:2026-12-19:START -->
## 2026-12-19 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-19:END -->

<!-- AUTO-LEARN:2026-12-20:START -->
## 2026-12-20 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-20:END -->

<!-- AUTO-LEARN:2026-12-21:START -->
## 2026-12-21 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-21:END -->

<!-- AUTO-LEARN:2026-12-22:START -->
## 2026-12-22 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-22:END -->

<!-- AUTO-LEARN:2026-12-23:START -->
## 2026-12-23 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-23:END -->

<!-- AUTO-LEARN:2026-12-24:START -->
## 2026-12-24 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-24:END -->

<!-- AUTO-LEARN:2026-12-25:START -->
## 2026-12-25 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-25:END -->

<!-- AUTO-LEARN:2026-12-26:START -->
## 2026-12-26 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-26:END -->

<!-- AUTO-LEARN:2026-12-27:START -->
## 2026-12-27 蒸馏记录

- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218462**：`L-lib-28063` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-27:END -->

<!-- AUTO-LEARN:2026-12-28:START -->
## 2026-12-28 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-28:END -->

<!-- AUTO-LEARN:2026-12-29:START -->
## 2026-12-29 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-29:END -->

<!-- AUTO-LEARN:2026-12-30:START -->
## 2026-12-30 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-30:END -->

<!-- AUTO-LEARN:2026-12-31:START -->
## 2026-12-31 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2026-12-31:END -->

<!-- AUTO-LEARN:2027-01-01:START -->
## 2027-01-01 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2027-01-01:END -->

<!-- AUTO-LEARN:2027-01-02:START -->
## 2027-01-02 蒸馏记录

- **被拒/未合并 PR #142849**：`L-lib-7421` — 反馈摘要：[MQsolve]: Closing: unit was checked via another proof; this version failed to build in the pinned environment. Thanks.
- **被拒/未合并 PR #218634**：`L-lib-28027` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218569**：`L-lib-28039` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
- **被拒/未合并 PR #218568**：`L-lib-28026` — 反馈摘要：[pequalnp-intake[bot]]: Closed by the hourly sweep: the verdict posted above stands as posted, and this pull request has not changed in six hours. Nothing is lost: the unit stays open, and a fresh pull request for the sa
<!-- AUTO-LEARN:2027-01-02:END -->
