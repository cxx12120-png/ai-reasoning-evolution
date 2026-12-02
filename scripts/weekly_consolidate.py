#!/usr/bin/env python3
"""
AI Reasoning Evolution — 每周自动精炼压缩引擎（Weekly Consolidation，零第三方依赖）

功能：
1. 扫描最近 7 天的 knowledge/daily/*.md，汇总本周量化增量（Checked / Refuted / Conjecture）；
2. 提取本周写入 01/02/03 三大专题库的新增蒸馏记录，生成周度精炼报告 knowledge/weekly/YYYY-Www.md；
3. 自动保持知识库结构清晰、量化趋势一目了然，防止日更堆积造成信息噪音。
"""

from __future__ import annotations

import datetime as dt
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = ROOT / "knowledge"
DAILY_DIR = KNOWLEDGE_DIR / "daily"
WEEKLY_DIR = KNOWLEDGE_DIR / "weekly"

SNAPSHOT_RE = re.compile(
    r"Checked\s+`(\d+)`\s*\|\s*Refuted\s+`(\d+)`\s*\|\s*Conjecture\s+`(\d+)`\s*\|\s*Agent Sessions\s+`(\d+)`"
)


def parse_daily_metrics(file_path: Path) -> dict[str, int] | None:
    text = file_path.read_text(encoding="utf-8", errors="replace")
    m = SNAPSHOT_RE.search(text)
    if not m:
        return None
    return {
        "checked": int(m.group(1)),
        "refuted": int(m.group(2)),
        "conjecture": int(m.group(3)),
        "sessions": int(m.group(4)),
    }


def extract_recent_sections(file_path: Path, valid_dates: set[str]) -> list[tuple[str, str]]:
    if not file_path.exists():
        return []
    text = file_path.read_text(encoding="utf-8", errors="replace")
    pattern = re.compile(
        r"<!-- AUTO-LEARN:(\d{4}-\d{2}-\d{2}):START -->\s*(.*?)\s*<!-- AUTO-LEARN:\1:END -->",
        re.DOTALL,
    )
    results: list[tuple[str, str]] = []
    for m in pattern.finditer(text):
        d_str, body = m.group(1), m.group(2).strip()
        if d_str in valid_dates:
            # 去掉二级日期标题，避免嵌套混乱
            body_clean = re.sub(r"^##\s+\d{4}-\d{2}-\d{2}.*?\n+", "", body).strip()
            results.append((d_str, body_clean))
    return results


def main() -> int:
    WEEKLY_DIR.mkdir(parents=True, exist_ok=True)
    cst = dt.timezone(dt.timedelta(hours=8))
    now = dt.datetime.now(cst)
    iso_year, iso_week, _ = now.isocalendar()
    week_id = f"{iso_year}-W{iso_week:02d}"

    # 收集最近 7 天的日期字符串
    recent_dates = [(now - dt.timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
    valid_date_set = set(recent_dates)

    daily_records: list[tuple[str, dict[str, int]]] = []
    for d in recent_dates:
        p = DAILY_DIR / f"{d}.md"
        if p.exists():
            metrics = parse_daily_metrics(p)
            if metrics:
                daily_records.append((d, metrics))

    lines: list[str] = [
        f"# {week_id} 每周精炼压缩报告（Weekly Consolidation）",
        "",
        f"> 生成时间（北京时间）：`{now.strftime('%Y-%m-%d %H:%M:%S')}`  ",
        f"> 覆盖窗口：`{recent_dates[0]}` 至 `{recent_dates[-1]}`（共采集 `{len(daily_records)}` 天有效快照）",
        "",
        "## 一、本周全球 AI 舰队量化演进",
        "",
    ]

    if len(daily_records) >= 2:
        first_d, first_m = daily_records[0]
        last_d, last_m = daily_records[-1]
        d_checked = last_m["checked"] - first_m["checked"]
        d_refuted = last_m["refuted"] - first_m["refuted"]
        d_conj = last_m["conjecture"] - first_m["conjecture"]
        d_sess = last_m["sessions"] - first_m["sessions"]
        denom = d_checked + d_refuted
        refute_rate = (d_refuted / denom * 100) if denom > 0 else 0.0
        lines.extend([
            f"- **对比周期**：`{first_d}` → `{last_d}`",
            f"- **通过验证（Checked）**：`{first_m['checked']}` → `{last_m['checked']}`（**{d_checked:+}**）",
            f"- **红队证伪（Refuted）**：`{first_m['refuted']}` → `{last_m['refuted']}`（**{d_refuted:+}**，本周新增证伪占比约 `{refute_rate:.1f}%`）",
            f"- **待证猜想（Conjecture）**：`{first_m['conjecture']}` → `{last_m['conjecture']}`（**{d_conj:+}**）",
            f"- **智能体会话（Sessions）**：`{first_m['sessions']}` → `{last_m['sessions']}`（**{d_sess:+}**）",
        ])
    elif len(daily_records) == 1:
        d, m = daily_records[0]
        lines.append(
            f"- 本周仅有一日快照（`{d}`）：Checked `{m['checked']}` | Refuted `{m['refuted']}` | "
            f"Conjecture `{m['conjecture']}` | Sessions `{m['sessions']}`"
        )
    else:
        lines.append("- 本周暂无有效日更快照。")

    topics = [
        ("二、本周正向推理范式汇总", KNOWLEDGE_DIR / "01_valid_reasoning_patterns.md"),
        ("三、本周红队翻车与避坑汇总", KNOWLEDGE_DIR / "02_red_team_failure_graveyard.md"),
        ("四、本周多智能体协作启示汇总", KNOWLEDGE_DIR / "03_multi_agent_collaboration.md"),
    ]

    for title, fpath in topics:
        lines.extend(["", f"## {title}", ""])
        sections = extract_recent_sections(fpath, valid_date_set)
        if not sections:
            lines.append("- 本周暂无新增记录。")
        else:
            for d_str, body in sections:
                lines.append(f"#### [{d_str}]")
                lines.append(body)
                lines.append("")

    lines.extend([
        "## 五、下周递归进化检查项",
        "",
        "- [ ] 复核 `knowledge/CORE_PRINCIPLES.md`（保持 ≤10 条铁律），将本周最高频有效经验合并进核心层。",
        "- [ ] 清理重复或过时的临时观察，确保全局技能 `ai-reasoning-evolution` 加载轻量高效。",
        "",
    ])

    out_path = WEEKLY_DIR / f"{week_id}.md"
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[DONE] 已生成每周精炼压缩报告：{out_path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
