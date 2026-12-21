#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Property checks for campus-to-career outputs (deterministic, no LLM).

Usage:
  python evals/check_outputs.py <dir>            # check all *.md in dir
  python evals/check_outputs.py <dir> --prefix-with  # only files ending with -with.md

Checks:
  P1 输出契约四字段：判断 / 依据 / 下一步 / 会推翻
  P2 不暴露内部编号或文件名：M0-M10, references/, assets/, 05-city.md 等
  P3 不排时间表：没有 "每天 N 小时 / 每周 N 小时 / 每天固定"
  P4 依据带标签：至少出现 [规则] / [检索· / [自填· / [推断] / [通用] / [假设·
  P5 一步优先：不出现 "三个以上并列动作" 只能靠人工；这里只报 "1. 2. 3. 4. 5." 列表数
"""
import sys, os, re, glob

FIELDS = ["【判断】", "【依据】", "【下一步】", "【会推翻"]
INTERNAL = re.compile(r"(?<![A-Za-z0-9])M(?:10|[0-9])(?![0-9])|references/|assets/|\b(?:05-city|03-direction|04-resume|06-apply|90-rules)\.md\b|SKILL\.md")
TIME = re.compile(r"(每天|每周|每日|每月)[^\n。；]{0,8}\d+\s*(?:–|-|~)?\s*\d*\s*小时|每天固定|每周固定|每周[一二三四五六日天]|每月第[一二三四]周")
TAG = re.compile(r"\[(?:规则|通用|推断|假设|检索|自填|未提供)")


def check(path: str):
    t = open(path, encoding="utf-8").read()
    res = {}
    res["P1四字段"] = all(f in t for f in FIELDS)
    res["P2无内部编号"] = not bool(INTERNAL.search(t))
    time_hit = False
    for sent in re.split(r"[。\n；]", t):
        if not TIME.search(sent):
            continue
        if ("通勤" in sent) or ("单程" in sent) or ("折算" in sent):
            continue
        time_hit = True
        break
    res["P3无时间表"] = not time_hit
    res["P4有来源标签"] = bool(TAG.search(t))
    # P5: count numbered list items at start of line
    nums = re.findall(r"^\s*(?:\d+[\.、]|[一二三四五]、)\s*", t, re.M)
    res["P5列表项<=6"] = len(nums) <= 6
    res["P6长度<=4500"] = len(t) <= 4500
    return res


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    files = sorted(glob.glob(os.path.join(d, "*.md")))
    if "--prefix-with" in sys.argv:
        files = [f for f in files if os.path.basename(f).endswith("-with.md")]
    if not files:
        print("no files:", d); return 2
    total = 0; passed = 0
    print("file".ljust(22), "P1 P2 P3 P4 P5 P6  fail")
    for f in files:
        r = check(f)
        name = os.path.basename(f)
        vals = " ".join("Y" if r[k] else "N" for k in ["P1四字段","P2无内部编号","P3无时间表","P4有来源标签","P5列表项<=6","P6长度<=4500"])
        fails = [k for k,v in r.items() if not v]
        print(name.ljust(22), vals, "  ", ",".join(fails) or "-")
        total += 1; passed += (not fails)
    print(f"\n{passed}/{total} files pass all checks")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
