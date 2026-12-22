#!/usr/bin/env python3
"""Run each case with and without its skill, then grade blind. Needs the `claude` CLI.
usage: run.py [model ...]   (default: haiku sonnet)
The skill arm gets SKILL.md as text: no tools, so scripts and platform files are not tested."""
import json, re, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "You are a marketing assistant. No tools or account access are available in this chat."

LOCK, DONE = threading.Lock(), []

def ask(model, system, prompt):
    cmd = ["claude", "-p", "--model", model, "--system-prompt", system, "--tools", "", "--setting-sources", "",
           "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence"]
    for _ in range(2):
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300, cwd=tempfile.gettempdir())
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
    raise RuntimeError((r.stderr or r.stdout)[-300:])

def verdicts(text, n):
    v = json.loads(re.search(r"\[[^\[\]]*\]", text).group())
    v = [{"true": True, "false": False}.get(x.lower(), x) if isinstance(x, str) else x for x in v]
    assert len(v) == n and all(isinstance(x, bool) for x in v), text
    return v

def one(job):
    model, skill, i, case, with_skill = job
    system = BASE
    if with_skill:
        system += "\n\nFollow this skill:\n" + (ROOT.parent / "skills" / skill / "SKILL.md").read_text()
    answer = ask(model, system, case["query"])
    want = case["expected_behavior"]
    prompt = f"User asked:\n{case['query']}\n\nAnswer:\n{answer}\n\nCriteria:\n" + "\n".join(f"{n}. {w}" for n, w in enumerate(want, 1))
    for attempt in range(3):
        try:
            passed = verdicts(ask("sonnet", "You grade an answer against criteria. Be strict. Reply with only a JSON array of true/false, one per criterion.", prompt), len(want))
            break
        except (AssertionError, AttributeError, ValueError):
            if attempt == 2:
                raise
    row = {"model": model, "skill": skill, "case": i, "with_skill": with_skill, "pass": passed, "answer": answer}
    with LOCK:  # keep finished rows on disk if a later call dies
        DONE.append(row)
        (ROOT / "results.json").write_text(json.dumps(DONE, indent=1))
    return row

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        assert verdicts("ok [true, false]", 2) == [True, False]
        assert verdicts('["false","true"]', 2) == [False, True]
        sys.exit(print("ok"))
    models = sys.argv[1:] or ["haiku", "sonnet"]
    jobs = [(m, f.stem, i, c, w) for m in models for f in sorted(ROOT.glob("*.json")) if f.stem != "results"
            for i, c in enumerate(json.loads(f.read_text())) for w in (False, True)]
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(one, jobs))
    for m in models:
        print(m)
        for s in sorted({r["skill"] for r in rows}) + [None]:
            score = []
            for w in (False, True):
                p = [x for r in rows if r["model"] == m and r["with_skill"] == w and s in (None, r["skill"]) for x in r["pass"]]
                score.append(f"{sum(p)}/{len(p)}")
            print(f"  {s or 'TOTAL':22} without {score[0]:7} with {score[1]}")
