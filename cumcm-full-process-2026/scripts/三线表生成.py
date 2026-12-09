# -*- coding: utf-8 -*-
r"""CSV 数据 → LaTeX 三线表（booktabs，科研论文样式）

把数据整理成 CSV（第一行表头，第一列通常是名称/类别），一键生成
带 顶线/栏目线/底线、小数点对齐 的 .tex 表格文件。

用法：
  python 三线表生成.py 数据.csv -o 表格.tex --caption "不同方案的结果对比" --label tab:result
  然后在论文正文 \input{表格} 即可（preamble 需已加载 booktabs + siunitx，论文骨架已配好）

规则：
  - 数值列自动用 S 列（小数点对齐），文本列左对齐；
  - 空单元格原样留空；负数支持（自动预留负号宽度）；
  - 仅依赖 Python 标准库。
"""
import argparse
import csv
import os
import re

SPECIALS = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_"}


def esc(text):
    return "".join(SPECIALS.get(ch, ch) for ch in text)


def is_number(text):
    return bool(re.fullmatch(r"[+-]?\d+(\.\d+)?", text.strip()))


def column_format(values):
    """根据该列真实数据计算 siunitx table-format（整数位.小数位，负数预留符号位）"""
    sign = "-" if any(v.strip().startswith("-") for v in values) else ""
    int_max = dec_max = 0
    for v in values:
        v = v.strip().lstrip("+-")
        if "." in v:
            i, d = v.split(".")
            int_max = max(int_max, len(i))
            dec_max = max(dec_max, len(d))
        else:
            int_max = max(int_max, len(v))
    return f"S[table-format={sign}{max(int_max,1)}.{dec_max}]" if dec_max else f"S[table-format={sign}{max(int_max,1)}]"


def main():
    ap = argparse.ArgumentParser(description="CSV → LaTeX 三线表")
    ap.add_argument("csv", help="输入 CSV（第一行表头）")
    ap.add_argument("-o", "--out", default="三线表.tex", help="输出 .tex 文件名")
    ap.add_argument("--caption", default="数据表（请修改标题）")
    ap.add_argument("--label", default="tab:data")
    args = ap.parse_args()

    with open(args.csv, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
    if len(rows) < 2:
        print("CSV 至少需要一行表头 + 一行数据")
        return
    header, data = rows[0], rows[1:]
    ncol = len(header)

    specs = []
    for c in range(ncol):
        col = [r[c] if c < len(r) else "" for r in data]
        numeric = all(is_number(v) for v in col if v.strip())
        specs.append(column_format(col) if numeric else "l")

    lines = [
        "% 由 scripts/三线表生成.py 生成；改数据请改 CSV 后重新生成",
        "\\begin{table}[htbp]",
        "  \\centering",
        f"  \\caption{{{esc(args.caption)}}}",
        f"  \\label{{{args.label}}}",
        "  \\begin{tabular}{" + " ".join(specs) + "}",
        "    \\toprule",
    ]
    lines.append("    " + " & ".join(
        ("{" + esc(h) + "}") if specs[i].startswith("S") else esc(h)
        for i, h in enumerate(header)) + " \\\\")
    lines.append("    \\midrule")
    for r in data:
        cells = [esc(r[c]) if c < len(r) else "" for c in range(ncol)]
        lines.append("    " + " & ".join(cells) + " \\\\")
    lines += ["    \\bottomrule", "  \\end{tabular}", "\\end{table}"]

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("已生成：", args.out)
    print("在正文 \\input{" + args.out.removesuffix(".tex") + "} 即可；列格式：", specs)


if __name__ == "__main__":
    main()
