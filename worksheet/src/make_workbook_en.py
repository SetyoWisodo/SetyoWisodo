#!/usr/bin/env python3
"""Crisis Readiness Workbook — fillable/printable PDF (EN).
Companion to Understanding Crisis. Brand: accent #1f5f8b, Source Serif/Sans.
Output: worksheet/publish/Crisis_Readiness_Workbook_en.pdf
"""
import glob, os
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas as rlcanvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = os.path.join(ROOT, "book", "fonts")
WFONTS = os.path.join(ROOT, "worksheet", "fonts")
OUT = os.path.join(ROOT, "worksheet", "publish", "Crisis_Readiness_Workbook_en.pdf")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

ACCENT = HexColor("#1f5f8b")
INK = HexColor("#22303c")
FAINT = HexColor("#5c6b78")
FIELD_BG = HexColor("#eef3f8")
RULE = HexColor("#b9c6d2")
LIGHT = HexColor("#f5f8fa")

SERIF = SANS = "Helvetica"
SERIF_B = SANS_B = "Helvetica-Bold"
def try_font(candidates, base):
    for pattern, name in candidates:
        for p in glob.glob(pattern):
            try:
                pdfmetrics.registerFont(TTFont(name, p))
                return name
            except Exception:
                continue
    return base
G = lambda d, pat: glob.glob(os.path.join(d, pat))
SERIF = try_font([(os.path.join(WFONTS, "SourceSerif4-Regular.ttf"), "SourceSerif4")], "Helvetica")
SERIF_B = try_font([(os.path.join(WFONTS, "SourceSerif4-Bold.ttf"), "SourceSerif4B")], SERIF)
SANS = try_font([(os.path.join(WFONTS, "SourceSans3-Regular.ttf"), "SourceSans3")], "Helvetica")
SANS_B = try_font([(os.path.join(WFONTS, "SourceSans3-Bold.ttf"), "SourceSans3B")], SANS)

W, H = letter
M = 54  # margin
FN = [0]
def field(c, x, y, w, h, multiline=False, size=10):
    FN[0] += 1
    kw = dict(name=f"f{FN[0]:03d}", x=x, y=y, width=w, height=h,
              fillColor=FIELD_BG, borderColor=RULE, borderWidth=0.6,
              fontName="Helvetica", fontSize=size, textColor=INK, relative=False)
    if multiline:
        kw["fieldFlags"] = "multiline"
    c.acroForm.textfield(**kw)

def wrap(text, font, size, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if pdfmetrics.stringWidth(t, font, size) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def para(c, x, y, text, font=SANS, size=10, leading=13.5, color=INK, width=None):
    width = width or (W - 2 * M)
    for ln in wrap(text, font, size, width):
        c.setFont(font, size); c.setFillColor(color)
        c.drawString(x, y, ln); y -= leading
    return y

def kicker(c, step, title, sub=""):
    c.setFillColor(ACCENT); c.setFont(SANS_B, 10.5)
    c.drawString(M, H - 60, step.upper())
    c.setFillColor(INK); c.setFont(SERIF_B, 21)
    c.drawString(M, H - 86, title)
    y = H - 104
    if sub:
        y = para(c, M, y, sub, font=SANS, size=10, color=FAINT)
    c.setStrokeColor(RULE); c.setLineWidth(0.7)
    c.line(M, y - 2, W - M, y - 2)
    return y - 18

def footer(c, n):
    c.setFillColor(FAINT); c.setFont(SANS, 8.5)
    c.drawString(M, 30, "Crisis Readiness Workbook — companion to Understanding Crisis")
    c.drawRightString(W - M, 30, str(n))
    c.setStrokeColor(RULE); c.setLineWidth(0.5)
    c.line(M, 42, W - M, 42)

def grid(c, x, y, widths, row_h, headers, rows, head_bg=ACCENT):
    """Draw a table. rows: list of list of str ('' = empty). Returns bottom y."""
    tw = sum(widths)
    hh = 20
    c.setFillColor(head_bg)
    c.rect(x, y - hh, tw, hh, stroke=0, fill=1)
    c.setFillColor(white); c.setFont(SANS_B, 8.6)
    cx = x
    for i, htxt in enumerate(headers):
        c.drawString(cx + 5, y - hh + 6, htxt)
        cx += widths[i]
    yy = y - hh
    for r, row in enumerate(rows):
        hgt = row_h
        c.setStrokeColor(RULE); c.setLineWidth(0.6)
        c.rect(x, yy - hgt, tw, hgt, stroke=1, fill=0)
        cx = x
        c.setFillColor(INK)
        for i, cell in enumerate(row):
            if cell:
                if i == 0 and r >= 0:
                    c.setFont(SANS_B, 8.8)
                    for j, ln in enumerate(wrap(cell, SANS_B, 8.8, widths[i] - 10)[:3]):
                        c.drawString(cx + 5, yy - 12 - j * 10.5, ln)
                else:
                    c.setFont(SANS, 8.8)
                    for j, ln in enumerate(wrap(cell, SANS, 8.8, widths[i] - 10)[:3]):
                        c.drawString(cx + 5, yy - 12 - j * 10.5, ln)
            cx += widths[i]
        yy -= hgt
    # vertical separators
    cx = x + widths[0]
    for i in range(1, len(widths)):
        c.setStrokeColor(RULE); c.line(cx, y - hh, cx, yy)
        cx += widths[i]
    return yy

def fill_row_cells(c, x, y_top, widths, row_h, rows_n, skip_first=True, size=9):
    """Place fillable fields inside each table cell below headers.
    y_top = table top; header is 20pt tall; field y is its BOTTOM edge."""
    for i in range(rows_n):
        row_bottom = y_top - 20 - (i + 1) * row_h + 4
        cx = x + (widths[0] if skip_first else 0)
        for j in range(1 if skip_first else 0, len(widths)):
            field(c, cx + 3, row_bottom, widths[j] - 6, row_h - 8, size=size)
            cx += widths[j]
    return y_top - 20 - rows_n * row_h

c = rlcanvas.Canvas(OUT, pagesize=letter)
c.setTitle("Crisis Readiness Workbook — companion to Understanding Crisis")
c.setAuthor("Setyo Wisodo")
PAGE = [0]

# ---------- 1. Cover ----------
PAGE[0] += 1
c.setFillColor(ACCENT); c.rect(0, H - 210, W, 210, stroke=0, fill=1)
c.setFillColor(HexColor("#174a6d")); c.rect(0, H - 218, W, 8, stroke=0, fill=1)
c.setFillColor(white); c.setFont(SANS_B, 11)
c.drawString(M, H - 70, "THE COMPANION TO UNDERSTANDING CRISIS")
c.setFont(SERIF_B, 34)
c.drawString(M, H - 118, "Crisis Readiness")
c.drawString(M, H - 158, "Workbook")
c.setFillColor(HexColor("#d7e5f0")); c.setFont(SANS, 12.5)
c.drawString(M, H - 186, "Map your chain. Set your indicators. Test your plan.")

y = H - 260
y = para(c, M, y, "Understanding Crisis argues that disasters are chains of failures, not single events. "
                  "This workbook turns that argument into your own numbers: which steps your household or "
                  "business depends on, where each step fails first, and what to fix before it is tested.",
         font=SERIF, size=11.5, leading=16, color=INK)
y -= 24
c.setFillColor(INK); c.setFont(SANS_B, 10)
c.drawString(M, y, "Prepared by (name)")
field(c, M + 130, y - 6, 240, 20)
c.drawString(M + 400, y, "Date started")
field(c, M + 490, y - 6, W - M - 490 - 20, 20)
y -= 46
c.setFillColor(FAINT); c.setFont(SANS, 9.5)
c.drawString(M, y, "Fill it on paper or type directly into the boxes in any PDF reader. Re-run it once a season.")
y -= 40
for i, s in enumerate(["Map your chain", "Audit dependencies", "Set indicators", "Plan stockpiles",
                       "Write the family plan", "Falsify it", "Act in 72 hours"]):
    c.setFillColor(ACCENT); c.setFont(SANS_B, 10)
    c.drawString(M, y, f"{i+1}.")
    c.setFillColor(INK); c.drawString(M + 22, y, s)
    y -= 17
footer(c, 0)
c.showPage()

# ---------- 2. How to use ----------
PAGE[0] += 1
y = kicker(c, "How to use", "Print it or type in it",
           "Two ways to work, both fine. Print: fill the boxes by hand. Digital: open in any PDF reader and type into the shaded boxes.")
y = para(c, M, y, "The book's claim in one sentence: every disaster is a chain — a physical step, an information step, "
                  "an institutional step, a social step — and the chain fails at its weakest link, not at the loudest event. "
                  "You cannot lower your risk until you can see your own chain.", font=SERIF, size=11, leading=15.5)
y -= 12
c.setFillColor(LIGHT); c.rect(M, y - 120, W - 2 * M, 112, stroke=0, fill=1)
c.setFillColor(ACCENT); c.setFont(SANS_B, 9.5); c.drawString(M + 12, y - 18, "THE THREE QUESTIONS THIS WORKBOOK ANSWERS")
c.setFillColor(INK); c.setFont(SANS, 10)
for i, q in enumerate(["1.  Which steps does my household or business actually depend on?",
                       "2.  What number tells me each step is healthy — and what number means act now?",
                       "3.  What would have to happen to prove my plan inadequate?"]):
    c.drawString(M + 14, y - 40 - i * 22, q)
y -= 140
c.setFillColor(INK); c.setFont(SANS_B, 10); c.drawString(M, y, "Time needed")
c.setFillColor(FAINT); c.setFont(SANS, 9.5)
c.drawString(M + 80, y, "First pass ≈ 90 minutes. After that, the season check ≈ 20 minutes.")
y -= 30
c.setFillColor(INK); c.setFont(SANS_B, 10); c.drawString(M, y, "Who fills it")
c.setFillColor(FAINT); c.setFont(SANS, 9.5)
c.drawString(M + 80, y, "One person writes; the whole household or team argues. The argument is the product.")
footer(c, 1)
c.showPage()

# ---------- 3. Step 1: Map your chain ----------
PAGE[0] += 1
y = kicker(c, "Step 1", "Map your chain",
           "For each step below: how does it actually reach you (not in general — yours), what is the first sign it is failing, and what stops next if it goes.")
widths = [120, 150, 130, W - 2 * M - 120 - 150 - 130]
rows = [
    ["Water & physical supply", "", "", ""],
    ["Power & energy", "", "", ""],
    ["Food", "", "", ""],
    ["Information & warning", "", "", ""],
    ["Money & banking", "", "", ""],
    ["People & help", "", "", ""],
    ["", "", "", ""],
    ["", "", "", ""],
]
b = grid(c, M, y, widths, 52, ["Step", "How it reaches me", "First sign it's failing", "If it fails, what stops next"], rows)
fill_row_cells(c, M, y, widths, 52, 8)
footer(c, 2)
c.showPage()

# ---------- 4. Step 2: Dependency audit ----------
PAGE[0] += 1
y = kicker(c, "Step 2", "Dependency & timing audit",
           "Chains fail by dependency (one failure removes another's protection) and by timing (steps fail at different speeds). Name your top three dependencies, then sort your failures by speed.")
yy = y
for i in range(3):
    c.setFillColor(LIGHT); c.rect(M, yy - 26, W - 2 * M, 22, stroke=0, fill=1)
    c.setFillColor(ACCENT); c.setFont(SANS_B, 9.5)
    c.drawString(M + 8, yy - 19, f"DEPENDENCY {i+1}")
    c.setFillColor(FAINT); c.setFont(SANS, 9)
    c.drawString(M + 96, yy - 19, "If this fails, what else stops working?")
    field(c, M + 96, yy - 52, W - 2 * M - 96, 20)
    field(c, M + 96, yy - 76, W - 2 * M - 96, 20)
    yy -= 88
yy -= 6
c.setFillColor(INK); c.setFont(SANS_B, 10); c.drawString(M, yy, "Sort your failures by speed — put each of your six steps in one box")
yy -= 20
bw = (W - 2 * M - 3 * 10) / 4
labels = ["FAILS IN MINUTES\n(information)", "FAILS IN HOURS\n(power, transport)", "FAILS IN DAYS\n(institutions)", "FAILS IN YEARS\n(land, climate)"]
for i, lab in enumerate(labels):
    bx = M + i * (bw + 10)
    c.setStrokeColor(RULE); c.setLineWidth(0.7); c.rect(bx, yy - 96, bw, 92, stroke=1, fill=0)
    c.setFillColor(ACCENT); c.setFont(SANS_B, 8.2)
    for j, ln in enumerate(lab.split("\n")):
        c.drawString(bx + 6, yy - 14 - j * 10, ln)
    field(c, bx + 5, yy - 60, bw - 10, 52, multiline=True, size=9)
footer(c, 3)
c.showPage()

# ---------- 5. Step 3: Indicators ----------
PAGE[0] += 1
y = kicker(c, "Step 3", "Indicators & thresholds",
           "A risk you cannot measure is a story. For each indicator: green = normal, amber = stock up, red = act now. Copy the current value and the date you checked it.")
widths3 = [138, 54, 54, 54, 58, 66, W - 2 * M - 138 - 54 - 54 - 54 - 58 - 66]
rows3 = [
    ["Drinking water (litres/person)", "", "", "", "", "", ""],
    ["Food (days of normal meals)", "", "", "", "", "", ""],
    ["Power bank charge (%)", "", "", "", "", "", ""],
    ["Cash on hand (notes, small)", "", "", "", "", "", ""],
    ["Medicines (days of supply)", "", "", "", "", "", ""],
    ["Key documents backed up", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
]
b = grid(c, M, y, widths3, 30, ["Indicator", "Green ≥", "Amber", "Red <", "Current", "Date", "Notes"], rows3)
fill_row_cells(c, M, y, widths3, 30, 9, size=8.5)
yy = b - 16
c.setFillColor(LIGHT); c.rect(M, yy - 54, W - 2 * M, 46, stroke=0, fill=1)
c.setFillColor(ACCENT); c.setFont(SANS_B, 9); c.drawString(M + 10, yy - 18, "DECISION RULE")
c.setFillColor(INK); c.setFont(SANS, 9.5)
c.drawString(M + 10, yy - 33, "When any single indicator turns red, the plan is: ")
field(c, M + 236, yy - 40, (M + W - 2 * M) - (M + 236) - 10, 18)
footer(c, 4)
c.showPage()

# ---------- 6. Step 4: Stockpile ----------
PAGE[0] += 1
y = kicker(c, "Step 4", "Stockpile plan",
           "Gap = need − have. Write the expiry; a stockpile you throw away teaches you to stop keeping one.")
widths4 = [150, 48, 48, 48, 66, 72, W - 2 * M - 150 - 48 - 48 - 48 - 66 - 72]
rows4 = [["Drinking water (3 days × person)", "", "", "", "", "", ""],
         ["Food that needs no cooking", "", "", "", "", "", ""],
         ["Power bank / spare batteries", "", "", "", "", "", ""],
         ["Cash in small notes", "", "", "", "", "", ""],
         ["Prescription medicines", "", "", "", "", "", ""],
         ["First-aid basics", "", "", "", "", "", ""],
         ["Radio / offline information", "", "", "", "", "", ""],
         ["", "", "", "", "", "", ""],
         ["", "", "", "", "", "", ""],
         ["", "", "", "", "", "", ""]]
b = grid(c, M, y, widths4, 28, ["Item", "Have", "Need", "Gap", "Expiry", "Where", "Notes"], rows4)
fill_row_cells(c, M, y, widths4, 28, 10, size=8.5)
footer(c, 5)
c.showPage()

# ---------- 7. Step 5: Family plan ----------
PAGE[0] += 1
y = kicker(c, "Step 5", "Family & team plan",
           "When local networks jam, one out-of-area contact relays messages. Everyone must know the meeting points without looking them up.")
half = (W - 2 * M - 16) / 2
yy = y
c.setStrokeColor(RULE); c.setLineWidth(0.7); c.rect(M, yy - 232, half, 224, stroke=1, fill=0)
c.setFillColor(ACCENT); c.setFont(SANS_B, 9.5); c.drawString(M + 10, yy - 18, "CONTACT CARD")
rows_c = ["Out-of-area contact (name)", "Their phone", "Meeting point 1 (near home)", "Meeting point 2 (outside area)",
          "Children's school protocol", "Who checks on whom"]
cy = yy - 44
for lab in rows_c:
    c.setFillColor(FAINT); c.setFont(SANS, 8.6); c.drawString(M + 10, cy + 4, lab)
    field(c, M + 10, cy - 12, half - 20, 17, size=8.5)
    cy -= 33
bx = M + half + 16
c.setStrokeColor(RULE); c.rect(bx, yy - 232, half, 224, stroke=1, fill=0)
c.setFillColor(ACCENT); c.setFont(SANS_B, 9.5); c.drawString(bx + 10, yy - 18, "WALLET CARD — CUT AND KEEP")
cy = yy - 44
for lab in rows_c[:4]:
    c.setFillColor(FAINT); c.setFont(SANS, 8.6); c.drawString(bx + 10, cy + 4, lab)
    field(c, bx + 10, cy - 12, half - 20, 17, size=8.5)
    cy -= 33
yy -= 248
c.setFillColor(LIGHT); c.rect(M, yy - 96, W - 2 * M, 88, stroke=0, fill=1)
c.setFillColor(INK); c.setFont(SANS_B, 10); c.drawString(M + 10, yy, "If we are separated for more than 24 hours, the plan is:")
field(c, M + 10, yy - 38, W - 2 * M - 20, 48, multiline=True, size=9.5)
footer(c, 6)
c.showPage()

# ---------- 8. Step 6: Falsification ----------
PAGE[0] += 1
y = kicker(c, "Step 6", "Falsify your plan",
           "The book's rule: a claim that cannot be wrong is not a plan. Write the event that would prove yours inadequate — then act on it now.")
prompts = [
    "What single event would prove my plan inadequate? (name the weather, the price, the outage)",
    "What am I assuming without ever having checked? (that the road holds, the bank works, family will answer)",
    "When will I re-run this audit — and who will check that I did?",
]
yy = y
for i, p in enumerate(prompts):
    c.setFillColor(LIGHT); c.rect(M, yy - 30, W - 2 * M, 26, stroke=0, fill=1)
    c.setFillColor(ACCENT); c.setFont(SANS_B, 9.5)
    c.drawString(M + 8, yy - 20, f"Q{i+1}")
    c.setFillColor(INK); c.setFont(SANS, 9.5)
    c.drawString(M + 30, yy - 20, p)
    for k in range(3):
        field(c, M, yy - 54 - k * 24, W - 2 * M, 20, size=9.5)
    yy -= 128
footer(c, 7)
c.showPage()

# ---------- 9. Step 7: 72-hour actions ----------
PAGE[0] += 1
y = kicker(c, "Step 7", "72-hour action list",
           "Not a wish list. Five actions, each with an owner and a date. If a row has no owner and no date, it is decoration.")
widths7 = [W - 2 * M - 130 - 90, 130, 90]
rows7 = [["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""], ["", "", ""]]
b = grid(c, M, y, widths7, 34, ["Action (one sentence, one verb)", "Owner", "Done by"], rows7)
fill_row_cells(c, M, y, widths7, 34, 5, skip_first=False)
yy = b - 20
c.setFillColor(LIGHT); c.rect(M, yy - 62, W - 2 * M, 54, stroke=0, fill=1)
c.setFillColor(ACCENT); c.setFont(SANS_B, 9); c.drawString(M + 10, yy - 18, "THE ONE THING I WILL DO TODAY")
field(c, M + 10, yy - 44, W - 2 * M - 20, 24, size=9.5)
footer(c, 8)
c.showPage()

# ---------- 10. Drill log ----------
PAGE[0] += 1
y = kicker(c, "Step 10", "Drill log & re-audit",
           "A plan untested is a hope. Drill the boring parts: lights off for one evening, cash-only weekend, one day on stockpiled food only. Write what broke.")
widths8 = [70, 150, 160, W - 2 * M - 70 - 150 - 160]
rows8 = [["", "", "", ""]] * 5
b = grid(c, M, y, widths8, 34, ["Date", "What we drilled", "What broke", "Fix & re-test date"], rows8)
fill_row_cells(c, M, y, widths8, 34, 5, skip_first=False)
yy = b - 20
c.setFillColor(INK); c.setFont(SANS_B, 10); c.drawString(M, yy, "Next full re-audit scheduled for:")
field(c, M + 225, yy - 7, 210, 20)
footer(c, 9)
c.showPage()

# ---------- 11. Notes ----------
PAGE[0] += 1
y = kicker(c, "", "Notes")
yy = y - 6
while yy > 60:
    c.setStrokeColor(RULE); c.setLineWidth(0.5)
    c.line(M, yy, W - M, yy)
    yy -= 26
footer(c, 10)
c.showPage()

c.save()
print("OK", OUT, os.path.getsize(OUT), "bytes,", PAGE[0] + 1, "pages,", FN[0], "fields,", SERIF, SANS)
