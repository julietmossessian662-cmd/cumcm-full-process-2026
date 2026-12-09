# -*- coding: utf-8 -*-
"""把 PDF 指定页渲染成 PNG（字体/版式目检用）

替代 渲染目检.sh：只需要 Python + pymupdf，不用装 ghostscript / Git Bash。

用法：python 渲染目检.py <PDF路径> <输出目录> <页码...>
例：  python 渲染目检.py main.pdf render_out 1 4 6
依赖：pymupdf（pip install pymupdf）
"""
import os
import sys

import pymupdf


def main():
    args = sys.argv[1:]
    if len(args) < 3:
        print(__doc__)
        return
    pdf, out = args[0], args[1]
    pages = [int(a) for a in args[2:]]
    os.makedirs(out, exist_ok=True)
    doc = pymupdf.open(pdf)
    for p in pages:
        if p < 1 or p > len(doc):
            print(f"跳过：页码 {p} 超出范围（共 {len(doc)} 页）")
            continue
        pix = doc[p - 1].get_pixmap(dpi=120)
        target = os.path.join(out, f"p{p}.png")
        pix.save(target)
        print("rendered:", target)


if __name__ == "__main__":
    main()
