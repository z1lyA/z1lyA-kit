#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""PDF -> 纯文本，带双栏栏序重排与扫描件 OCR 兜底。

用法:
  python pdf2txt.py --pdf pdf/x.pdf --out corpus/x.txt
  python pdf2txt.py --pdf pdf/x.pdf --out corpus/x.txt --ocr --dpi 200

退出码:
  0 正常
  2 判定为扫描件且未给 --ocr
  3 抽取字符过少（可能版面异常）
"""
import argparse
import os
import sys


def order_blocks(blocks, page_width):
    """blocks: [(x0,y0,x1,y1,text)]，按阅读顺序返回文本。

    双栏判定：单块宽度普遍 < 60% 页宽，且左右两半都有足够内容。
    跨栏块（宽度 > 60% 页宽）单独提到最前，避免栏内混排。
    """
    if not blocks:
        return ""
    wide = [b for b in blocks if (b[2] - b[0]) > 0.6 * page_width]
    narrow = [b for b in blocks if (b[2] - b[0]) <= 0.6 * page_width]

    if not narrow:
        return "\n".join(t.strip() for _, _, _, _, t in wide if t.strip())

    mid = page_width / 2.0
    left = [b for b in narrow if (b[0] + b[2]) / 2.0 < mid]
    right = [b for b in narrow if (b[0] + b[2]) / 2.0 >= mid]

    two_col = (len(left) >= 2 and len(right) >= 2 and
               len(left) + len(right) >= 0.8 * len(narrow))

    if two_col:
        seq = (sorted(wide, key=lambda b: b[1]) +
               sorted(left, key=lambda b: b[1]) +
               sorted(right, key=lambda b: b[1]))
    else:
        seq = sorted(blocks, key=lambda b: (round(b[1] / 6.0), b[0]))
    return "\n".join(b[4].strip() for b in seq if b[4].strip())


def extract_text_layer(path):
    import pymupdf
    doc = pymupdf.open(path)
    out = []
    for page in doc:
        blocks = [(b[0], b[1], b[2], b[3], b[4]) for b in page.get_text("blocks")]
        out.append(order_blocks(blocks, page.rect.width))
    return out, doc.page_count


def extract_ocr(path, dpi=200):
    import pymupdf
    from rapidocr_onnxruntime import RapidOCR

    doc = pymupdf.open(path)
    engine = RapidOCR()
    out = []
    tmp = path + ".page.png"
    for page in doc:
        pix = page.get_pixmap(dpi=dpi)
        pix.save(tmp)
        res, _ = engine(tmp)
        blocks = []
        for box, text, _score in (res or []):
            xs = [p[0] for p in box]
            ys = [p[1] for p in box]
            blocks.append((min(xs), min(ys), max(xs), max(ys), text))
        out.append(order_blocks(blocks, pix.width))
    try:
        os.remove(tmp)
    except OSError:
        pass
    return out, doc.page_count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ocr", action="store_true")
    ap.add_argument("--dpi", type=int, default=200)
    ap.add_argument("--title", default="")
    ap.add_argument("--year", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--citekey", default="")
    a = ap.parse_args()

    if not os.path.exists(a.pdf):
        print("PDF 不存在: %s" % a.pdf, file=sys.stderr)
        return 1

    pages, n = extract_text_layer(a.pdf)
    total = sum(len(p.strip()) for p in pages)
    used_ocr = False

    if total < 200 * max(n, 1) * 0.05:
        if not a.ocr:
            print("判定为扫描件（文字层 %d 字符 / %d 页），需要加 --ocr" % (total, n), file=sys.stderr)
            return 2
        pages, n = extract_ocr(a.pdf, a.dpi)
        total = sum(len(p.strip()) for p in pages)
        used_ocr = True

    citekey = a.citekey or os.path.splitext(os.path.basename(a.pdf))[0]
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write("# %s | %s | %s | %s | %s\n" % (
            citekey, a.title or "-", a.year or "-", a.source or "-",
            "ocr" if used_ocr else "text"))
        for i, p in enumerate(pages, 1):
            f.write("\n===== p.%d =====\n%s\n" % (i, p.strip()))
        f.write("\n# pages=%d chars=%d ocr=%s lowtext=%s\n" % (
            n, total, used_ocr, total < 200 * max(n, 1)))

    print("ok %s  pages=%d chars=%d ocr=%s" % (a.out, n, total, used_ocr))
    return 0 if total >= 200 else 3


if __name__ == "__main__":
    sys.exit(main())
