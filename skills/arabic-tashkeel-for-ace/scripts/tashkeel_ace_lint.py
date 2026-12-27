#!/usr/bin/env python3
"""Lint ACE sung-Arabic lyrics: full diacritization gate (owner 2026-12-27).
Usage: tashkeel_ace_lint.py lyrics.txt [--min 0.95]
Exit 0 = PASS, 1 = fix before generation. Does not diacritize."""
import re, sys
MARKS = set("ًٌٍَُِّْٰ")
LETTER = re.compile(r"[\u0621-\u064A]")
def main():
    path = sys.argv[1]
    min_ratio = float(sys.argv[sys.argv.index("--min")+1]) if "--min" in sys.argv else 0.95
    text = open(path, encoding="utf-8").read()
    errs = []
    if "..." in text or "…" in text: errs.append("ellipsis forbidden")
    if re.search(r"[0-9٠-٩]", text): errs.append("digits must be spelled as sung")
    if re.search(r"ة[\u064B-\u0652]", text): errs.append("ة with a vowel mark: Egyptian sung ة = هاء ساكنة (هْ)")
    total = marked = 0
    for i, ch in enumerate(text):
        if LETTER.match(ch):
            # madd letters ا و ي after a matching vowel need no mark; اللام الشمسية skipped approx
            prev = text[i-1] if i else ""
            if ch == "ا" and prev in "َٰ": continue
            if ch == "و" and prev == "ُ": continue
            if ch == "ي" and prev == "ِ": continue
            total += 1
            nxt = text[i+1:i+3]
            if any(c in MARKS for c in nxt): marked += 1
    ratio = marked/total if total else 0
    print(f"diacritized {marked}/{total} = {ratio:.1%} (min {min_ratio:.0%})")
    if ratio < min_ratio: errs.append("not fully diacritized for singing")
    for n, line in enumerate(text.splitlines(), 1):
        w = line.split()
        if len(w) > 7: errs.append(f"line {n}: {len(w)} words > 7 (one breath per line)")
    for e in errs: print("FAIL:", e)
    print("PASS" if not errs else "FAIL - fix before generation")
    return 1 if errs else 0
if __name__ == "__main__":
    sys.exit(main())
