import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement

# =============================================================================
# CUTE PASTEL COGNITIVE NEUROSCIENCE PALETTE ("Cotton-Candy Cortex")
# =============================================================================
C_BG        = RGBColor(0xFD, 0xF8, 0xF5)  # Warm blush cream canvas
C_BG_LAV    = RGBColor(0xFA, 0xF7, 0xFE)  # Soft lavender-mist canvas
C_BG_MINT   = RGBColor(0xF6, 0xFB, 0xF9)  # Soft mint-cloud canvas
C_WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
C_INK       = RGBColor(0x36, 0x2D, 0x4C)  # Deep readable plum-charcoal
C_MUTED     = RGBColor(0x6B, 0x60, 0x80)  # Soft muted plum
C_LIGHT_TXT = RGBColor(0x8D, 0x82, 0xA3)

LAV_BG      = RGBColor(0xF1, 0xEB, 0xFC)
LAV_BD      = RGBColor(0xBD, 0xAA, 0xE6)
LAV_DK      = RGBColor(0x5A, 0x44, 0x86)

PINK_BG     = RGBColor(0xFD, 0xEA, 0xEF)
PINK_BD     = RGBColor(0xED, 0xA4, 0xB8)
PINK_DK     = RGBColor(0xB5, 0x49, 0x65)

MINT_BG     = RGBColor(0xE6, 0xF6, 0xF0)
MINT_BD     = RGBColor(0x8D, 0xD4, 0xBF)
MINT_DK     = RGBColor(0x2F, 0x7A, 0x66)

PEACH_BG    = RGBColor(0xFE, 0xF1, 0xE5)
PEACH_BD    = RGBColor(0xF2, 0xBC, 0x91)
PEACH_DK    = RGBColor(0xA8, 0x5E, 0x28)

SKY_BG      = RGBColor(0xE8, 0xF2, 0xFC)
SKY_BD      = RGBColor(0x9C, 0xC4, 0xEB)
SKY_DK      = RGBColor(0x36, 0x64, 0x96)

BUTTER_BG   = RGBColor(0xFE, 0xF9, 0xE3)
BUTTER_BD   = RGBColor(0xE8, 0xD1, 0x82)
BUTTER_DK   = RGBColor(0x8E, 0x6F, 0x1E)

BORDER_SOFT = RGBColor(0xE4, 0xDC, 0xEE)

FONT_HEAD   = "Quicksand"
FONT_BODY   = "Lato"

CHARTS = "/home/antigravity/cogneuro_charts"
ASSETS = "/home/antigravity/cogneuro_assets"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
TOTAL_SLIDES = 14

# =============================================================================
# DESIGN HELPERS
# =============================================================================
def set_slide_bg(slide, color=C_BG):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def disable_shadow(shape):
    shape.shadow.inherit = False
    spPr = shape._element.spPr
    effectLst = OxmlElement("a:effectLst")
    spPr.append(effectLst)

def add_orb(slide, x, y, size, color):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(size), Inches(size))
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    disable_shadow(s)
    return s

def add_synapse_ornament(slide, x=11.42, y=0.42):
    bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x + 0.08), Inches(y + 0.09), Inches(1.12), Inches(0.04))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BORDER_SOFT
    bar.line.fill.background()
    disable_shadow(bar)
    dots = [(x, MINT_BD, 0.22), (x + 0.42, SKY_BD, 0.18), (x + 0.80, PINK_BD, 0.22), (x + 1.15, BUTTER_BD, 0.16)]
    for dx, col, sz in dots:
        dy = y + (0.22 - sz) / 2.0
        d = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(dx), Inches(dy), Inches(sz), Inches(sz))
        d.fill.solid()
        d.fill.fore_color.rgb = col
        d.line.color.rgb = C_WHITE
        d.line.width = Pt(1.2)
        disable_shadow(d)

def add_round_rect(slide, x, y, w, h, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.06):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = radius
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    if border is not None:
        s.line.color.rgb = border
        s.line.width = Pt(border_pt)
    else:
        s.line.fill.background()
    disable_shadow(s)
    return s

def add_pill(slide, x, y, w, h, text, fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=9.2, bold=True):
    s = add_round_rect(slide, x, y, w, h, fill=fill, border=border, border_pt=1.0, radius=0.5)
    tf = s.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_BODY
    r.font.size = Pt(font_size)
    r.font.bold = bold
    r.font.color.rgb = text_color
    return s

def add_textbox(slide, x, y, w, h, text, font=FONT_BODY, size=11, bold=False, italic=False,
                color=C_INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.18):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = anchor
    for idx, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        r = p.add_run()
        r.text = line
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb

def add_bullets(slide, x, y, w, h, items, size=10.2, color=C_INK, bullet_color=LAV_DK,
                space_after=6, line_spacing=1.18, bullet_char="✦ "):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, item in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = line_spacing
        rb = p.add_run()
        rb.text = bullet_char
        rb.font.name = FONT_BODY
        rb.font.size = Pt(size)
        rb.font.bold = True
        rb.font.color.rgb = bullet_color
        if isinstance(item, tuple):
            r1 = p.add_run()
            r1.text = item[0]
            r1.font.name = FONT_BODY
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = color
            r2 = p.add_run()
            r2.text = item[1]
            r2.font.name = FONT_BODY
            r2.font.size = Pt(size)
            r2.font.bold = False
            r2.font.color.rgb = color
        else:
            r1 = p.add_run()
            r1.text = item
            r1.font.name = FONT_BODY
            r1.font.size = Pt(size)
            r1.font.color.rgb = color
    return tb

def fit_image(slide, img_path, x, y, max_w, max_h):
    with Image.open(img_path) as im:
        iw, ih = im.size
    aspect = iw / float(ih)
    if aspect > (max_w / float(max_h)):
        w = max_w
        h = max_w / aspect
    else:
        h = max_h
        w = max_h * aspect
    cx = x + (max_w - w) / 2.0
    cy = y + (max_h - h) / 2.0
    return slide.shapes.add_picture(img_path, Inches(cx), Inches(cy), width=Inches(w), height=Inches(h))

def set_cell_border(cell, border_color="E4DCEE", width="8890"):
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        ln = OxmlElement(f"a:{edge}")
        ln.set("w", width)
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        solidFill = OxmlElement("a:solidFill")
        srgbClr = OxmlElement("a:srgbClr")
        srgbClr.set("val", border_color)
        solidFill.append(srgbClr)
        ln.append(solidFill)
        tcPr.append(ln)

def add_pastel_table(slide, x, y, w, h, headers, rows, col_widths=None,
                     header_bg=LAV_DK, header_fg=C_WHITE,
                     row_bg_a=C_WHITE, row_bg_b=RGBColor(0xF9, 0xF6, 0xFD),
                     font_size=9.5, header_size=9.6, col_aligns=None,
                     highlight_rows=None, col_fills=None, header_h=0.38):
    nrows = len(rows) + 1
    ncols = len(headers)
    shape = slide.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = shape.table
    if col_widths:
        for i, cw in enumerate(col_widths):
            tbl.columns[i].width = Inches(cw)
    tbl.rows[0].height = Inches(header_h)
    if len(rows) > 0:
        body_row_h = max(0.24, (h - header_h) / len(rows))
        for r_i in range(len(rows)):
            tbl.rows[r_i + 1].height = Inches(body_row_h)

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = header_bg
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.04)
        cell.margin_bottom = Inches(0.04)
        set_cell_border(cell, "DDD3EC", "9525")
        p = cell.text_frame.paragraphs[0]
        p.alignment = col_aligns[c_idx] if col_aligns else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = str(h_text)
        r.font.name = FONT_BODY
        r.font.size = Pt(header_size)
        r.font.bold = True
        r.font.color.rgb = header_fg

    for r_idx, row in enumerate(rows):
        bg = row_bg_a if r_idx % 2 == 0 else row_bg_b
        row_bold = False
        if highlight_rows and r_idx in highlight_rows:
            bg, row_bold = highlight_rows[r_idx]
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell_bg = bg
            if col_fills and c_idx in col_fills and not (highlight_rows and r_idx in highlight_rows):
                cell_bg = col_fills[c_idx]
            cell.fill.fore_color.rgb = cell_bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            set_cell_border(cell, "E7DFEE", "7620")
            p = cell.text_frame.paragraphs[0]
            p.alignment = col_aligns[c_idx] if col_aligns else PP_ALIGN.LEFT
            p.line_spacing = 1.12
            r = p.add_run()
            r.text = str(val)
            r.font.name = FONT_BODY
            r.font.size = Pt(font_size)
            r.font.bold = row_bold or (c_idx == 0)
            r.font.color.rgb = C_INK
    return shape

def build_header(slide, badge_text, title, subtitle, slide_num,
                 badge_fill=LAV_BG, badge_bd=LAV_BD, badge_txt=LAV_DK, bg_color=C_BG):
    set_slide_bg(slide, bg_color)
    add_orb(slide, -0.55, -0.55, 1.45, RGBColor(0xF6, 0xEE, 0xFC))
    add_orb(slide, 12.45, 6.65, 1.35, RGBColor(0xEA, 0xF6, 0xF1))
    add_synapse_ornament(slide, x=11.42, y=0.42)

    pill_w = max(1.90, len(badge_text) * 0.088 + 0.42)
    add_pill(slide, 0.55, 0.36, pill_w, 0.28, badge_text, fill=badge_fill, border=badge_bd, text_color=badge_txt, font_size=8.8)

    add_textbox(slide, 0.55, 0.68, 10.7, 0.45, title, font=FONT_HEAD, size=22, bold=True, color=C_INK)
    add_textbox(slide, 0.55, 1.12, 12.1, 0.32, subtitle, font=FONT_BODY, size=11.0, color=C_MUTED)

    div = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.55), Inches(1.46), Inches(12.23), Inches(0.015))
    div.fill.solid()
    div.fill.fore_color.rgb = RGBColor(0xEB, 0xE2, 0xF5)
    div.line.fill.background()
    disable_shadow(div)

    add_textbox(slide, 0.55, 7.08, 8.8, 0.26,
                "Cognitive Neuroscience · Predictive Coding & Mismatch Negativity (MMN) Single-Trial LMM",
                font=FONT_BODY, size=8.5, color=C_LIGHT_TXT)
    add_pill(slide, 12.02, 7.05, 0.76, 0.26, f"{slide_num} / {TOTAL_SLIDES}",
             fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=8.5, bold=True)


# =============================================================================
# SLIDE 1 — HERO COVER SLIDE
# =============================================================================
s1 = prs.slides.add_slide(BLANK)
set_slide_bg(s1, C_BG)

add_orb(s1, -0.9, -0.8, 3.2, RGBColor(0xF3, 0xEC, 0xFC))
add_orb(s1, 10.6, -0.7, 3.6, RGBColor(0xE8, 0xF6, 0xF1))
add_orb(s1, 8.5, 5.2, 2.8, RGBColor(0xFD, 0xEC, 0xF0))
add_orb(s1, 0.2, 5.9, 2.2, RGBColor(0xFE, 0xF4, 0xDC))

add_pill(s1, 0.72, 0.76, 2.45, 0.34, "COGNITIVE NEUROSCIENCE", fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=9.3)
add_pill(s1, 3.30, 0.76, 2.18, 0.34, "AUDITORY ODDBALL", fill=MINT_BG, border=MINT_BD, text_color=MINT_DK, font_size=9.3)
add_pill(s1, 5.62, 0.76, 2.15, 0.34, "SINGLE-TRIAL LMM", fill=PINK_BG, border=PINK_BD, text_color=PINK_DK, font_size=9.3)

add_textbox(s1, 0.72, 1.34, 7.20, 1.90,
            "Predictive Coding &\nMismatch Negativity\n(MMN) in the Brain",
            font=FONT_HEAD, size=36, bold=True, color=C_INK, line_spacing=1.12)

add_textbox(s1, 0.72, 3.52, 7.00, 0.96,
            "A Cute & Comprehensive Walkthrough of How Our Brain Computes Auditory Surprises — Comparing Classic ERP Analysis vs. Upgraded Single-Trial Mixed-Effects Modeling (lme4)",
            font=FONT_BODY, size=13.5, color=C_MUTED, line_spacing=1.30)

mini_cards = [
    ("305,000 Rows", "25 Subj × 200 Trials", MINT_BG, MINT_BD, MINT_DK),
    ("I(x) = −log2 P", "Shannon Surprisal", PINK_BG, PINK_BD, PINK_DK),
    ("lme4 + ERP CORE", "Plug & Play Ready", SKY_BG, SKY_BD, SKY_DK),
]
for idx, (m_title, m_sub, bg, bd, dk) in enumerate(mini_cards):
    cx = 0.72 + idx * 2.36
    add_round_rect(s1, cx, 4.76, 2.22, 0.92, fill=bg, border=bd, border_pt=1.4, radius=0.14)
    add_textbox(s1, cx + 0.12, 4.88, 1.98, 0.34, m_title, font=FONT_HEAD, size=13, bold=True, color=dk)
    add_textbox(s1, cx + 0.12, 5.25, 1.98, 0.30, m_sub, font=FONT_BODY, size=10, color=C_INK)

add_round_rect(s1, 0.72, 6.00, 6.94, 0.74, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.2, radius=0.18)
add_textbox(s1, 0.92, 6.10, 6.55, 0.28,
            "Repository: Cognitive-Neuroscience (01_generate_data → 02_analyze_mmn → 03_lmm_mmn)",
            font=FONT_BODY, size=10.2, bold=True, color=C_INK)
add_textbox(s1, 0.92, 6.39, 6.55, 0.25,
            "Author: lutviabdullah  |  Reproducible R Pipeline (seed = 2026 · dplyr, tidyr, ggplot2, lme4, lmerTest)",
            font=FONT_BODY, size=9.4, color=C_MUTED)

# Right Hero Cute Brain with Headphones Card
add_round_rect(s1, 8.10, 0.96, 4.55, 5.62, fill=C_WHITE, border=MINT_BD, border_pt=2.0, radius=0.08)
add_round_rect(s1, 8.28, 1.14, 4.19, 4.46, fill=C_BG, border=None, radius=0.06)
fit_image(s1, f"{ASSETS}/brain_headphones.png", 8.38, 1.24, 3.99, 4.26)
add_textbox(s1, 8.30, 5.74, 4.15, 0.68,
            "Beep... Beep... Beep... BOOP!\nListening to Prediction Errors",
            font=FONT_HEAD, size=13.5, bold=True, color=MINT_DK, align=PP_ALIGN.CENTER, line_spacing=1.20)


# =============================================================================
# SLIDE 2 — THE BIG IDEA: PREDICTIVE CODING & SHANNON SURPRISAL
# =============================================================================
s2 = prs.slides.add_slide(BLANK)
build_header(s2, "01 · COGNITIVE NEUROSCIENCE THEORY",
             "Your Brain Is a Cute Little Prediction Machine!",
             "In Predictive Coding, the auditory cortex constantly forecasts upcoming sounds and fires an MMN error wave when surprised",
             2, badge_fill=PINK_BG, badge_bd=PINK_BD, badge_txt=PINK_DK)

# Top Strip: Cute Auditory Oddball Visual Flow ("Beep, Beep, Beep, BOOP!")
add_round_rect(s2, 0.55, 1.62, 8.35, 1.48, fill=C_WHITE, border=LAV_BD, border_pt=1.4, radius=0.08)
add_pill(s2, 0.74, 1.74, 3.15, 0.26, "AUDITORY ODDBALL STREAM", fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=8.6)

seq_items = [
    ("BEEP", "Standard (80%)", MINT_BG, MINT_BD, MINT_DK),
    ("BEEP", "Standard (80%)", MINT_BG, MINT_BD, MINT_DK),
    ("BEEP", "Standard (80%)", MINT_BG, MINT_BD, MINT_DK),
    ("BOOP!", "Surprise (5%)", PINK_BG, PINK_BD, PINK_DK),
    ("MMN ⚡", "130–220 ms Dip", BUTTER_BG, BUTTER_BD, BUTTER_DK),
]
for i, (t1, t2, bg, bd, dk) in enumerate(seq_items):
    bx = 0.74 + i * 1.62
    add_round_rect(s2, bx, 2.12, 1.40, 0.82, fill=bg, border=bd, border_pt=1.4, radius=0.18)
    add_textbox(s2, bx + 0.04, 2.20, 1.32, 0.34, t1, font=FONT_HEAD, size=13, bold=True, color=dk, align=PP_ALIGN.CENTER)
    add_textbox(s2, bx + 0.04, 2.55, 1.32, 0.28, t2, font=FONT_BODY, size=8.6, color=C_INK, align=PP_ALIGN.CENTER)
    if i < 4:
        add_textbox(s2, bx + 1.40, 2.34, 0.22, 0.30, "→", font=FONT_BODY, size=13, bold=True, color=LAV_DK, align=PP_ALIGN.CENTER)

# Left Bottom: Shannon Surprisal Formula + 3-Condition Table
add_round_rect(s2, 0.55, 3.28, 8.35, 3.58, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.07)
add_pill(s2, 0.76, 3.44, 3.65, 0.28, "SHANNON SURPRISAL:  I(x) = −log₂ P(x)", fill=SKY_BG, border=SKY_BD, text_color=SKY_DK, font_size=9.2)
add_textbox(s2, 4.58, 3.44, 4.15, 0.30,
            "Quantifies information-theoretic surprise in bits",
            font=FONT_BODY, size=9.8, italic=True, color=C_MUTED, anchor=MSO_ANCHOR.MIDDLE)

cond_headers = ["Condition", "P(x)", "Trials / Subj", "Surprisal", "True MMN", "What the Brain Thinks"]
cond_rows = [
    ["Standard",      "0.80 (80%)", "160", "0.322 bits", "0.0 µV",  "\"Yep, expected that.\""],
    ["Deviant Small", "0.15 (15%)", "30",  "2.737 bits", "−2.2 µV", "\"Wait, a little different?\""],
    ["Deviant Large", "0.05 (5%)",  "10",  "4.322 bits", "−4.5 µV", "\"Whoa, didn't see that!\""],
]
add_pastel_table(
    s2, 0.76, 3.86, 7.93, 1.88,
    headers=cond_headers, rows=cond_rows,
    col_widths=[1.38, 1.05, 0.96, 1.04, 0.96, 2.54],
    header_bg=LAV_DK, font_size=9.4, header_size=9.2, header_h=0.38,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
    highlight_rows={0: (MINT_BG, False), 1: (SKY_BG, False), 2: (PINK_BG, True)}
)

add_round_rect(s2, 0.76, 5.90, 7.93, 0.78, fill=PEACH_BG, border=PEACH_BD, border_pt=1.1, radius=0.14)
add_textbox(s2, 0.94, 5.98, 7.58, 0.62,
            "Predictive Coding Hypothesis: As stimulus probability P(x) drops, Shannon Surprisal I(x) rises linearly in bits — driving a proportionally larger negative Mismatch Negativity (MMN) deflection at 130–220 ms over fronto-central cortex.",
            font=FONT_BODY, size=9.6, color=C_INK, line_spacing=1.18)

# Right Mascot Card: Cute Surprised Brain!
add_round_rect(s2, 9.10, 1.62, 3.68, 5.24, fill=C_WHITE, border=PINK_BD, border_pt=1.6, radius=0.08)
fit_image(s2, f"{ASSETS}/surprise_boop.png", 9.32, 1.86, 3.24, 3.05)
add_round_rect(s2, 9.30, 5.08, 3.28, 1.56, fill=PINK_BG, border=PINK_BD, border_pt=1.1, radius=0.10)
add_textbox(s2, 9.44, 5.18, 3.00, 0.30, "3-Step Brain Loop:", font=FONT_HEAD, size=11.5, bold=True, color=PINK_DK)
add_bullets(s2, 9.42, 5.48, 3.04, 1.08, [
    "1. Predict next sound.",
    "2. Match = stay calm.",
    "3. Mismatch = fire MMN!",
], size=9.6, bullet_color=PINK_DK, space_after=3, bullet_char="★ ")


# =============================================================================
# SLIDE 3 — WHAT'S DIFFERENT? TRADITIONAL ERP/OLS VS. UPGRADED LMM WORKFLOW
# =============================================================================
s3 = prs.slides.add_slide(BLANK)
build_header(s3, "02 · WHAT'S DIFFERENT (PEMBAHARUAN)",
             "Classic ERP / OLS vs. Upgraded Predictive Coding LMM",
             "Comprehensive side-by-side breakdown of the 6 major methodological upgrades moving from Script 02 to Script 03 & run_all.R",
             3, badge_fill=MINT_BG, badge_bd=MINT_BD, badge_txt=MINT_DK)

add_pill(s3, 0.55, 1.58, 2.02, 0.30, "DIMENSION", fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=9.0)
add_pill(s3, 2.65, 1.58, 4.55, 0.30, "CLASSIC ANALYSIS (02_analyze_mmn.R / TRADITIONAL)", fill=PINK_BG, border=PINK_BD, text_color=PINK_DK, font_size=9.0)
add_pill(s3, 7.28, 1.58, 5.50, 0.30, "UPGRADED WORKFLOW (03_lmm_mmn.R + run_all.R)", fill=MINT_BG, border=MINT_BD, text_color=MINT_DK, font_size=9.0)

diff_rows = [
    [
        "1. Data Granularity",
        "Collapses 200 trials into 3 averaged means per subject (only 75 summary rows); discards trial-level noise & precision.",
        "Preserves all 5,000 single-trial MMN amplitudes (25 subj × 200 trials) directly inside hierarchical mixed-effects models."
    ],
    [
        "2. Statistical Engine",
        "Paired t-tests + naive OLS lm(mean_uv ~ surprisal) which treats repeated conditions per subject as independent!",
        "Linear Mixed-Effects Models (lme4 + lmerTest) with Satterthwaite df, Wald 95% CIs, ML fixed LRT & REML random LRT."
    ],
    [
        "3. Unbalanced\nTrial Counts",
        "160 Standard vs. 30 Small vs. 10 Large trials receive equal cell weight in lm(), biasing slope (−0.814 µV/bit).",
        "Single-trial LMM automatically weights precision by exact trial count, yielding honest slope (−0.749 µV/bit)."
    ],
    [
        "4. Individual\nDifferences",
        "Assumes every participant shares an identical surprisal slope; individual sensitivity variation becomes residual error.",
        "Explicitly models subject random intercepts & random slopes (1 + surprisal | subject_id) — proven via LRT χ² = 243.94!"
    ],
    [
        "5. Robustness &\nReal EEG Transfer",
        "Fixed to simulated 3-condition CSV; no singular-fit handling, no residual diagnostics, no real-EEG config.",
        "6-line ERP CORE config (Kappenman et al., 2021), auto 2-vs-3+ condition branching, isSingular() fallback & Q-Q checks."
    ],
    [
        "6. Reproducibility\n& Orchestration",
        "Manual script-by-script execution without dependency checks or environment capture.",
        "One-command run_all.R with automated package checker, fixed seed (2026), CSV exports & session_info.txt logging."
    ],
]

add_pastel_table(
    s3, 0.55, 1.96, 12.23, 4.92,
    headers=["Upgrade Area", "Traditional / Baseline Approach", "Upgraded Cognitive Neuroscience Solution"],
    rows=diff_rows,
    col_widths=[2.02, 4.63, 5.58],
    header_bg=MINT_DK, font_size=9.6, header_size=10.0, header_h=0.38,
    col_fills={1: RGBColor(0xFF, 0xF5, 0xF7), 2: RGBColor(0xF2, 0xFB, 0xF7)}
)


# =============================================================================
# SLIDE 4 — PIPELINE ARCHITECTURE & GENERATIVE ERP MODEL (01_generate_data.R)
# =============================================================================
s4 = prs.slides.add_slide(BLANK)
build_header(s4, "03 · ARCHITECTURE & SIMULATION",
             "End-to-End Pipeline & Generative EEG Signal Model",
             "How 01_generate_data.R synthesizes biologically realistic oddball ERPs (305,000 rows) to benchmark classic vs. LMM methods",
             4, badge_fill=SKY_BG, badge_bd=SKY_BD, badge_txt=SKY_DK)

# Top 4-Stage Modular Pipeline Flow
pipe_stages = [
    ("01_generate_data.R", "Synthetic EEG Engine", "25 subj × 200 trials × 61 pts\n→ oddball_predictive_coding.csv", LAV_BG, LAV_BD, LAV_DK),
    ("02_analyze_mmn.R", "Classic ERP & OLS", "Baseline corr, Grand Avg ERP,\nPaired t-tests, lm(), Plots 1–3", SKY_BG, SKY_BD, SKY_DK),
    ("03_lmm_mmn.R", "Single-Trial LMM", "lme4/lmerTest, ML & REML LRT,\nICC/R², Diagnostics, Plots 4–5", MINT_BG, MINT_BD, MINT_DK),
    ("run_all.R", "Reproducible Runner", "Pkg check, sequential run,\nCSV tables + session_info.txt", PEACH_BG, PEACH_BD, PEACH_DK),
]
for i, (fname, title, desc, bg, bd, dk) in enumerate(pipe_stages):
    px = 0.55 + i * 3.10
    add_round_rect(s4, px, 1.62, 2.86, 1.38, fill=bg, border=bd, border_pt=1.5, radius=0.09)
    add_pill(s4, px + 0.14, 1.74, 2.08, 0.25, fname, fill=C_WHITE, border=bd, text_color=dk, font_size=8.3)
    add_textbox(s4, px + 0.14, 2.04, 2.58, 0.30, title, font=FONT_HEAD, size=12.5, bold=True, color=dk)
    add_textbox(s4, px + 0.14, 2.34, 2.58, 0.56, desc, font=FONT_BODY, size=9.0, color=C_INK, line_spacing=1.18)
    if i < 3:
        add_textbox(s4, px + 2.86, 2.12, 0.24, 0.30, "→", font=FONT_BODY, size=16, bold=True, color=LAV_DK, align=PP_ALIGN.CENTER)

# Bottom Left: Generative ERP Equation & Component Table
add_round_rect(s4, 0.55, 3.18, 8.20, 3.68, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.07)
add_pill(s4, 0.76, 3.34, 3.85, 0.28, "GENERATIVE ERP WAVEFORM: build_erp()", fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=9.0)
add_textbox(s4, 0.76, 3.68, 7.78, 0.34,
            "EEG(t) = N1(t) + P2(t) + subj_gain · MMN(t) + subj_base + trial_drift + ε(t)",
            font=FONT_BODY, size=10.8, bold=True, color=LAV_DK)

gen_headers = ["Component", "Peak / Timing", "Amplitude / SD", "Biological & Modeling Role"]
gen_rows = [
    ["N1 Wave",      "100 ms (σ = 22 ms)", "−2.5 µV",          "Early auditory sensory onset (shared across all sounds)"],
    ["P2 Wave",      "180 ms (σ = 30 ms)", "+2.0 µV",          "Sensory/attentional positivity overlapping MMN window"],
    ["MMN Wave",     "170 ms (σ = 35 ms)", "0 / −2.2 / −4.5 µV", "Automatic prediction error scaled by subj_gain ~ N(1.0, 0.25)"],
    ["Baseline Offset", "Constant per trial", "Subj SD 1.2 + Trial 0.5", "Realistic DC offset & slow drift removed by baseline correction"],
    ["Trial Noise ε(t)", "Every 10 ms sample", "N(0, σ = 1.8 µV)",  "Background ongoing EEG noise across −100 to +500 ms (61 pts)"],
]
add_pastel_table(
    s4, 0.76, 4.08, 7.78, 2.60,
    headers=gen_headers, rows=gen_rows,
    col_widths=[1.42, 1.56, 1.62, 3.18],
    header_bg=SKY_DK, font_size=8.9, header_size=9.0, header_h=0.34,
    highlight_rows={2: (PINK_BG, True)}
)

# Bottom Right: Cute EEG Cap Mascot Card
add_round_rect(s4, 8.95, 3.18, 3.83, 3.68, fill=C_WHITE, border=SKY_BD, border_pt=1.6, radius=0.08)
fit_image(s4, f"{ASSETS}/eeg_cap.png", 9.15, 3.30, 3.43, 2.52)
add_round_rect(s4, 9.14, 5.92, 3.45, 0.76, fill=SKY_BG, border=SKY_BD, border_pt=1.0, radius=0.14)
add_textbox(s4, 9.24, 6.00, 3.25, 0.60,
            "61 timepoints (−100 to +500 ms, 10 ms step) × 5,000 trials = 305,000 EEG samples (seed = 2026).",
            font=FONT_BODY, size=9.1, bold=True, color=SKY_DK, align=PP_ALIGN.CENTER, line_spacing=1.18)


# =============================================================================
# SLIDE 5 — SIGNAL PREPROCESSING & ERP BEST PRACTICES
# =============================================================================
s5 = prs.slides.add_slide(BLANK)
build_header(s5, "04 · EEG PREPROCESSING",
             "Baseline Correction, Grand Averaging & EEG Conventions",
             "Essential signal-processing steps that turn noisy raw voltage into clean, trustworthy event-related potentials",
             5, badge_fill=LAV_BG, badge_bd=LAV_BD, badge_txt=LAV_DK)

# 3 Vertical Pastel Pillars
pillars = [
    ("STEP 1 · SINGLE-TRIAL", "Pre-Stimulus Baseline\nCorrection (−100 to 0 ms)", MINT_BG, MINT_BD, MINT_DK, [
        ("How It Works: ", "For every (subject, condition, trial), compute mean voltage in −100..0 ms and subtract it from the entire epoch."),
        ("Why It's Critical: ", "Cancels slow DC electrode drift (subj_base + trial_drift) before averaging or modeling."),
        ("Real-Data Ready: ", "03_lmm_mmn.R exposes DO_BASELINE (TRUE/FALSE) and BASE_START (−100 or −200 ms for ERP CORE)."),
    ]),
    ("STEP 2 · TWO-STAGE", "Hierarchical Grand\nAveraging & Diff Waves", SKY_BG, SKY_BD, SKY_DK, [
        ("Stage A (Within-Subject): ", "Average trials within each (subject × condition × time) first so subjects contribute equally."),
        ("Stage B (Across Subjects): ", "Compute Grand Mean & SE = SD / √25 across participants — never across raw pooled trials!"),
        ("Per-Subject Difference Wave: ", "Compute (Deviant − Standard) per subject first, giving accurate within-subject SE ribbons."),
    ]),
    ("STEP 3 · CONVENTION", "Why Is Negative Voltage\nPlotted UP in EEG?", PINK_BG, PINK_BD, PINK_DK, [
        ("Classic EEG Tradition: ", "Early electrophysiology amplifiers were wired so negative potentials deflected upward (scale_y_reverse())."),
        ("Intuitive MMN Visual: ", "Mismatch Negativity (MMN) appears as a tall upward peak around 170 ms — instantly recognizable to cognitive neuroscientists!"),
        ("Target Analysis Window: ", "Mean amplitude extracted across 130–220 ms (configurable to 125–225 ms for ERP CORE)."),
    ]),
]

for i, (tag, title, bg, bd, dk, bullets) in enumerate(pillars):
    px = 0.55 + i * 4.14
    add_round_rect(s5, px, 1.66, 3.94, 4.18, fill=bg, border=bd, border_pt=1.5, radius=0.08)
    add_pill(s5, px + 0.18, 1.84, 2.05, 0.27, tag, fill=C_WHITE, border=bd, text_color=dk, font_size=8.4)
    add_textbox(s5, px + 0.18, 2.20, 3.58, 0.58, title, font=FONT_HEAD, size=14.2, bold=True, color=dk, line_spacing=1.14)
    add_bullets(s5, px + 0.16, 2.86, 3.62, 2.82, bullets, size=9.8, bullet_color=dk, space_after=8)

# Bottom Summary Ribbon
add_round_rect(s5, 0.55, 6.02, 12.23, 0.84, fill=BUTTER_BG, border=BUTTER_BD, border_pt=1.3, radius=0.10)
add_textbox(s5, 0.78, 6.12, 11.78, 0.64,
            "Why Baseline Correction Explains Low Intercept ICC (0.015): Subtracting each trial's −100..0 ms mean removes ~98% of static subject baseline offsets (subj_base), isolating clean evoked prediction-error variance for the LMM random slopes!",
            font=FONT_BODY, size=10.2, bold=True, color=BUTTER_DK, line_spacing=1.22)


# =============================================================================
# SLIDE 6 — ANALYSIS 1: GRAND-AVERAGE ERP WAVEFORMS
# =============================================================================
s6 = prs.slides.add_slide(BLANK)
build_header(s6, "05 · ERP ANALYSIS (PART 1)",
             "Grand-Average ERP Waveforms Across Conditions",
             "Clear separation emerges specifically inside the 130–220 ms MMN window while early N1 (~100 ms) remains aligned",
             6, badge_fill=MINT_BG, badge_bd=MINT_BD, badge_txt=MINT_DK)

# Left: Pastel English ERP Waveform Plot
add_round_rect(s6, 0.55, 1.62, 7.62, 5.24, fill=C_WHITE, border=MINT_BD, border_pt=1.5, radius=0.07)
fit_image(s6, f"{CHARTS}/01_erp_waveforms_en.png", 0.66, 1.72, 7.40, 5.04)

# Right: 3 Structured Neurophysiology Cards
add_round_rect(s6, 8.36, 1.62, 4.42, 1.68, fill=MINT_BG, border=MINT_BD, border_pt=1.4, radius=0.08)
add_pill(s6, 8.54, 1.76, 2.55, 0.26, "1. STANDARD (80% · 0.32 BITS)", fill=C_WHITE, border=MINT_BD, text_color=MINT_DK, font_size=8.4)
add_textbox(s6, 8.54, 2.10, 4.06, 1.08,
            "Shows clean early N1 negativity (~100 ms, −2.5 µV) followed by a prominent P2 positivity dipping downward (~180 ms, +2.0 µV). Mean 130–220 ms amplitude: +1.19 µV.",
            font=FONT_BODY, size=9.6, color=C_INK, line_spacing=1.20)

add_round_rect(s6, 8.36, 3.44, 4.42, 1.62, fill=SKY_BG, border=SKY_BD, border_pt=1.4, radius=0.08)
add_pill(s6, 8.54, 3.58, 2.85, 0.26, "2. DEVIANT SMALL (15% · 2.74 BITS)", fill=C_WHITE, border=SKY_BD, text_color=SKY_DK, font_size=8.4)
add_textbox(s6, 8.54, 3.92, 4.06, 1.02,
            "An intermediate negative MMN wave cancels out the P2 positivity around 170 ms, shifting the 130–220 ms response upward by −1.62 µV relative to Standard.",
            font=FONT_BODY, size=9.6, color=C_INK, line_spacing=1.20)

add_round_rect(s6, 8.36, 5.20, 4.42, 1.66, fill=PINK_BG, border=PINK_BD, border_pt=1.4, radius=0.08)
add_pill(s6, 8.54, 5.34, 2.85, 0.26, "3. DEVIANT LARGE (5% · 4.32 BITS)", fill=C_WHITE, border=PINK_BD, text_color=PINK_DK, font_size=8.4)
add_textbox(s6, 8.54, 5.68, 4.06, 1.06,
            "Rare surprise triggers a dramatic upward negative deflection peaking at ~170 ms (−3.31 µV shift vs. Standard), confirming graded sensitivity to auditory surprise.",
            font=FONT_BODY, size=9.6, color=C_INK, line_spacing=1.20)


# =============================================================================
# SLIDE 7 — ANALYSIS 2: DIFFERENCE WAVEFORMS & PAIRED T-TESTS
# =============================================================================
s7 = prs.slides.add_slide(BLANK)
build_header(s7, "05 · ERP ANALYSIS (PART 2)",
             "Difference Waves & Paired t-Tests: Pure Prediction Error",
             "Subtracting Standard from Deviant per participant isolates the N1/P2-free MMN peak (~170 ms) with massive effect sizes",
             7, badge_fill=LAV_BG, badge_bd=LAV_BD, badge_txt=LAV_DK)

# Left: Difference Waveform Plot
add_round_rect(s7, 0.55, 1.62, 7.38, 5.24, fill=C_WHITE, border=LAV_BD, border_pt=1.5, radius=0.07)
fit_image(s7, f"{CHARTS}/02_difference_wave_en.png", 0.66, 1.72, 7.16, 5.04)

# Right Top: Exact Paired t-test Results Table
add_round_rect(s7, 8.12, 1.62, 4.66, 2.55, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.07)
add_pill(s7, 8.30, 1.76, 3.15, 0.27, "PAIRED T-TESTS (130–220 MS, df = 24)", fill=LAV_BG, border=LAV_BD, text_color=LAV_DK, font_size=8.6)

tt_headers = ["Contrast", "t-stat", "p-value", "Cohen's d"]
tt_rows = [
    ["Deviant Small\nvs. Standard", "−20.87", "6.81e-17", "−4.17"],
    ["Deviant Large\nvs. Standard", "−21.63", "3.02e-17", "−4.33"],
]
add_pastel_table(
    s7, 8.30, 2.16, 4.30, 1.82,
    headers=tt_headers, rows=tt_rows,
    col_widths=[1.48, 0.86, 1.04, 0.92],
    header_bg=LAV_DK, font_size=9.5, header_size=9.2, header_h=0.36,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    highlight_rows={0: (PEACH_BG, True), 1: (LAV_BG, True)}
)

# Right Bottom: Scientific Interpretation Card
add_round_rect(s7, 8.12, 4.34, 4.66, 2.52, fill=PEACH_BG, border=PEACH_BD, border_pt=1.4, radius=0.08)
add_pill(s7, 8.30, 4.48, 2.75, 0.27, "WHY SUBTRACTION WORKS", fill=C_WHITE, border=PEACH_BD, text_color=PEACH_DK, font_size=8.6)
add_bullets(s7, 8.30, 4.84, 4.30, 1.90, [
    ("Flat Pre-100 ms & Post-260 ms: ", "Difference waves stay right at 0 µV outside 130–220 ms, proving N1 & P2 cancel cleanly!"),
    ("Dose-Response Peak (~170 ms): ", "Deviant Large peaks roughly 2× deeper than Deviant Small (−4.5 vs. −2.2 µV true signal)."),
    ("Limitation of Paired t-Tests: ", "Only tests 2 conditions at a time and ignores trial-count imbalance — motivating regression & LMM!"),
], size=9.4, bullet_color=PEACH_DK, space_after=6)


# =============================================================================
# SLIDE 8 — ANALYSIS 3: SURPRISAL REGRESSION (CLASSIC OLS & ITS LIMITS)
# =============================================================================
s8 = prs.slides.add_slide(BLANK)
build_header(s8, "06 · PREDICTIVE CODING REGRESSION",
             "Shannon Surprisal vs. MMN: Naive OLS & Its Limitation",
             "Subject-averaged linear regression confirms strong linear scaling with surprisal — but reveals why single-trial LMM is needed",
             8, badge_fill=PEACH_BG, badge_bd=PEACH_BD, badge_txt=PEACH_DK)

# Left: Surprisal Regression Plot
add_round_rect(s8, 0.55, 1.62, 7.22, 5.24, fill=C_WHITE, border=LAV_BD, border_pt=1.5, radius=0.07)
fit_image(s8, f"{CHARTS}/03_surprisal_regression_en.png", 0.66, 1.72, 7.00, 5.04)

# Right Top: Exact OLS lm() Output Table
add_round_rect(s8, 7.96, 1.62, 4.82, 2.45, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.07)
add_pill(s8, 8.14, 1.76, 3.45, 0.27, "OLS MODEL: lm(mean_uv ~ surprisal, n = 75)", fill=SKY_BG, border=SKY_BD, text_color=SKY_DK, font_size=8.6)

ols_headers = ["Term", "Estimate", "SE", "t (df=73)", "p-value"]
ols_rows = [
    ["(Intercept)", "+1.551 µV", "0.110", "+14.07", "< 2e-16"],
    ["surprisal",   "−0.814 µV/bit", "0.037", "−21.84", "< 2e-16"],
]
add_pastel_table(
    s8, 8.14, 2.14, 4.46, 1.24,
    headers=ols_headers, rows=ols_rows,
    col_widths=[1.02, 1.08, 0.64, 0.84, 0.88],
    header_bg=SKY_DK, font_size=8.8, header_size=8.8, header_h=0.34,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    highlight_rows={1: (LAV_BG, True)}
)
add_textbox(s8, 8.14, 3.48, 4.46, 0.48,
            "Model Fit:  R² = 0.8673  ·  Adj. R² = 0.8655  ·  F(1, 73) = 477.1  ·  RSE = 0.531 µV",
            font=FONT_BODY, size=9.2, bold=True, color=LAV_DK)

# Right Bottom: Critical Methodological Problem Box
add_round_rect(s8, 7.96, 4.22, 4.82, 2.64, fill=PINK_BG, border=PINK_BD, border_pt=1.5, radius=0.08)
add_pill(s8, 8.14, 4.36, 3.25, 0.27, "WHY OLS ALONE IS NOT ENOUGH!", fill=C_WHITE, border=PINK_BD, text_color=PINK_DK, font_size=8.6)
add_bullets(s8, 8.14, 4.72, 4.46, 2.02, [
    ("1. Independence Violated: ", "Each subject contributes 3 correlated rows — violating OLS i.i.d. assumptions."),
    ("2. Ignores 160 : 30 : 10 Imbalance: ", "Look at the wider spread in Deviant Large (only 10 trials/subj)! OLS weights all 3 cells equally, overestimating slope (−0.814 vs. true LMM −0.749)."),
    ("3. Hides Individual Sensitivity: ", "Cannot test whether brains differ in prediction-error gain!"),
], size=9.4, bullet_color=PINK_DK, space_after=6)


# =============================================================================
# SLIDE 9 — ANALYSIS 4: SINGLE-TRIAL LMM MODEL SELECTION (03_lmm_mmn.R)
# =============================================================================
s9 = prs.slides.add_slide(BLANK)
build_header(s9, "07 · HIERARCHICAL LMM SELECTION",
             "Single-Trial Linear Mixed-Effects Modeling (n = 5,000)",
             "Rigorous nested likelihood-ratio testing (ML for fixed effects, REML for random effects) confirms both surprisal & random slopes",
             9, badge_fill=MINT_BG, badge_bd=MINT_BD, badge_txt=MINT_DK)

# Left Column: Model A (Categorical Contrasts) + ML vs REML Rule
add_round_rect(s9, 0.55, 1.62, 5.75, 2.92, fill=C_WHITE, border=SKY_BD, border_pt=1.4, radius=0.07)
add_pill(s9, 0.74, 1.76, 3.85, 0.27, "[A] CATEGORICAL LMM: mean_uv ~ condition + (1|id)", fill=SKY_BG, border=SKY_BD, text_color=SKY_DK, font_size=8.4)
add_textbox(s9, 0.74, 2.10, 5.38, 0.26, "Compatible with both 3-level Oddball & 2-level ERP CORE datasets:", font=FONT_BODY, size=9.3, color=C_MUTED)

mc_headers = ["Fixed Effect (Ref: Standard)", "Est (µV)", "SE", "t-val", "p-value"]
mc_rows = [
    ["(Intercept) [Standard]", "+1.190", "0.024", "+49.41", "< 2e-16"],
    ["Deviant_Small − Std",    "−1.616", "0.032", "−50.12", "< 2e-16"],
    ["Deviant_Large − Std",    "−3.307", "0.053", "−62.60", "< 2e-16"],
]
add_pastel_table(
    s9, 0.74, 2.40, 5.38, 1.56,
    headers=mc_headers, rows=mc_rows,
    col_widths=[1.92, 0.86, 0.72, 0.88, 1.00],
    header_bg=SKY_DK, font_size=8.9, header_size=8.7, header_h=0.34,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    highlight_rows={1: (SKY_BG, False), 2: (PINK_BG, True)}
)
add_textbox(s9, 0.74, 4.06, 5.38, 0.36,
            "Random Intercept SD = 0.102 µV  ·  Residual SD = 0.810 µV  ·  REML = 12,133.4",
            font=FONT_BODY, size=8.9, bold=True, color=SKY_DK)

# Left Bottom: Statistical Best Practice Box (ML vs REML)
add_round_rect(s9, 0.55, 4.70, 5.75, 2.16, fill=LAV_BG, border=LAV_BD, border_pt=1.4, radius=0.08)
add_pill(s9, 0.74, 4.84, 3.15, 0.27, "STATISTICAL BEST PRACTICE IN 03_lmm_mmn.R", fill=C_WHITE, border=LAV_BD, text_color=LAV_DK, font_size=8.5)
add_bullets(s9, 0.74, 5.20, 5.38, 1.54, [
    ("Fixed-Effect LRT uses REML = FALSE (ML): ", "Mandatory when comparing models with different fixed terms (m0_ml vs. m1_ml)."),
    ("Random-Effect LRT uses REML = TRUE, refit = FALSE: ", "Provides unbiased variance-component comparisons when testing random slopes (m1_reml vs. m2_reml)."),
    ("Satterthwaite Degrees of Freedom: ", "Via lmerTest for accurate p-values on hierarchical EEG data."),
], size=9.3, bullet_color=LAV_DK, space_after=5)

# Right Column: [B] Nested LRT Model Selection Ladder
add_round_rect(s9, 6.50, 1.62, 6.28, 5.24, fill=C_WHITE, border=MINT_BD, border_pt=1.5, radius=0.07)
add_pill(s9, 6.70, 1.76, 4.35, 0.27, "[B] PREDICTIVE CODING LMM MODEL SELECTION LADDER", fill=MINT_BG, border=MINT_BD, text_color=MINT_DK, font_size=8.6)

# Step 1 LRT Table
add_textbox(s9, 6.70, 2.12, 5.88, 0.28, "Test 1 — Does Shannon Surprisal Improve Fit? (ML LRT, REML = FALSE)", font=FONT_HEAD, size=11.0, bold=True, color=C_INK)
lrt1_rows = [
    ["m0_ml: 1 + (1 | id)",             "3", "16,008", "16,028", "—",      "—"],
    ["m1_ml: surprisal + (1 | id)",     "4", "12,204", "12,230", "3,806",  "< 2.2e-16"],
]
add_pastel_table(
    s9, 6.70, 2.44, 5.88, 1.20,
    headers=["Model Formula", "df", "AIC", "BIC", "χ²", "p-value"],
    rows=lrt1_rows,
    col_widths=[2.24, 0.44, 0.78, 0.78, 0.72, 0.92],
    header_bg=MINT_DK, font_size=8.8, header_size=8.8, header_h=0.34,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    highlight_rows={1: (MINT_BG, True)}
)

# Step 2 LRT Table
add_textbox(s9, 6.70, 3.80, 5.88, 0.28, "Test 2 — Do Subjects Differ in Surprisal Slope? (REML LRT, refit = FALSE)", font=FONT_HEAD, size=11.0, bold=True, color=C_INK)
lrt2_rows = [
    ["m1_reml: (1 | id) [Intercept Only]",     "4", "12,217", "12,243", "—",      "—"],
    ["m2_reml: (1 + surprisal | id) ★ BEST",   "6", "11,977", "12,016", "243.94", "< 2.2e-16"],
]
add_pastel_table(
    s9, 6.70, 4.12, 5.88, 1.20,
    headers=["Model Formula", "df", "AIC", "BIC", "χ²", "p-value"],
    rows=lrt2_rows,
    col_widths=[2.34, 0.40, 0.76, 0.76, 0.70, 0.92],
    header_bg=PINK_DK, font_size=8.7, header_size=8.8, header_h=0.34,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER, PP_ALIGN.CENTER],
    highlight_rows={1: (PINK_BG, True)}
)

# Winner Box
add_round_rect(s9, 6.70, 5.50, 5.88, 1.16, fill=MINT_BG, border=MINT_BD, border_pt=1.3, radius=0.10)
add_textbox(s9, 6.88, 5.60, 5.52, 0.96,
            "Selected Optimal Model (m2_reml): ΔAIC = −240 points (χ²(2) = 243.94, p < 2.2e-16) proves that modeling individual random slopes dramatically outperforms a fixed-slope model!",
            font=FONT_BODY, size=9.8, bold=True, color=MINT_DK, line_spacing=1.22)


# =============================================================================
# SLIDE 10 — ANALYSIS 5: INDIVIDUAL SUBJECT SLOPES & VARIANCE DECOMPOSITION
# =============================================================================
s10 = prs.slides.add_slide(BLANK)
build_header(s10, "08 · INDIVIDUAL DIFFERENCES",
             "Random Slopes: Every Brain Reacts to Surprise Uniquely",
             "Population surprisal effect (−0.749 µV/bit) alongside substantial inter-individual variation across N = 25 participants",
             10, badge_fill=PINK_BG, badge_bd=PINK_BD, badge_txt=PINK_DK)

# Left: LMM Subject Slopes Plot
add_round_rect(s10, 0.55, 1.62, 7.12, 5.24, fill=C_WHITE, border=PINK_BD, border_pt=1.5, radius=0.07)
fit_image(s10, f"{CHARTS}/04_lmm_subject_slopes_en.png", 0.65, 1.72, 6.92, 5.04)

# Right Top: Best Model Parameter Table
add_round_rect(s10, 7.86, 1.62, 4.92, 2.38, fill=C_WHITE, border=BORDER_SOFT, border_pt=1.3, radius=0.07)
add_pill(s10, 8.04, 1.74, 3.65, 0.26, "BEST MODEL m2_reml · FIXED & RANDOM EFFECTS", fill=PINK_BG, border=PINK_BD, text_color=PINK_DK, font_size=8.4)

m2_headers = ["Parameter", "Estimate", "95% Wald CI / SD"]
m2_rows = [
    ["Fixed Intercept",     "+1.445 µV",      "[+1.412, +1.478]  (t = 86.02)"],
    ["Fixed Surprisal ★",   "−0.749 µV/bit",  "[−0.817, −0.681]  (t = −21.70)"],
    ["Subject Slope Spread", "−1.055 to −0.448", "Random Slope SD = 0.166 µV/bit"],
    ["Residual Trial SD",   "0.794 µV",       "Intercept SD = 0.046 µV"],
]
add_pastel_table(
    s10, 8.04, 2.10, 4.56, 1.78,
    headers=m2_headers, rows=m2_rows,
    col_widths=[1.42, 1.24, 1.90],
    header_bg=PINK_DK, font_size=8.6, header_size=8.7, header_h=0.33,
    col_aligns=[PP_ALIGN.LEFT, PP_ALIGN.CENTER, PP_ALIGN.LEFT],
    highlight_rows={1: (PINK_BG, True)}
)

# Right Middle: 3 Variance KPI Pills (ICC, Marginal R2, Conditional R2)
kpi_var = [
    ("0.015", "ICC (m1)", "Baseline removed\nstatic offset", SKY_BG, SKY_BD, SKY_DK),
    ("53.0%", "Marginal R²", "Surprisal alone\n(single trials!)", MINT_BG, MINT_BD, MINT_DK),
    ("53.7%", "Cond. R²", "Surprisal +\nsubject intercept", LAV_BG, LAV_BD, LAV_DK),
]
for i, (v, lbl, sub, bg, bd, dk) in enumerate(kpi_var):
    kx = 7.86 + i * 1.68
    add_round_rect(s10, kx, 4.14, 1.56, 1.36, fill=bg, border=bd, border_pt=1.3, radius=0.10)
    add_textbox(s10, kx + 0.06, 4.22, 1.44, 0.42, v, font=FONT_HEAD, size=20, bold=True, color=dk, align=PP_ALIGN.CENTER)
    add_textbox(s10, kx + 0.06, 4.66, 1.44, 0.26, lbl, font=FONT_BODY, size=9.2, bold=True, color=C_INK, align=PP_ALIGN.CENTER)
    add_textbox(s10, kx + 0.06, 4.94, 1.44, 0.48, sub, font=FONT_BODY, size=8.0, color=C_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.12)

# Right Bottom: OLS vs LMM Slope Insight
add_round_rect(s10, 7.86, 5.64, 4.92, 1.22, fill=BUTTER_BG, border=BUTTER_BD, border_pt=1.3, radius=0.09)
add_textbox(s10, 8.04, 5.74, 4.56, 1.02,
            "OLS (−0.814) vs. LMM (−0.749 µV/bit): Naive OLS overstated the slope by +8.7% because noisy 10-trial Deviant Large cells received the same weight as 160-trial Standards. Single-trial LMM gives the unbiased estimate!",
            font=FONT_BODY, size=9.4, color=C_INK, line_spacing=1.20)


# =============================================================================
# SLIDE 11 — ANALYSIS 6: DIAGNOSTICS & CONVERGENCE AUDIT
# =============================================================================
s11 = prs.slides.add_slide(BLANK)
build_header(s11, "09 · DIAGNOSTICS & REFINEMENT",
             "Model Diagnostics & Solving the Convergence Warning",
             "Checking residuals across 5,000 trials — plus catching & solving a subtle real-world lme4 gradient warning",
             11, badge_fill=SKY_BG, badge_bd=SKY_BD, badge_txt=SKY_DK)

# Left: 2-Panel Diagnostics Plot
add_round_rect(s11, 0.55, 1.62, 7.38, 3.84, fill=C_WHITE, border=SKY_BD, border_pt=1.5, radius=0.07)
fit_image(s11, f"{CHARTS}/05_lmm_diagnostics_en.png", 0.65, 1.70, 7.18, 3.68)

# Left Bottom: Residual Verification Banner
add_round_rect(s11, 0.55, 5.60, 7.38, 1.26, fill=MINT_BG, border=MINT_BD, border_pt=1.3, radius=0.08)
add_bullets(s11, 0.74, 5.70, 7.02, 1.08, [
    ("Homoscedasticity Confirmed: ", "Residuals center cleanly around 0 µV across all fitted values (−3.1 to +1.3 µV) with uniform vertical spread (σ_res = 0.794 µV)."),
    ("Normality Confirmed (Q-Q Plot): ", "Sample quantiles hug the theoretical diagonal tightly across 5,000 single trials (scaled residuals min −4.13, max +3.85)."),
], size=9.5, bullet_color=MINT_DK, space_after=5)

# Right Top: Real Technical Catch from Running 03_lmm_mmn.R
add_round_rect(s11, 8.12, 1.62, 4.66, 2.48, fill=PINK_BG, border=PINK_BD, border_pt=1.5, radius=0.08)
add_pill(s11, 8.30, 1.76, 3.35, 0.27, "TECHNICAL AUDIT CATCH IN m2_reml", fill=C_WHITE, border=PINK_BD, text_color=PINK_DK, font_size=8.5)
add_bullets(s11, 8.30, 2.12, 4.30, 1.88, [
    ("Boundary Correlation: ", "Corr(Intercept, Surprisal) = −0.97 because raw surprisal starts at 0.322..4.322 (intercept sits outside data center)."),
    ("Mild Gradient Warning: ", "Default nloptwrap flagged max|grad| = 0.00398 (slightly above tol = 0.002), even though convergence code = 0."),
], size=9.5, bullet_color=PINK_DK, space_after=7)

# Right Bottom: Clean Comprehensive Solution Card
add_round_rect(s11, 8.12, 4.24, 4.66, 2.62, fill=LAV_BG, border=LAV_BD, border_pt=1.5, radius=0.08)
add_pill(s11, 8.30, 4.38, 3.20, 0.27, "RECOMMENDED SOLUTION (NEXT UPGRADE)", fill=C_WHITE, border=LAV_BD, text_color=LAV_DK, font_size=8.5)
add_bullets(s11, 8.30, 4.74, 4.30, 2.00, [
    ("1. Mean-Center Surprisal: ", "Use surprisal_c = surprisal − mean(surprisal) so the intercept reflects average surprisal, decorrelating random effects!"),
    ("2. Robust Optimizer Control: ", "Pass lmerControl(optimizer = \"bobyqa\", optCtrl = list(maxfun = 2e5)) to eliminate gradient warnings cleanly."),
    ("3. Bootstrap / Profile CIs: ", "Supplement fast Wald CIs with parametric bootstrap on final publication runs."),
], size=9.4, bullet_color=LAV_DK, space_after=6)


# =============================================================================
# SLIDE 12 — COMPREHENSIVE SOLUTIONS: SIMULATION TO REAL EEG (ERP CORE READY)
# =============================================================================
s12 = prs.slides.add_slide(BLANK)
build_header(s12, "10 · ENGINEERING & REAL-DATA SOLUTIONS",
             "Built for Real Neuroscience: Plug-and-Play ERP CORE Design",
             "Six smart architectural solutions inside 03_lmm_mmn.R & run_all.R that bridge toy simulation to real EEG benchmarks",
             12, badge_fill=MINT_BG, badge_bd=MINT_BD, badge_txt=MINT_DK)

solutions_6 = [
    ("01 · 6-LINE REAL EEG CONFIG", "Zero-Rewrite Dataset Swap", MINT_BG, MINT_BD, MINT_DK,
     "Edit just 6 header constants (DATA_PATH, BASE_START = −200, BASE_END = 0, MMN_START = 125, MMN_END = 225, DO_BASELINE) to run directly on ERP CORE (Kappenman et al., 2021)!"),
    ("02 · AUTO-BRANCHING LOGIC", "2-Condition vs. ≥3-Level Surprisal", SKY_BG, SKY_BD, SKY_DK,
     "Automatically detects unique surprisal levels: runs continuous predictive-coding LMM when ≥3 levels exist, or cleanly falls back to categorical contrast LMM (m_cond) for 2-condition ERP CORE!"),
    ("03 · SINGULAR-FIT SAFEGUARD", "3-Tier Automatic Fallback", PINK_BG, PINK_BD, PINK_DK,
     "Checks isSingular(m2_reml) automatically: tries correlated slope (1 + s | id) → zero-correlation (1 + s || id) → random-intercept (1 | id), preventing over-parameterized crashes on noisy real EEG."),
    ("04 · AUTO-SURPRISAL HELPER", "Information Theory On-the-Fly", LAV_BG, LAV_BD, LAV_DK,
     "If an uploaded CSV contains stimulus probability (prob) without a surprisal column, 03_lmm_mmn.R automatically computes Shannon Surprisal via −log2(prob) and sets Standard as reference."),
    ("05 · FAIL-FAST VALIDATION", "Schema & Dependency Guards", PEACH_BG, PEACH_BD, PEACH_DK,
     "Verifies required columns (subject_id, trial_id, condition, time_ms, eeg_uv) before fitting, while run_all.R verifies all 5 CRAN packages and prints exact install instructions if missing."),
    ("06 · REPRODUCIBILITY BUNDLE", "Audit-Ready Outputs", BUTTER_BG, BUTTER_BD, BUTTER_DK,
     "Fixed seed (2026), automated exports of lmm_fixed_effects.csv, lmm_subject_estimates.csv, 5 high-DPI figures (300 DPI), and full R environment capture in outputs/session_info.txt."),
]

for idx, (pill, title, bg, bd, dk, desc) in enumerate(solutions_6):
    col = idx % 3
    row = idx // 3
    cx = 0.55 + col * 4.14
    cy = 1.66 + row * 2.66
    add_round_rect(s12, cx, cy, 3.94, 2.46, fill=bg, border=bd, border_pt=1.5, radius=0.08)
    add_pill(s12, cx + 0.16, cy + 0.16, 2.48, 0.26, pill, fill=C_WHITE, border=bd, text_color=dk, font_size=8.2)
    add_textbox(s12, cx + 0.16, cy + 0.50, 3.62, 0.34, title, font=FONT_HEAD, size=13.2, bold=True, color=dk)
    add_textbox(s12, cx + 0.16, cy + 0.88, 3.62, 1.44, desc, font=FONT_BODY, size=9.6, color=C_INK, line_spacing=1.22)


# =============================================================================
# SLIDE 13 — PROBLEM -> SOLUTION -> IMPACT MATRIX (PEMBAHARUAN SUMMARY)
# =============================================================================
s13 = prs.slides.add_slide(BLANK)
build_header(s13, "11 · COMPREHENSIVE PROBLEM–SOLUTION MAP",
             "How Every Analytical Challenge Was Solved & Verified",
             "Connecting methodological gaps directly to implemented solutions and exact empirical gains from our R execution",
             13, badge_fill=LAV_BG, badge_bd=LAV_BD, badge_txt=LAV_DK)

map_headers = ["Challenge / Bottleneck", "Implemented Solution (Pembaharuan)", "Verified Quantitative / Practical Impact"]
map_rows = [
    [
        "Pseudoreplication in naive OLS\n(75 correlated subject cells)",
        "Single-trial LMM with subject random effects in 03_lmm_mmn.R (lme4 + lmerTest).",
        "Valid Satterthwaite df = 24.0; fixed-effect LRT χ²(1) = 3,806 (p < 2.2e-16)."
    ],
    [
        "Unbalanced oddball trials\n(160 Std : 30 Small : 10 Large)",
        "Direct modeling of all 5,000 trial means instead of equal-weight cell averages.",
        "Corrects OLS slope bias from −0.814 down to unbiased −0.749 µV/bit [−0.817, −0.681]."
    ],
    [
        "Hidden individual differences\nin prediction-error gain",
        "Random-slope specification (1 + surprisal | subject_id) tested via REML LRT.",
        "ΔAIC = −240, χ²(2) = 243.94; captures true slope range −1.055 to −0.448 µV/bit."
    ],
    [
        "Slow DC electrode drift &\nN1/P2 sensory overlap",
        "Per-trial baseline subtraction (−100..0 ms) + per-subject difference waves.",
        "Lowers intercept ICC to 0.015; isolates clean ~170 ms MMN peak (Cohen's d = −4.33)."
    ],
    [
        "Singular fits & fragile transfer\nto real EEG (e.g., ERP CORE)",
        "Auto isSingular() 3-tier fallback + 6-line ERP CORE config + 2-vs-3+ branching.",
        "Works out-of-the-box on both simulated 3-level & real 2-level EEG datasets."
    ],
    [
        "Uncentered surprisal gradient\nwarning (max|grad| = 0.004)",
        "Diagnosed via residuals & VarCorr audit → recommend mean-centering + bobyqa.",
        "Decorrelates r = −0.97 intercept–slope and guarantees smooth Hessian convergence."
    ],
]

add_pastel_table(
    s13, 0.55, 1.66, 12.23, 5.18,
    headers=map_headers, rows=map_rows,
    col_widths=[2.95, 4.60, 4.68],
    header_bg=LAV_DK, font_size=9.5, header_size=9.9, header_h=0.38,
    col_fills={0: RGBColor(0xFF, 0xF5, 0xF7), 1: RGBColor(0xF5, 0xF1, 0xFC), 2: RGBColor(0xF1, 0xFA, 0xF6)}
)


# =============================================================================
# SLIDE 14 — KEY TAKEAWAYS, BRAIN QUIZ & FUTURE ROADMAP
# =============================================================================
s14 = prs.slides.add_slide(BLANK)
build_header(s14, "12 · KEY TAKEAWAYS & BRAIN QUIZ",
             "Key Takeaways, Cute Brain Quiz & Future Roadmap",
             "Bringing together theory, single-trial mixed-effects rigor, and next-generation cognitive neuroscience extensions",
             14, badge_fill=PINK_BG, badge_bd=PINK_BD, badge_txt=PINK_DK, bg_color=C_BG_LAV)

# Left Column: 5 Comprehensive Key Takeaways
add_round_rect(s14, 0.55, 1.65, 5.20, 5.20, fill=MINT_BG, border=MINT_BD, border_pt=1.5, radius=0.08)
add_pill(s14, 0.76, 1.82, 2.85, 0.30, "5 COMPREHENSIVE KEY TAKEAWAYS", fill=C_WHITE, border=MINT_BD, text_color=MINT_DK, font_size=9.0)
add_bullets(s14, 0.76, 2.24, 4.78, 4.46, [
    ("1. Prediction Errors Scale Linearly: ", "Rarer sounds carry higher Shannon Surprisal (−log2 P), eliciting progressively larger negative MMN waves at 130–220 ms (Cohen's d = −4.17 to −4.33)."),
    ("2. Single-Trial LMM Beats Naive OLS: ", "Modeling all 5,000 trials fixes pseudoreplication and unbalanced trial counts (160:30:10), correcting the slope from −0.814 to −0.749 µV/bit (Marginal R² = 53.0%)."),
    ("3. Individual Brains Truly Differ: ", "Adding random slopes improves model fit enormously (χ² = 243.94, p < 2.2e-16), revealing subject sensitivities from −1.055 to −0.448 µV/bit."),
    ("4. Diagnostics Catch Subtle Issues: ", "Residuals & Q-Q look Gaussian, while convergence auditing catches intercept–slope correlation (−0.97) solvable via mean-centering + bobyqa."),
    ("5. Real-World Ready & Reproducible: ", "6-line ERP CORE config, singular-fit fallback, and run_all.R turn this repo into a reusable EEG analysis template."),
], size=9.6, bullet_color=MINT_DK, space_after=8)

# Middle Column: Cute Quick Brain Quiz (from README!)
add_round_rect(s14, 5.94, 1.65, 3.68, 5.20, fill=PEACH_BG, border=PEACH_BD, border_pt=1.5, radius=0.08)
add_pill(s14, 6.14, 1.82, 2.40, 0.30, "CUTE QUICK BRAIN QUIZ", fill=C_WHITE, border=PEACH_BD, text_color=PEACH_DK, font_size=9.0)

quiz_cards = [
    ("Q1: Why plot negative UP?", "Classic EEG tradition from early amplifier wiring — makes MMN pop upward clearly!"),
    ("Q2: Why LMM instead of lm()?", "Each person does 200 correlated trials; LMM handles repeated measures, random slopes & unbalanced counts cleanly!"),
    ("Q3: Rarer sound = what?", "Higher Shannon Surprisal → bigger cortical prediction error → taller negative MMN peak!"),
]
for idx, (q, a) in enumerate(quiz_cards):
    qy = 2.28 + idx * 1.48
    add_round_rect(s14, 6.14, qy, 3.28, 1.32, fill=C_WHITE, border=PEACH_BD, border_pt=1.1, radius=0.10)
    add_textbox(s14, 6.28, qy + 0.10, 3.00, 0.30, q, font=FONT_HEAD, size=11.0, bold=True, color=PEACH_DK)
    add_textbox(s14, 6.28, qy + 0.42, 3.00, 0.82, a, font=FONT_BODY, size=9.2, color=C_INK, line_spacing=1.18)

# Right Column: Cute Takeaway Brain Mascot + Future Roadmap
add_round_rect(s14, 9.80, 1.65, 2.98, 2.45, fill=C_WHITE, border=LAV_BD, border_pt=1.6, radius=0.08)
fit_image(s14, f"{ASSETS}/takeaway_brain.png", 9.94, 1.75, 2.70, 2.25)

add_round_rect(s14, 9.80, 4.26, 2.98, 2.59, fill=LAV_BG, border=LAV_BD, border_pt=1.5, radius=0.08)
add_pill(s14, 9.96, 4.40, 2.25, 0.27, "NEXT-STEP ROADMAP", fill=C_WHITE, border=LAV_BD, text_color=LAV_DK, font_size=8.6)
add_bullets(s14, 9.96, 4.74, 2.66, 2.02, [
    ("Dynamic Surprisal: ", "Model trial-by-trial Bayesian belief updating across sequences."),
    ("Multi-Channel EEG: ", "Extend LMM across fronto-central scalp maps (Fz, Cz, FCz)."),
    ("Clinical Biomarkers: ", "Apply MMN slopes in schizophrenia & dementia screening."),
], size=9.0, bullet_color=LAV_DK, space_after=6)

OUT_PATH = "/home/antigravity/Cognitive_Neuroscience_MMN_Predictive_Coding_Deck.pptx"
prs.save(OUT_PATH)
print(f"Successfully saved 14-slide Cognitive Neuroscience presentation to: {OUT_PATH} ({os.path.getsize(OUT_PATH)} bytes)")
