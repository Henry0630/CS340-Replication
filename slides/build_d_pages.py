# -*- coding: utf-8 -*-
"""Build D's four pages (0, 1, 2, 9) as one-page-per-file PowerPoint decks.

Template taken from the pages C and B submitted, so the whole deck matches:
  * 13.333 x 7.5 in (16:9), Arial throughout
  * title 32 pt bold #18344B at (0.67, 0.48, 12.00, 0.79)
  * subtitle 24 pt #506272 at (0.67, 1.31, 12.00, 0.50)
  * tables: header row filled #18344B with white bold 24 pt, body cells 24 pt,
    cell margins left/right 0.1875 in, top/bottom 0.125 in, middle anchor
  * emphasis line 26-28 pt bold at (0.67, 5.50, 12.00, 0.60)
  * source footer 24 pt #506272 at (0.67, 6.62, 11.04, 0.46)
  * page number 24 pt bold, right aligned in the slot (11.22, 6.62, 1.45, 0.46)

Page numbers are the outline numbers: D owns pages 0, 1, 2 and 9 of the
ten-page deck (A: 3, 4; C: 5, 6, 8; B: 7).

Every number spoken on these pages traces to a file in this repository; the
source footer on each page names it.

Layout is checked with the REAL Arial font files (slides/textmetrics.py).
The usual Helvetica AFM widths are 3-8 % narrower than Arial Bold, so a check
built on them passes lines that in fact wrap and overlap on the slide.

Usage:  python3 slides/build_d_pages.py
"""
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import textmetrics as tm

REPO = os.path.dirname(HERE)
OUT = HERE
FIG = os.path.join(HERE, "figures", "s1_paper_blocking_causes.png")

NAVY = RGBColor(0x18, 0x34, 0x4B)
GREY = RGBColor(0x50, 0x62, 0x72)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEAL = RGBColor(0x00, 0x7E, 0x78)
ICE = RGBColor(0xC6, 0xD6, 0xE6)
FONT = "Arial"

W, H = Inches(13.333), Inches(7.5)
TITLE_SZ, BODY_SZ, EMPH_SZ, FOOT_SZ = 32, 24, 26, 24

# text boxes are drawn with zero internal margin, so the usable width of a
# box is its full width
TB_MARGIN = 0.0
# a line that only just fits still wraps differently in PowerPoint, so every
# measurement keeps this much slack
FIT_SLACK = 0.08
# table cells keep the group's margins
CELL_SIDE = 0.1875
CELL_VERT = 0.125


def new_deck():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    return prs, prs.slides.add_slide(prs.slide_layouts[6])


def text(slide, l, t, w, h, lines, size, bold=False, color=GREY,
         align=PP_ALIGN.LEFT, space=4, label="text", wrap_ok=False):
    """Add a text box and refuse to write it if the text does not fit.

    wrap_ok=True allows a line to wrap (used for bullet blocks, where the
    constraint is the total height, not one line per bullet).
    """
    box = slide.shapes.add_textbox(l, t, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Emu(int(TB_MARGIN * 914400))
    tf.margin_right = Emu(int(TB_MARGIN * 914400))
    tf.margin_top = Emu(int(TB_MARGIN * 914400))
    tf.margin_bottom = Emu(int(TB_MARGIN * 914400))
    usable = w / 914400.0 - 2 * TB_MARGIN
    total = 0.0

    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.space_after = Pt(space)
        for r in p.runs:
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
            r.font.name = FONT
        n = tm.wrapped_lines(line, size, usable - FIT_SLACK, bold)
        if n > 1 and not wrap_ok:
            raise SystemExit("LAYOUT FAIL %s: %r wraps to %d lines in %.2f in "
                             "at %d pt" % (label, line[:60], n, usable, size))
        total += n * size * 1.22 / 72.0
        if space:
            total += space / 72.0
    if total > h / 914400.0 + 0.02:
        raise SystemExit("LAYOUT FAIL %s: block needs %.2f in, box %.2f in"
                         % (label, total, h / 914400.0))
    return box


def table(slide, l, t, w, h, rows, widths, header_h=0.85, row_h=0.75):
    """Add a table; every cell must fit on one line and the table must fit."""
    shape = slide.shapes.add_table(len(rows), len(rows[0]), l, t, w, h)
    tbl = shape.table
    for i, cw in enumerate(widths):
        tbl.columns[i].width = Inches(cw)
    grown = 0.0

    for ri, row in enumerate(rows):
        rh = header_h if ri == 0 else row_h
        need = rh
        for ci, val in enumerate(row):
            usable = widths[ci] - 2 * CELL_SIDE
            n = tm.wrapped_lines(val, BODY_SZ, usable - FIT_SLACK, ri == 0)
            if n > 1:
                raise SystemExit("LAYOUT FAIL table r%d c%d: %r wraps to %d lines "
                                 "in %.2f in" % (ri, ci, val[:50], n, usable))
            cell = tbl.cell(ri, ci)
            cell.text = val
            cell.margin_left = Inches(CELL_SIDE)
            cell.margin_right = Inches(CELL_SIDE)
            cell.margin_top = Inches(CELL_VERT)
            cell.margin_bottom = Inches(CELL_VERT)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if ri == 0 else WHITE
            for p in cell.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(BODY_SZ)
                    r.font.bold = (ri == 0)
                    r.font.color.rgb = WHITE if ri == 0 else GREY
                    r.font.name = FONT
            need = max(need, BODY_SZ * 1.22 / 72.0 + 2 * CELL_VERT)
        grown += need
        tbl.rows[ri].height = Inches(need)
    if grown > h / 914400.0 + 0.02:
        raise SystemExit("LAYOUT FAIL table: needs %.2f in, box %.2f in"
                         % (grown, h / 914400.0))
    return tbl


def page_number(slide, n, color=NAVY):
    """The deck's page chip: 'NN / 10', 24 pt bold, right aligned."""
    text(slide, Inches(11.22), Inches(6.62), Inches(1.45), Inches(0.46),
         ["%02d / 10" % n], FOOT_SZ, bold=True, color=color,
         align=PP_ALIGN.RIGHT, label="page chip")


def source(slide, s):
    text(slide, Inches(0.67), Inches(6.62), Inches(10.35), Inches(0.46),
         [s], FOOT_SZ, color=GREY, label="source footer")


def notes(slide, block):
    slide.notes_slide.notes_text_frame.text = block


# ============================================================== page 0: title
prs, s = new_deck()
bg = s.shapes.add_shape(1, 0, 0, W, H)
bg.fill.solid()
bg.fill.fore_color.rgb = NAVY
bg.line.fill.background()
bg.shadow.inherit = False

text(s, Inches(0.9), Inches(1.30), Inches(11.6), Inches(0.75),
     ["Understanding Real-World Concurrency Bugs in Go"], 32, bold=True,
     color=WHITE, label="S0 title")
text(s, Inches(0.9), Inches(2.35), Inches(11.6), Inches(1.15),
     ["A replication of Tu et al., ASPLOS 2019",
      "Level-1 tables, level-2 detector runs, and one Go-version extension"],
     26, color=ICE, space=10, label="S0 subtitle")
text(s, Inches(0.9), Inches(3.65), Inches(11.6), Inches(0.5),
     ["Group 5  ·  CS340  ·  2026-12-01"], 24, color=ICE, label="S0 date")
text(s, Inches(0.9), Inches(4.35), Inches(11.6), Inches(1.85),
     ["Xin Xiang Tian 1240006592  ·  Zhang Xinhai 1240012291",
      "Xie Haotong 1230022122  ·  Guo Zijia 1240015875",
      "A: data and statistics  ·  B: build and run environment",
      "C: bug reproduction  ·  D: analysis and report"],
     24, color=WHITE, space=4, label="S0 team")
text(s, Inches(0.9), Inches(6.62), Inches(9.5), Inches(0.46),
     ["Every number in this deck is in the repository."], 24, color=ICE,
     label="S0 note")
page_number(s, 0, color=ICE)
notes(s, """SLIDE 0 | D | Target: 8 seconds | Group timing: 0:00-0:08

SPEECH
Good morning. We are Group 5.
We replicated Tu et al.'s ASPLOS 2019 study of Go concurrency bugs.
Our question: does the paper survive a rerun?

SOURCES
report/main.tex
docs/team_division.md
docs/claims.md

Q&A DETAIL
Paper: Tu, Liu, Song, Zhang, *Understanding Real-World Concurrency Bugs in Go*.
ASPLOS 2019.
Our split: A owns the data pipeline and the statistics, B the build and run
environment, C the bug reproductions and the detector runs, D the claims file,
the report and this presentation.
Every number in the deck points at a file in the repository, and each page
carries its source in the footer.""")
prs.save(os.path.join(OUT, "S0-D.pptx"))
print("wrote S0-D.pptx")

# ============================================================ page 1: problem
prs, s = new_deck()
text(s, Inches(0.67), Inches(0.48), Inches(12.0), Inches(0.79),
     ["Go's concurrency bugs are not shared-memory races"],
     TITLE_SZ, bold=True, color=NAVY, label="S1 title")
text(s, Inches(0.67), Inches(1.31), Inches(12.0), Inches(0.5),
     ["171 concurrency bugs in six production Go programs (paper Table 5)"],
     BODY_SZ, color=GREY, label="S1 subtitle")

s.shapes.add_picture(FIG, Inches(0.67), Inches(2.05), width=Inches(6.25))

text(s, Inches(7.10), Inches(2.00), Inches(5.55), Inches(3.30),
     ["171 bugs", "6 production Go projects",
      "Message passing causes 49 of the 85 blocking bugs",
      "The paper's own detectors: deadlock 2 of 21, race 10 of 20"],
     BODY_SZ, color=NAVY, space=14, label="S1 bullets", wrap_ok=True)

text(s, Inches(0.67), Inches(5.50), Inches(12.0), Inches(0.60),
     ["Ours: 94 of the 169 bugs are not classical shared-memory races"],
     EMPH_SZ, bold=True, color=NAVY, label="S1 emphasis")
source(s, "Paper Tables 5, 6, 8, 12  ·  scripts/parse_dataset.py  ·  docs/claims.md")
page_number(s, 1)
notes(s, """SLIDE 1 | D | Target: 20 seconds | Group timing: 0:08-0:28

SPEECH
The paper collected 171 bugs from six production Go programs.
The surprise: message passing, not shared memory, causes 49 of the 85 blocking bugs.
And Go's own detectors miss most - deadlock 2 of 21, race 10 of 20.

SOURCES
scripts/parse_dataset.py (PAPER[5], PAPER[6])
docs/claims.md, Claim 1 and Claim 3
Tu et al., Understanding Real-World Concurrency Bugs in Go, ASPLOS 2019, Tables 5, 6, 8, 12.
https://songlh.github.io/paper/go-study.pdf

Q&A DETAIL
171 = 85 blocking + 86 non-blocking, the paper's Table 5 total row.
The 49 comes from paper Table 6 by adding the three message-passing cause
columns: Chan 29 + ChanWith 16 + MessagingLib 4 = 49 of the 85 cause
assignments; the other 36 are Mutex 28 + RWMutex 5 + Wait 3.
The detector figures are the paper's, not ours: the deadlock detector fires on
2 of 21 reproduced blocking bugs (Table 8), the race detector on 10 of 20
reproduced non-blocking bugs (Table 12). We quote them as the paper's because
our own coverage is not measured yet - C's pages 5 and 6 show exactly how far
our measurements reach.
94 of 169 is our count of records carrying a non-traditional label
(docs/claims.md, Claim 2). Our level-1 recomputation of these cells is
A's page 4.""")
prs.save(os.path.join(OUT, "S1-D.pptx"))
print("wrote S1-D.pptx")

# =============================================================== page 2: scope
prs, s = new_deck()
text(s, Inches(0.67), Inches(0.48), Inches(12.0), Inches(0.79),
     ["What we replicated: three layers"], TITLE_SZ, bold=True, color=NAVY,
     label="S2 title")
text(s, Inches(0.67), Inches(1.31), Inches(12.0), Inches(0.5),
     ["Each layer is a separate experiment, and each supports only its own claim"],
     BODY_SZ, color=GREY, label="S2 subtitle")

rows = [
    ["Layer", "What we did", "Artefact"],
    ["L1 - statistics", "Recompute the paper's five tables", "results/tables/*.csv"],
    ["L2 - reproduction", "Rebuild bugs, re-run the detectors", "repro/*/logs"],
    ["Extension", "Loop capture, go 1.21 vs 1.22", "results/ext/*.md"],
]
table(s, Inches(0.67), Inches(2.05), Inches(12.0), Inches(3.25), rows,
      [3.0, 5.6, 3.4], row_h=0.8)

text(s, Inches(0.67), Inches(5.50), Inches(12.0), Inches(0.60),
     ["Every level-2 number says extracted_model or original_application"],
     EMPH_SZ, bold=True, color=TEAL, label="S2 emphasis")
source(s, "report/main.tex §1.3  ·  docs/claims.md  ·  docs/environment.md")
page_number(s, 2)
notes(s, """SLIDE 2 | D | Target: 17 seconds | Group timing: 0:28-0:45

SPEECH
We split the replication into three layers.
L1 recomputes the paper's tables; L2 rebuilds the bugs and re-runs the detectors; the extension measures the loop-variable change on one workload.
Every level-2 number says extracted_model or original_application.

SOURCES
report/main.tex §1.3 (scope)
docs/claims.md
docs/environment.md
repro/week2-results.md, repro/week3-results.md

Q&A DETAIL
Level one: 169 commit-backed records, 83 blocking and 86 non-blocking,
written to results/tables/*.csv by scripts/parse_dataset.py.
Level two: three extracted models, plus one application-level bug
(grpc-793) built from the real upstream grpc-go tree - C's pages 5 and 6.
Extension: measured on one extracted workload. Under go 1.21 semantics the
loop-capture symptom appears in 3 of 3 trials, under go 1.22 it is absent in
3 of 3. We state it as a mechanism result on one workload, not as a claim
about the paper's eleven real programs.
The extracted_model / original_application label is not bookkeeping: the
paper's Table 8 coverage is an application-level measurement, so a number
from an extracted model cannot be compared with it.""")
prs.save(os.path.join(OUT, "S2-D.pptx"))
print("wrote S2-D.pptx")

# ============================================================ page 9: verdict
prs, s = new_deck()
text(s, Inches(0.67), Inches(0.48), Inches(12.0), Inches(0.79),
     ["Conclusion"], TITLE_SZ, bold=True, color=NAVY, label="S9 title")
text(s, Inches(0.67), Inches(1.31), Inches(12.0), Inches(0.5),
     ["Overall verdict: partially reproduced"], BODY_SZ, color=GREY,
     label="S9 subtitle")

rows = [
    ["Claim", "Verdict"],
    ["C1 - taxonomy (T5, T6)", "supported"],
    ["C2 - causes and fixes (T7/9/10)", "supported for the counts, not extended"],
    ["C3 - detector gap (T8/12)", "supported in the paper, inconclusive for us"],
]
table(s, Inches(0.67), Inches(2.05), Inches(12.0), Inches(3.25), rows,
      [5.2, 6.8], row_h=0.8)

text(s, Inches(0.67), Inches(5.50), Inches(12.0), Inches(0.60),
     ["Still missing: coverage over complete applications"],
     EMPH_SZ, bold=True, color=TEAL, label="S9 emphasis")
source(s, "report/main.tex  ·  docs/claims.md  ·  docs/weekly-log.md")
page_number(s, 9)
notes(s, """SLIDE 9 | D | Target: 15 seconds | Group timing: 4:45-5:00

SPEECH
Verdict: partially reproduced.
The taxonomy and the fix-strategy counts reproduce exactly; every difference has a named cause.
Our detector coverage is unmeasured, so claim three stays inconclusive.

SOURCES
report/main.tex, conclusion
docs/claims.md (Claim 1, Claim 2, Claim 3)
docs/weekly-log.md

Q&A DETAIL
Claim 1 supported: under the paper's own assignment convention every cell of
Tables 5, 6 and 7 matches - see A's page 4.
Claim 2 supported for the counts: 94 of 169 records (55.6 %) carry a
non-traditional label, and Tables 9 and 10 match in every cell. We
deliberately do not extend the paper's claim beyond this dataset.
Claim 3: the paper's 2 of 21 deadlock and 10 of 20 race findings are the
paper's; our own comparable coverage is unmeasured, so we report the
negative result rather than an estimate.
Overall: partially reproduced. If asked why not simply "reproduced": because
our comparable coverage over complete applications is still unmeasured, and we
would rather report that gap than fill it with an estimate. The extension is
measured, but only at the scale of one extracted workload.""")
prs.save(os.path.join(OUT, "S9-D.pptx"))
print("wrote S9-D.pptx")
print("all four pages passed the fit check")
