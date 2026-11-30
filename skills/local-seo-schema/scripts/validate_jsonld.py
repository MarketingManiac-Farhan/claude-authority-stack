#!/usr/bin/env python3
"""validate_jsonld.py: check JSON-LD files before delivery.

Usage: python3 validate_jsonld.py file.json [more.json | page.html ...]
Exit 0 = all pass, 2 = problems found, 1 = no files given.
Fails if a file can't be read or isn't UTF-8, a block doesn't parse, an HTML file has no
JSON-LD, a top-level object lacks @context, an item lacks @type, or a TODO_ placeholder is left.
MIT License. Part of claude-authority-stack.
"""
import json, re, sys


def blocks(path, text):
    if path.lower().endswith((".html", ".htm")):
        found = re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, flags=re.S | re.I)
        return [re.sub(r'^\s*//\s*<!\[CDATA\[|//\s*\]\]>\s*$', "", b.strip()) for b in found]
    return [text]


def items_of(obj):
    if isinstance(obj, dict) and "@graph" in obj:
        return obj["@graph"] if isinstance(obj["@graph"], list) else [obj["@graph"]]
    return [obj]


def check(path):
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        return [f"cannot read file ({e.strerror})"]
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return ["not UTF-8"]
    bl = blocks(path, text)
    if not bl:
        return ["no JSON-LD block found in this HTML file"]
    problems = []
    for i, b in enumerate(bl, 1):
        try:
            data = json.loads(b)
        except json.JSONDecodeError as e:
            problems.append(f"block {i}: invalid JSON ({e.msg} at line {e.lineno})"); continue
        tops = data if isinstance(data, list) else [data]
        if not tops or not all(isinstance(t, dict) for t in tops):
            problems.append(f"block {i}: top level must be an object or a non-empty array of objects"); continue
        for t in tops:
            if "@context" not in t:
                problems.append(f"block {i}: an object is missing @context")
            its = items_of(t)
            if not its:
                problems.append(f"block {i}: @graph is empty")
            for it in its:
                if not isinstance(it, dict) or "@type" not in it:
                    problems.append(f"block {i}: an item has no @type")
        left = sorted(set(re.findall(r'TODO_[A-Za-z0-9_:/.\- ()]*', b)))
        if left:
            problems.append(f"block {i}: {len(left)} placeholder(s) left, e.g. {left[:3]}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    bad = 0
    for p in sys.argv[1:]:
        probs = check(p)
        print(("FAIL " if probs else "ok   ") + p)
        for x in probs: print("     " + x)
        bad += bool(probs)
    sys.exit(2 if bad else 0)
