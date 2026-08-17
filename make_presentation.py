"""Generate a simple 4-page defense PPTX for D1 using real evidence.

Run (from the work copy root):
    python make_presentation.py
Output: presentation.pptx
"""

from __future__ import annotations

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

FONT = "微软雅黑"

DARK = RGBColor(0x1F, 0x3B, 0x63)      # deep blue
ACCENT = RGBColor(0xE8, 0x74, 0x3C)    # orange
LIGHT = RGBColor(0xF5, 0xF7, 0xFA)     # light gray-blue
GREY = RGBColor(0x44, 0x44, 0x44)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def set_run(run, text, size, bold=False, color=GREY):
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    # set East-Asian font so Chinese renders correctly
    rPr = run._r.get_or_add_rPr()
    ea = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}ea")
    if ea is None:
        ea = rPr.makeelement(
            "{http://schemas.openxmlformats.org/drawingml/2006/main}ea", {}
        )
        rPr.append(ea)
    ea.set("typeface", FONT)


def add_box(slide, left, top, width, height, fill=LIGHT):
    from pptx.enum.shapes import MSO_SHAPE
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_text(slide, left, top, width, height, lines, anchor=MSO_ANCHOR.TOP):
    """lines: list of (text, size, bold, color, align) tuples per paragraph."""
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    first = True
    for text, size, bold, color, align in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        run = p.add_run()
        set_run(run, text, size, bold, color)
    return box


def header(slide, title, subtitle=""):
    add_box(slide, Inches(0), Inches(0), prs.slide_width, Inches(1.1), fill=DARK)
    add_text(
        slide, Inches(0.5), Inches(0.12), Inches(12.3), Inches(0.7),
        [(title, 30, True, WHITE, PP_ALIGN.LEFT)],
    )
    if subtitle:
        add_text(
            slide, Inches(0.5), Inches(0.72), Inches(12.3), Inches(0.4),
            [(subtitle, 13, False, RGBColor(0xBF, 0xD0, 0xE8), PP_ALIGN.LEFT)],
        )


def footer(slide, page):
    add_text(
        slide, Inches(12.2), Inches(7.05), Inches(1.0), Inches(0.4),
        [(f"{page} / 4", 10, False, GREY, PP_ALIGN.RIGHT)],
    )


def new_slide(title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    header(slide, title, subtitle)
    return slide


prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ---------------- Slide 1 : problem & user ----------------
s = new_slide("模型能否区分“幸存 / 未幸存”？", "D1 · 杨涛 王艺博 · 历史数据教学展项")
add_box(s, Inches(0.6), Inches(1.5), Inches(6.0), Inches(5.3), fill=LIGHT)
add_text(
    s, Inches(0.9), Inches(1.75), Inches(5.4), Inches(4.9),
    [
        ("问题", 20, True, DARK, PP_ALIGN.LEFT),
        ("只用乘客记录信息，模型能否区分历史记录中的“幸存”和“未幸存”？", 16, False, GREY, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("使用者", 20, True, DARK, PP_ALIGN.LEFT),
        ("准备历史展览的博物馆教育团队", 16, False, GREY, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("真实输入", 20, True, DARK, PP_ALIGN.LEFT),
        ("Kaggle train.csv：891 行、12 列真实乘客记录", 16, False, GREY, PP_ALIGN.LEFT),
    ],
)
add_box(s, Inches(6.9), Inches(1.5), Inches(5.8), Inches(5.3), fill=WHITE)
add_text(
    s, Inches(7.2), Inches(1.75), Inches(5.2), Inches(4.9),
    [
        ("任务：二分类", 20, True, DARK, PP_ALIGN.LEFT),
        ("比较多数类基线 vs 固定随机种子随机森林", 15, False, GREY, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("我们最关心的错误", 20, True, DARK, PP_ALIGN.LEFT),
        ("假阴性：真实幸存(1) 却被预测为未幸存(0)", 16, True, ACCENT, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("边界", 20, True, DARK, PP_ALIGN.LEFT),
        ("历史观察分析，不是现代救援工具；", 15, False, GREY, PP_ALIGN.LEFT),
        ("相关 ≠ 因果。", 15, True, ACCENT, PP_ALIGN.LEFT),
    ],
)
footer(s, 1)

# ---------------- Slide 2 : method & baseline ----------------
s = new_slide("方法：固定划分 + 基线 + 候选流水线", "公平、可复查的实验设计")
add_box(s, Inches(0.6), Inches(1.5), Inches(6.0), Inches(5.3), fill=LIGHT)
add_text(
    s, Inches(0.9), Inches(1.7), Inches(5.4), Inches(5.0),
    [
        ("真实数据校验", 20, True, DARK, PP_ALIGN.LEFT),
        ("python train.py --check-data", 14, False, GREY, PP_ALIGN.LEFT),
        ("REAL DATA CHECK PASSED", 16, True, DARK, PP_ALIGN.LEFT),
        ("891 行 · {0:549, 1:342} · Age 缺 177", 14, False, GREY, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("固定划分", 20, True, DARK, PP_ALIGN.LEFT),
        ("种子 42 · 75% 训练 / 25% 留出", 15, False, GREY, PP_ALIGN.LEFT),
        ("测试集 223 人，不参与训练或调参", 15, False, GREY, PP_ALIGN.LEFT),
        ("", 8, False, GREY, PP_ALIGN.LEFT),
        ("特征", 20, True, DARK, PP_ALIGN.LEFT),
        ("Pclass · Sex · Age · SibSp · Parch · Fare · Embarked", 14, False, GREY, PP_ALIGN.LEFT),
    ],
)
add_box(s, Inches(6.9), Inches(1.5), Inches(5.8), Inches(2.5), fill=WHITE)
add_text(
    s, Inches(7.2), Inches(1.7), Inches(5.2), Inches(2.1),
    [
        ("基线：多数类", 20, True, DARK, PP_ALIGN.LEFT),
        ("DummyClassifier(most_frequent)", 15, False, GREY, PP_ALIGN.LEFT),
        ("永远猜最常见的类别“未幸存”", 15, False, GREY, PP_ALIGN.LEFT),
    ],
)
add_box(s, Inches(6.9), Inches(4.3), Inches(5.8), Inches(2.5), fill=WHITE)
add_text(
    s, Inches(7.2), Inches(4.5), Inches(5.2), Inches(2.1),
    [
        ("候选：随机森林流水线", 20, True, DARK, PP_ALIGN.LEFT),
        ("RandomForest(n=100, seed=42)", 15, False, GREY, PP_ALIGN.LEFT),
        ("预处理：中位数/最频繁填充 + OneHot", 15, False, GREY, PP_ALIGN.LEFT),
    ],
)
footer(s, 2)

# ---------------- Slide 3 : key evidence ----------------
s = new_slide("关键证据：同一测试集上的公平比较", "223 人留出集 · 种子 42")
add_box(s, Inches(0.6), Inches(1.5), Inches(12.1), Inches(3.3), fill=LIGHT)

rows_data = [
    ("指标", "基线", "候选", "含义"),
    ("准确率", "0.614", "0.744", "全部预测里猜对的比例"),
    ("幸存者召回率", "0.000", "0.628", "真实幸存者被识别的比例"),
    ("幸存者 F1", "0.000", "0.655", "精确率与召回率的平衡"),
    ("假阴性", "86", "32", "真实幸存→预测未幸存"),
]

tbl_shape = s.shapes.add_table(
    len(rows_data), 4, Inches(0.9), Inches(1.75), Inches(11.5), Inches(2.8)
)
table = tbl_shape.table
table.columns[0].width = Inches(3.0)
table.columns[1].width = Inches(2.2)
table.columns[2].width = Inches(2.2)
table.columns[3].width = Inches(4.1)

for r, row in enumerate(rows_data):
    for c, text in enumerate(row):
        cell = table.cell(r, c)
        cell.margin_top = Pt(4)
        cell.margin_bottom = Pt(4)
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        if r == 0:
            set_run(run, text, 16, True, WHITE)
            cell.fill.solid()
            cell.fill.fore_color.rgb = DARK
        else:
            is_metric = c == 0
            is_bad = c == 1 and r in (2, 3)
            set_run(
                run, text, 15,
                bold=(c == 0),
                color=ACCENT if is_bad else GREY,
            )
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE

add_text(
    s, Inches(0.9), Inches(5.1), Inches(11.5), Inches(1.6),
    [
        ("结论", 18, True, DARK, PP_ALIGN.LEFT),
        ("基线召回率 = 0：86 名真实幸存者全部漏掉，完全找不到幸存者；", 15, False, GREY, PP_ALIGN.LEFT),
        ("候选在同一测试集上召回率 0.628、F1 0.655 → 候选更有用。", 15, False, GREY, PP_ALIGN.LEFT),
    ],
)
footer(s, 3)

# ---------------- Slide 4 : failure, limits, next ----------------
s = new_slide("失败、限制与下一问题", "诚实解释模型错在哪里")
add_box(s, Inches(0.6), Inches(1.5), Inches(6.0), Inches(3.0), fill=LIGHT)
add_text(
    s, Inches(0.9), Inches(1.7), Inches(5.4), Inches(2.6),
    [
        ("真实失败案例", 20, True, DARK, PP_ALIGN.LEFT),
        ("source_row=347 · Davison 夫人", 15, True, ACCENT, PP_ALIGN.LEFT),
        ("三等舱 · 女性 · Age 缺失", 14, False, GREY, PP_ALIGN.LEFT),
        ("真实幸存(1)，被预测未幸存(0) → 假阴性", 15, False, GREY, PP_ALIGN.LEFT),
    ],
)
add_box(s, Inches(6.9), Inches(1.5), Inches(5.8), Inches(3.0), fill=WHITE)
add_text(
    s, Inches(7.2), Inches(1.7), Inches(5.2), Inches(2.6),
    [
        ("限制与边界", 20, True, DARK, PP_ALIGN.LEFT),
        ("只覆盖 891 条历史记录；Age 缺失 177 条", 14, False, GREY, PP_ALIGN.LEFT),
        ("数字来自单次固定划分", 14, False, GREY, PP_ALIGN.LEFT),
        ("相关 ≠ 因果；不是现代救援工具", 14, True, ACCENT, PP_ALIGN.LEFT),
    ],
)
add_box(s, Inches(0.6), Inches(4.8), Inches(12.1), Inches(1.9), fill=WHITE)
add_text(
    s, Inches(0.9), Inches(5.0), Inches(11.5), Inches(1.5),
    [
        ("下一项最小检查", 20, True, DARK, PP_ALIGN.LEFT),
        ("对 Age 缺失做标记或补充后重看召回率；", 15, False, GREY, PP_ALIGN.LEFT),
        ("或用 class_weight 加重假阴性惩罚后再比较基线。", 15, False, GREY, PP_ALIGN.LEFT),
    ],
)
footer(s, 4)

prs.save("presentation.pptx")
print("SAVED presentation.pptx")
