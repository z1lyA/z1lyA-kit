#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""扫描 notes/*.md 的 YAML 头 + 检查 pdf/corpus 实体，生成 index.csv / index.md 并体检。

用法: python build_index.py --root <项目根目录>
"""
import argparse
import csv
import os
import re
import sys

REQUIRED = ["citekey", "title", "year", "journal", "doi", "lang", "region",
            "elements", "scale", "data", "methods", "class", "quality", "verified"]


def parse_front(md_path):
    with open(md_path, encoding="utf-8-sig") as f:
        text = f.read()
    text = text.replace("\r\n", "\n").lstrip("\ufeff")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        data[k.strip()] = v.strip()
    return data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    notes_dir = os.path.join(root, "notes")
    pdf_dir = os.path.join(root, "pdf")
    corpus_dir = os.path.join(root, "corpus")
    out_dir = os.path.join(root, "表格")
    os.makedirs(out_dir, exist_ok=True)

    rows, issues = [], []
    for name in sorted(os.listdir(notes_dir)) if os.path.isdir(notes_dir) else []:
        if not name.endswith(".md"):
            continue
        fm = parse_front(os.path.join(notes_dir, name))
        stem = name[:-3]
        if not fm:
            issues.append("%s: 缺 YAML 头" % name)
            continue
        missing = [k for k in REQUIRED if not fm.get(k)]
        if missing:
            issues.append("%s: 缺字段 %s" % (name, ",".join(missing)))
        has_pdf = os.path.exists(os.path.join(pdf_dir, stem + ".pdf"))
        corpus = os.path.join(corpus_dir, stem + ".txt")
        chars = 0
        if os.path.exists(corpus):
            try:
                with open(corpus, encoding="utf-8") as f:
                    chars = len(f.read())
            except OSError:
                pass
        if not has_pdf and fm.get("verified") == "fulltext":
            issues.append("%s: 标了 fulltext 但没有 PDF" % name)
        if chars and chars < 2000:
            issues.append("%s: corpus 仅 %d 字符（可能扫描件/版面异常）" % (name, chars))
        rows.append({
            "citekey": fm.get("citekey") or stem,
            "title": fm.get("title", ""),
            "year": fm.get("year", ""),
            "journal": fm.get("journal", ""),
            "doi": fm.get("doi", ""),
            "lang": fm.get("lang", ""),
            "region": fm.get("region", ""),
            "elements": fm.get("elements", ""),
            "scale": fm.get("scale", ""),
            "data": fm.get("data", ""),
            "methods": fm.get("methods", ""),
            "class": fm.get("class", ""),
            "quality": fm.get("quality", ""),
            "verified": fm.get("verified", ""),
            "has_pdf": "Y" if has_pdf else "N",
            "corpus_chars": chars,
        })

    if rows:
        csv_path = os.path.join(out_dir, "index.csv")
        with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        md = ["| citekey | year | region | scale | elements | class | verified | pdf | chars |",
              "|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            md.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
                r["citekey"], r["year"], r["region"], r["scale"], r["elements"],
                r["class"], r["verified"], r["has_pdf"], r["corpus_chars"]))
        with open(os.path.join(out_dir, "index.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(md) + "\n")

    print("notes=%d  写入 %s" % (len(rows), os.path.join(out_dir, "index.csv")))
    if issues:
        print("体检发现 %d 条问题：" % len(issues))
        for i in issues:
            print("  - " + i)
    else:
        print("体检：无问题")
    return 0


if __name__ == "__main__":
    sys.exit(main())
