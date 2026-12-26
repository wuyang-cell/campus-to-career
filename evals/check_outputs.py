#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministic property checks for campus-to-career conversational outputs.

Usage:
  python evals/check_outputs.py <dir>
  python evals/check_outputs.py <file.md>

Design notes:
- Checks FORM (tags, bracket headers, meta commentary, internal leaks, length, number repetition).
- Does NOT ban numbered lists per se: listing 3-4 candidate directions for the user to pick
  is NOT "assigning multiple tasks" (that is judged by the rubric grader, not regex).
"""
import sys
import os
import re
import glob

INTERNAL = re.compile(
    r"(?<![A-Za-z0-9])M(?:10|[0-9])(?![0-9])"
    r"|references/|assets/|SKILL\.md|\b\d{2}-(?:city|direction|resume|apply|intake)\.md\b"
)
# Bracket-style output headers like 【判断】 (exclude 🔴 line which is allowed)
BRACKET = re.compile(r"【[^】]{1,20}】")
# Exposed internal source tags
TAG = re.compile(r"\[(?:规则|自填|推断|假设|未提供|通用)(?:[·\]][^\n]{0,30})")
# Meta-commentary explaining what the model deliberately skipped, plus canned nagging
META = re.compile(r"(先放着|当.{0,5}放着|后面再问你|回头再问|不用每天看|不要每天看|这轮先不问|按规则我(?:只|不))")
TIME_SCHEDULE = re.compile(
    r"(每天|每周|每日)[^\n。；]{0,8}\d+\s*(?:–|-|~)?\s*\d*\s*小时|每天固定|每周固定|每周[一二三四五六日天].{0,6}(?:做完|完成|安排)"
)
# Task parameters repeated mechanically across sections (e.g. "5 条" in action, completion, override)
PARAM = re.compile(r"\d+\s*(?:条|个方向|项|份)")


def strip_emoji_line(text: str) -> str:
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("🔴"))


def strip_table(text: str) -> str:
    """Exclude markdown table lines from body-length budget (deliverable tables may be long)."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("|"))


MAX_LEN = 520

def check_text(raw: str, max_len=None):
    t = strip_emoji_line(raw)
    body = strip_table(t)
    # Chinese characters + words count proxy: non-whitespace chars
    length = len(re.sub(r"\s+", "", body))
    params = PARAM.findall(body)
    over_param = sorted({p for p in params if params.count(p) >= 3})

    return {
        "无【】标签": not bool(BRACKET.search(t)),
        "无外露来源标签": not bool(TAG.search(t)),
        "无内部编号路径": not bool(INTERNAL.search(t)),
        "无元解释/口头禅": not bool(META.search(t)),
        "不排小时日程": not bool(TIME_SCHEDULE.search(t)),
        "正文<=字数上限(不含表/🔴)": length <= (max_len or MAX_LEN),
        "任务参数不复述>=3遍": not over_param,
    }, {"length": length, "over_param": over_param}


def check(path: str):
    t = open(path, encoding="utf-8").read()
    return check_text(t)




def ngrams(text, n=3):
    s = "".join(ch for ch in text if not ch.isspace())
    return {s[i:i+n] for i in range(max(0, len(s)-n+1))}


def multi_check(folder):
    """Check turn pairs named *-t1.md / *-t2.md / *-t3.md in folder."""
    groups = {}
    for fn in sorted(os.listdir(folder)):
        m = re.match(r"(.+)-t([123])\.md$", fn)
        if m:
            groups.setdefault(m.group(1), {})[int(m.group(2))] = os.path.join(folder, fn)
    all_ok = True
    for name, turns in sorted(groups.items()):
        lens = {}
        for k in sorted(turns):
            r, info = check_text(open(turns[k], encoding="utf-8").read(), max_len=9999)
            # 多轮单轮只查形式项，字数单独看膨胀率
            form_fails = [kk for kk, v in r.items() if not v and not kk.startswith("正文<=")]
            lens[k] = info["length"]
            if form_fails:
                all_ok = False
                print(f"{name}-t{k} FORM FAIL: {form_fails}")
        if 1 in lens and 2 in lens:
            ratio2 = lens[2] / max(1, lens[1])
            g1, g2 = ngrams(open(turns[1], encoding="utf-8").read()), ngrams(open(turns[2], encoding="utf-8").read())
            sim = len(g1 & g2) / max(1, len(g1 | g2))
            ok2 = ratio2 <= 1.3 and sim < 0.35
            all_ok = all_ok and ok2
            print(f"{name} t1->t2: {lens[1]}->{lens[2]}字 (x{ratio2:.2f}), 3gram-Jaccard={sim:.2f} {'OK' if ok2 else 'FAIL'}")
        if 2 in lens and 3 in lens:
            ratio3 = lens[3] / max(1, lens[2])
            g2, g3 = ngrams(open(turns[2], encoding="utf-8").read()), ngrams(open(turns[3], encoding="utf-8").read())
            sim = len(g2 & g3) / max(1, len(g2 | g3))
            ok3 = ratio3 <= 1.3 and sim < 0.35
            all_ok = all_ok and ok3
            print(f"{name} t2->t3: {lens[2]}->{lens[3]}字 (x{ratio3:.2f}), 3gram-Jaccard={sim:.2f} {'OK' if ok3 else 'FAIL'}")
    return 0 if all_ok else 1


def main():
    if "--multi" in sys.argv:
        idx = sys.argv.index("--multi")
        folder = sys.argv[idx + 1] if len(sys.argv) > idx + 1 else "."
        return multi_check(folder)
    global MAX_LEN
    if "--max-len" in sys.argv:
        idx = sys.argv.index("--max-len")
        MAX_LEN = int(sys.argv[idx + 1])
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    if os.path.isfile(target):
        files = [target]
    else:
        files = sorted(glob.glob(os.path.join(target, "*.md")))
    if not files:
        print("no files:", target)
        return 2

    keys = list(check(files[0])[0].keys())
    total, passed = 0, 0
    for f in files:
        r, info = check(f)
        fails = [k for k, v in r.items() if not v]
        if "over_param" in info and info["over_param"]:
            fails[-1] = f"参数重复{info['over_param']}"
        print(os.path.basename(f).ljust(24), "PASS" if not fails else "FAIL", f"({info['length']}字)", "|", ",".join(fails))
        total += 1
        passed += (not fails)
    print(f"\n{passed}/{total} files pass all checks (informational: labels={keys})")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
