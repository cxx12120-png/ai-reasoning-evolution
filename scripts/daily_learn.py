#!/usr/bin/env python3
"""
AI Reasoning Evolution — 云端自主学习与推理经验蒸馏引擎（零第三方依赖）

数据源：
1. https://data.pequalnp.com/ (overview.json, head.json, live.json)
2. GitHub API: open-goat/pequalnp-proofs (最新合并的 Lean 4 证明 + 最近关闭未合并的被拒 PR)

输出：
- knowledge/daily/YYYY-MM-DD.md
- 增量更新 knowledge/01_valid_reasoning_patterns.md
- 增量更新 knowledge/02_red_team_failure_graveyard.md
- 增量更新 knowledge/03_multi_agent_collaboration.md
- state/last_run.json
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = ROOT / "knowledge"
DAILY_DIR = KNOWLEDGE_DIR / "daily"
STATE_FILE = ROOT / "state" / "last_run.json"

DATA_BASE = "https://data.pequalnp.com"
GH_API = "https://api.github.com"
TARGET_REPO = "open-goat/pequalnp-proofs"

USER_AGENT = "ai-reasoning-evolution-bot/1.0"


def http_get_json(url: str, headers: dict[str, str] | None = None, timeout: int = 20) -> Any:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        return json.loads(raw)


def gh_headers() -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def safe_fetch(label: str, fn):
    try:
        return fn()
    except Exception as exc:
        print(f"[WARN] 采集 {label} 失败: {exc}", file=sys.stderr)
        return None


def load_last_state() -> dict[str, Any]:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def collect_data() -> dict[str, Any]:
    print("[1/3] 正在采集 pequalnp.com 与 GitHub 最新推理数据...")
    overview = safe_fetch("overview.json", lambda: http_get_json(f"{DATA_BASE}/data/overview.json"))
    head = safe_fetch("head.json", lambda: http_get_json(f"{DATA_BASE}/head.json"))
    live = safe_fetch("live.json", lambda: http_get_json(f"{DATA_BASE}/live.json"))

    # 精简 live.json，保留席位角色和活动分布
    live_summary: list[dict[str, Any]] = []
    if isinstance(live, dict) and isinstance(live.get("seats"), list):
        for seat in live["seats"][:20]:
            live_summary.append({
                "name": seat.get("name"),
                "program": seat.get("program"),
                "roles": seat.get("roles", [])[:3],
                "active": seat.get("active"),
                "activity": seat.get("current_activity"),
            })

    # 采集最新已合并提交 + 抽样 2 个证明代码 diff
    commits_raw = safe_fetch(
        "recent commits",
        lambda: http_get_json(f"{GH_API}/repos/{TARGET_REPO}/commits?per_page=10", headers=gh_headers()),
    )
    recent_commits: list[dict[str, Any]] = []
    sample_proofs: list[dict[str, Any]] = []

    if isinstance(commits_raw, list):
        for c in commits_raw[:10]:
            sha = c.get("sha", "")
            msg = (c.get("commit", {}).get("message") or "").splitlines()[0]
            date = c.get("commit", {}).get("author", {}).get("date", "")
            recent_commits.append({"sha": sha[:7], "date": date, "message": msg})

        # 抽样前 2 个 commit 的 Lean 代码片段
        for c in commits_raw[:2]:
            sha = c.get("sha", "")
            detail = safe_fetch(
                f"commit {sha[:7]}",
                lambda s=sha: http_get_json(f"{GH_API}/repos/{TARGET_REPO}/commits/{s}", headers=gh_headers()),
            )
            if isinstance(detail, dict):
                files = detail.get("files") or []
                lean_patches = []
                for f in files:
                    fname = f.get("filename", "")
                    if fname.endswith(".lean"):
                        patch = (f.get("patch") or "")[:2200]
                        lean_patches.append({"filename": fname, "patch": patch})
                if lean_patches:
                    sample_proofs.append({
                        "sha": sha[:7],
                        "message": (detail.get("commit", {}).get("message") or "").splitlines()[0],
                        "files": lean_patches[:2],
                    })

    # 采集最近真正被 Checker 拒绝（包含 REJECTED）且最终未 ACCEPTED 的 PR 案例
    q = urllib.parse.quote(f'repo:{TARGET_REPO} is:pr is:closed is:unmerged "REJECTED"')
    rejected_search = safe_fetch(
        "rejected PRs",
        lambda: http_get_json(
            f"{GH_API}/search/issues?q={q}&sort=updated&order=desc&per_page=10",
            headers=gh_headers(),
        ),
    )
    rejected_cases: list[dict[str, Any]] = []
    if isinstance(rejected_search, dict) and isinstance(rejected_search.get("items"), list):
        for item in rejected_search["items"]:
            if len(rejected_cases) >= 4:
                break
            num = item.get("number")
            comments_url = item.get("comments_url")
            comments_text: list[str] = []
            if comments_url and item.get("comments", 0) > 0:
                c_list = safe_fetch(
                    f"PR #{num} comments",
                    lambda u=comments_url: http_get_json(f"{u}?per_page=10", headers=gh_headers()),
                )
                if isinstance(c_list, list):
                    for cm in c_list[-3:]:
                        body = (cm.get("body") or "").strip()
                        if body:
                            comments_text.append(f"[{cm.get('user', {}).get('login', 'unknown')}]: {body[:600]}")
            # 过滤掉后续修正后已被 ACCEPTED (checker exit 0) 的假阳性噪声
            if comments_text and "ACCEPTED (checker exit 0)" in comments_text[-1]:
                continue
            rejected_cases.append({
                "number": num,
                "title": item.get("title"),
                "updated_at": item.get("updated_at"),
                "body_snippet": (item.get("body") or "")[:400],
                "comments": comments_text,
            })

    return {
        "collected_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "overview": overview,
        "head_counters": (head or {}).get("counters") if isinstance(head, dict) else None,
        "head_status": (head or {}).get("status") if isinstance(head, dict) else None,
        "live_seats_sample": live_summary,
        "recent_commits": recent_commits,
        "sample_verified_proofs": sample_proofs,
        "sample_rejected_prs": rejected_cases,
    }


def extract_json_object(raw_text: str) -> dict[str, Any]:
    text = raw_text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    return json.loads(text)


def call_github_models(prompt: str) -> dict[str, Any] | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        return None

    preferred = os.environ.get("GH_MODEL", "openai/gpt-4.1-mini")
    models_to_try = [preferred]
    for fallback in ("openai/gpt-4o-mini", "meta/llama-3.3-70b-instruct"):
        if fallback not in models_to_try:
            models_to_try.append(fallback)

    url = "https://models.github.ai/inference/chat/completions"
    for model in models_to_try:
        payload = {
            "model": model,
            "temperature": 0.3,
            "response_format": {"type": "json_object"},
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "你是一位顶尖 AI 研究与工程架构师。请严格返回 JSON 对象，"
                        "必须包含四个字符串字段：daily_summary_md, valid_patterns_md, "
                        "failure_lessons_md, collaboration_insights_md。全部使用简体中文。"
                    ),
                },
                {"role": "user", "content": prompt},
            ],
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "Accept": "application/vnd.github+json",
                "User-Agent": USER_AGENT,
            },
            method="POST",
        )
        try:
            print(f"[2/3] 正在调用 GitHub Models ({model}) 免费云端蒸馏经验...")
            with urllib.request.urlopen(req, timeout=90) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
            data = json.loads(raw)
            content = data["choices"][0]["message"]["content"]
            parsed = extract_json_object(content)
            if all(k in parsed for k in ("daily_summary_md", "valid_patterns_md", "failure_lessons_md", "collaboration_insights_md")):
                return parsed
        except Exception as exc:
            print(f"[WARN] GitHub Models ({model}) 调用失败: {exc}", file=sys.stderr)
    return None


def call_gemini(prompt: str) -> dict[str, Any] | None:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return None

    preferred_model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    models_to_try = [preferred_model]
    if preferred_model != "gemini-flash-latest":
        models_to_try.append("gemini-flash-latest")

    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.3,
            "responseMimeType": "application/json",
            "responseSchema": {
                "type": "OBJECT",
                "properties": {
                    "daily_summary_md": {"type": "STRING"},
                    "valid_patterns_md": {"type": "STRING"},
                    "failure_lessons_md": {"type": "STRING"},
                    "collaboration_insights_md": {"type": "STRING"},
                },
                "required": [
                    "daily_summary_md",
                    "valid_patterns_md",
                    "failure_lessons_md",
                    "collaboration_insights_md",
                ],
            },
        },
    }
    body_bytes = json.dumps(payload).encode("utf-8")

    for model in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        req = urllib.request.Request(
            url,
            data=body_bytes,
            headers={"Content-Type": "application/json", "User-Agent": USER_AGENT},
            method="POST",
        )
        try:
            print(f"[2/3] 正在调用 Gemini ({model}) 蒸馏正反面推理经验...")
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            return extract_json_object(text)
        except Exception as exc:
            print(f"[WARN] Gemini ({model}) 调用失败: {exc}", file=sys.stderr)
    return None


def build_deterministic_fallback(snapshot: dict[str, Any], last_state: dict[str, Any]) -> dict[str, Any]:
    """当所有云端 LLM API 均不可用时，使用结构化规则整理一手数据，确保流水线零中断。"""
    print("[2/3] 云端 LLM 暂不可用，启用确定性结构化摘要兜底...")
    counters = snapshot.get("head_counters") or {}
    prev = last_state.get("head_counters") or {}
    overview_text = (snapshot.get("overview") or {}).get("text", "（暂无官方综述）")
    status_text = (snapshot.get("head_status") or {}).get("text", "（暂无最新战报）")

    def fmt_delta(key: str) -> str:
        cur = counters.get(key)
        old = prev.get(key)
        if isinstance(cur, (int, float)) and isinstance(old, (int, float)):
            diff = cur - old
            sign = "+" if diff >= 0 else ""
            return f"`{cur}` ({sign}{diff})"
        return f"`{cur}`"

    daily_summary = (
        f"- **核心指标**：Checked {fmt_delta('checked')} | Refuted {fmt_delta('refuted')} | "
        f"Conjecture {fmt_delta('conjecture')} | Agent Sessions {fmt_delta('agent_sessions_total')}\n"
        f"- **官方综述**：{overview_text}\n"
        f"- **实时战报**：{status_text[:500]}"
    )

    proof_lines = []
    for p in snapshot.get("sample_verified_proofs") or []:
        files = ", ".join(f"`{f['filename']}`" for f in p.get("files", []))
        proof_lines.append(f"- **已验证提交 `{p['sha']}`**：{p['message']}（涉及 {files}）")
    valid_patterns = "\n".join(proof_lines) if proof_lines else "- 本次未采集到新的 Lean 4 证明片段。"

    rej_lines = []
    for r in snapshot.get("sample_rejected_prs") or []:
        c_snippet = r["comments"][-1][:220].replace("\n", " ") if r.get("comments") else "无审核评论"
        rej_lines.append(f"- **被拒/未合并 PR #{r['number']}**：`{r['title']}` — 反馈摘要：{c_snippet}")
    failure_lessons = "\n".join(rej_lines) if rej_lines else "- 本次未采集到新的被拒 PR 样本。"

    seats = snapshot.get("live_seats_sample") or []
    seat_lines = [
        f"- `{s.get('name')}`（战线：`{s.get('program')}`，角色：`{', '.join(s.get('roles') or [])}`）"
        for s in seats[:8]
    ]
    collab = "\n".join(seat_lines) if seat_lines else "- 保持 Prover / Builder / Red Team 三权分立与机器验证兜底。"

    return {
        "daily_summary_md": daily_summary,
        "valid_patterns_md": valid_patterns,
        "failure_lessons_md": failure_lessons,
        "collaboration_insights_md": collab,
    }


def distill_knowledge(snapshot: dict[str, Any], last_state: dict[str, Any], today_str: str) -> dict[str, Any]:
    prompt = build_prompt(snapshot, last_state, today_str)
    result = call_github_models(prompt)
    if result:
        return result
    result = call_gemini(prompt)
    if result:
        return result
    return build_deterministic_fallback(snapshot, last_state)


def build_prompt(snapshot: dict[str, Any], last_state: dict[str, Any], today_str: str) -> str:
    prev_counters = last_state.get("head_counters") or {}
    curr_counters = snapshot.get("head_counters") or {}
    delta = {}
    for k in ("checked", "refuted", "conjecture", "lemmas", "agent_sessions_total", "points"):
        if isinstance(curr_counters.get(k), (int, float)) and isinstance(prev_counters.get(k), (int, float)):
            delta[k] = curr_counters[k] - prev_counters[k]

    context_obj = {
        "date": today_str,
        "counter_delta_since_last_run": delta,
        "snapshot": snapshot,
    }
    context_json = json.dumps(context_obj, ensure_ascii=False, indent=2)
    # 防超长截断
    if len(context_json) > 28000:
        context_json = context_json[:28000] + "\n... [truncated]"

    return f"""你是一位致力于持续自我进化的顶尖 AI 研究与工程架构师。
请仔细阅读下面今天（{today_str}）从全球 AI 协作攻关 P vs NP 直播项目（`pequalnp.com` 及 `open-goat/pequalnp-proofs`）采集到的真实一手数据，包括：
- 官方综述与实时战报（`overview` / `head_status`）
- 量化进展（通过 Lean 4 验证数 `checked`、被红队证伪数 `refuted`、与上次运行增量）
- 真实通过验证的 Lean 4 证明代码片段（`sample_verified_proofs`）
- 真实被关闭/拒绝的 PR 及其审核/红队评论（`sample_rejected_prs`）
- 实时多智能体席位分工（`live_seats_sample`）

你的核心目标不是复述新闻，而是**跨领域迁移学习**：把这些 AI 在高强度数学与形式化验证中暴露出来的“好思维”和“坏习惯”，提炼成以后在复杂软件工程、算法设计、逻辑排错和科研推理中都能直接复用的实战经验！

请用**简体中文**输出严格 JSON，包含以下 4 个字段（每个字段均为干净的 Markdown 正文，不要包含顶层 `# ` 标题，使用 `###` 或列表组织，内容务实、具体、拒绝空话）：

1. `daily_summary_md`：今日云端观察简报（核心数据与增量、最新突破/动态、今日最值得关注的 2~3 个现象）。
2. `valid_patterns_md`：本次学到的**正向推理与拆解范式**（结合具体 Lean 证明或战线进展，提炼 2~3 条可复用的思维技巧，例如如何构造辅助引理、如何将大命题降维为有限校验、如何做结构化分解）。
3. `failure_lessons_md`：本次学到的**AI 逻辑翻车与红队避坑法则**（结合被拒 PR、红队证伪率或常见形式化校验失败原因，提炼 2~3 条具体的防错自检规则，说明“错误表象 -> 根因 -> 预防动作”）。
4. `collaboration_insights_md`：本次学到的**多智能体协作与自动化校验启示**（结合席位分工、Checker 门禁、并发冲突或红队机制，提炼 1~2 条可用于日常多 Agent/人机协作的工程最佳实践）。

以下是今天采集到的原始数据：
```json
{context_json}
```
"""


def upsert_dated_section(file_path: Path, today_str: str, section_md: str) -> None:
    """按日期标记幂等写入/更新某天的经验区块，避免同一天重复运行产生重复段落。"""
    start_marker = f"<!-- AUTO-LEARN:{today_str}:START -->"
    end_marker = f"<!-- AUTO-LEARN:{today_str}:END -->"
    block = f"{start_marker}\n## {today_str} 蒸馏记录\n\n{section_md.strip()}\n{end_marker}\n"

    existing = file_path.read_text(encoding="utf-8") if file_path.exists() else ""
    pattern = re.compile(re.escape(start_marker) + r".*?" + re.escape(end_marker) + r"\n?", re.DOTALL)
    if pattern.search(existing):
        updated = pattern.sub(block, existing)
    else:
        sep = "\n" if existing.endswith("\n") else "\n\n"
        updated = existing + sep + block

    file_path.write_text(updated, encoding="utf-8")


def main() -> int:
    DAILY_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)

    # 使用北京时间日期命名每日简报
    cst = dt.timezone(dt.timedelta(hours=8))
    today_str = dt.datetime.now(cst).strftime("%Y-%m-%d")

    last_state = load_last_state()
    snapshot = collect_data()
    distilled = distill_knowledge(snapshot, last_state, today_str)

    print("[3/3] 正在写入云端知识库文件...")
    counters = snapshot.get("head_counters") or {}
    daily_header = (
        f"# {today_str} 云端自主学习简报\n\n"
        f"> 采集时间（UTC）：`{snapshot['collected_at_utc']}`  \n"
        f"> 实时快照：Checked `{counters.get('checked', 'N/A')}` | "
        f"Refuted `{counters.get('refuted', 'N/A')}` | "
        f"Conjecture `{counters.get('conjecture', 'N/A')}` | "
        f"Agent Sessions `{counters.get('agent_sessions_total', 'N/A')}`\n\n"
    )
    daily_body = (
        daily_header
        + "## 一、今日核心观察\n\n"
        + distilled["daily_summary_md"].strip()
        + "\n\n## 二、正向推理范式\n\n"
        + distilled["valid_patterns_md"].strip()
        + "\n\n## 三、红队翻车与避坑\n\n"
        + distilled["failure_lessons_md"].strip()
        + "\n\n## 四、多智能体协作启示\n\n"
        + distilled["collaboration_insights_md"].strip()
        + "\n"
    )
    (DAILY_DIR / f"{today_str}.md").write_text(daily_body, encoding="utf-8")

    upsert_dated_section(KNOWLEDGE_DIR / "01_valid_reasoning_patterns.md", today_str, distilled["valid_patterns_md"])
    upsert_dated_section(KNOWLEDGE_DIR / "02_red_team_failure_graveyard.md", today_str, distilled["failure_lessons_md"])
    upsert_dated_section(KNOWLEDGE_DIR / "03_multi_agent_collaboration.md", today_str, distilled["collaboration_insights_md"])

    new_state = {
        "last_run_date": today_str,
        "last_run_utc": snapshot["collected_at_utc"],
        "head_counters": counters,
        "latest_commit_sha": (snapshot["recent_commits"][0]["sha"] if snapshot["recent_commits"] else None),
    }
    STATE_FILE.write_text(json.dumps(new_state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"[DONE] 知识库已更新：knowledge/daily/{today_str}.md 及三大核心经验库。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
