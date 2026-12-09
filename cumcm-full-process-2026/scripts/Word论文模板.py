# -*- coding: utf-8 -*-
"""期末论文 Word 模板生成器（不需要 LaTeX，只依赖 python-docx）

用法：python Word论文模板.py
输出：当前目录下的 期末论文模板.docx
内容：封面占位 → 摘要/关键词 → 五章正文占位 → 参考文献（GB/T 7714 顺序编码制占位）
格式：A4；正文宋体小四、西文 Times New Roman、1.5 倍行距、首行缩进两字符；
      一级标题黑体三号；页脚居中页码。
注意：课程有格式要求时一律以课程要求为准，生成后在 Word 里调整即可。
依赖：python-docx（pip install python-docx）
"""
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


def style_font(style, ascii_font, east_font, size, bold=False, black=False):
    style.font.name = ascii_font
    style.font.size = Pt(size)
    style.font.bold = bold
    if black:
        style.font.color.rgb = RGBColor(0, 0, 0)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), east_font)


def centered(doc, text, size=12, bold=False, east_font="宋体"):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Pt(0)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), east_font)
    return p


def _border(parent, tag, val, sz):
    el = OxmlElement(tag)
    el.set(qn("w:val"), val)
    if val != "none":
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:color"), "000000")
    parent.append(el)


def add_three_line_table(doc, caption, header, rows):
    """科研论文三线表：顶线/底线粗线 + 表头下栏目线，无竖线"""
    centered(doc, caption, size=10.5, bold=True, east_font="黑体")
    table = doc.add_table(rows=1 + len(rows), cols=len(header))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    borders = OxmlElement("w:tblBorders")
    _border(borders, "w:top", "single", 12)
    _border(borders, "w:bottom", "single", 12)
    for edge in ("w:left", "w:right", "w:insideH", "w:insideV"):
        _border(borders, edge, "none", 0)
    table._tbl.tblPr.append(borders)

    for cell in table.rows[0].cells:
        tc_borders = OxmlElement("w:tcBorders")
        _border(tc_borders, "w:bottom", "single", 6)
        cell._tc.get_or_add_tcPr().append(tc_borders)

    for r, row in enumerate([header] + rows):
        for c, text in enumerate(row):
            p = table.rows[r].cells[c].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Pt(0)
            run = p.add_run(str(text))
            run.font.bold = (r == 0)
    doc.add_paragraph()


def main():
    doc = Document()

    section = doc.sections[0]
    section.page_height, section.page_width = Cm(29.7), Cm(21.0)
    section.top_margin = section.bottom_margin = Cm(2.54)
    section.left_margin = section.right_margin = Cm(3.17)

    normal = doc.styles["Normal"]
    style_font(normal, "Times New Roman", "宋体", 12)  # 小四
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.first_line_indent = Pt(24)  # 两字符
    style_font(doc.styles["Heading 1"], "Times New Roman", "黑体", 16, bold=True, black=True)  # 三号
    style_font(doc.styles["Heading 2"], "Times New Roman", "黑体", 14, bold=True, black=True)  # 四号

    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    footer_p._p.append(fld)

    # ---------- 封面（占位，按课程要求改） ----------
    for _ in range(4):
        doc.add_paragraph()
    centered(doc, "论文题目（居中，二号黑体）", size=22, bold=True, east_font="黑体")
    for _ in range(3):
        doc.add_paragraph()
    for line in ["课程名称：__________", "姓名：__________", "学号：__________",
                 "专业班级：__________", "完成日期：____年__月__日"]:
        centered(doc, line, size=14)
    doc.add_page_break()

    # ---------- 摘要与关键词 ----------
    doc.add_heading("摘  要", level=1)
    doc.add_paragraph("用 200~400 字概括：研究了什么问题、用了什么方法、得到什么结论（含量化结果）。")
    p = doc.add_paragraph()
    p.add_run("关键词：").bold = True
    p.add_run("词1；词2；词3；词4")
    doc.add_page_break()

    # ---------- 正文占位（章节按课程要求增删） ----------
    chapters = [
        ("一、引言", "研究背景与意义；本文要解决的问题；文章结构安排。"),
        ("二、相关概念与理论", "定义、理论依据、文献综述（引用要标注[1]式编号）。"),
        ("三、分析方法与过程", "数据来源 / 研究方法 / 模型或分析框架；有公式、图表在这里给。"),
        ("四、结果与讨论", "摆出量化结果，再分析原因；与已有研究或常识对照，说明局限。"),
        ("五、结论与建议", "回答引言提出的问题；给建议；如实说明不足与改进方向。"),
    ]
    for title, hint in chapters:
        doc.add_heading(title, level=1)
        doc.add_paragraph(f"（{hint}）")
        if title.startswith("四、"):
            add_three_line_table(
                doc,
                "表1 不同方案的结果对比（示例数据，请替换）",
                ["方案", "误差 / m", "耗时 / s", "得分"],
                [["方案 A", "0.168", "12.35", "86.5"],
                 ["方案 B", "0.037", "15.20", "92.3"],
                 ["方案 C", "0.030", "18.74", "90.1"]],
            )

    # ---------- 参考文献（GB/T 7714 顺序编码制占位，只列真实存在的文献） ----------
    doc.add_heading("参考文献", level=1)
    for ref in [
        "[1] 主要责任者. 题名: 其他题名信息[文献类型标志]. 出版地: 出版者, 出版年: 起止页码.",
        "[2] 主要责任者. 题名[J]. 刊名, 年, 卷(期): 起止页码.",
        "[3] 主要责任者. 题名[EB/OL]. (发布日期)[引用日期]. 网址.",
    ]:
        p = doc.add_paragraph(ref)
        p.paragraph_format.first_line_indent = Pt(0)

    out = "期末论文模板.docx"
    doc.save(out)
    print("已生成：", out)
    print("打开后：封面/摘要/各章占位直接替换；目录用 Word「引用 → 目录」自动生成；格式以课程要求为准。")


if __name__ == "__main__":
    main()
