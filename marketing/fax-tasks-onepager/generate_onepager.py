#!/usr/bin/env python3
"""
Generate the Stream fax-and-tasks one-pager (US Letter, portrait).

Outputs next to this script:
  - stream-fax-tasks-onepager.pdf   shareable / print-ready
  - stream-fax-tasks-onepager.png   high-res render for email/Slack/slides
  - stream-fax-tasks-qr.png         standalone QR (intermediate)

River Records mark only, no co-brand. Layout helpers and colours follow
marketing/nnpen-onepager/generate_onepager.py.

The words come from copy.md, which also carries the facts-and-status table.
Change both together. Every item carries a status tag (PRO / ADD-ON /
EARLY ACCESS); do not drop a tag without checking the flag in ai-scribe.

Usage:
    pip install "qrcode[pil]" reportlab pymupdf
    python generate_onepager.py
"""

import os
import qrcode
from qrcode.constants import ERROR_CORRECT_Q
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ICON = os.path.join(ROOT, "public", "RiverRecords_Logo_Icon_Color_200x200.png")
QR_TMP = os.path.join(HERE, "stream-fax-tasks-qr.png")
PDF = os.path.join(HERE, "stream-fax-tasks-onepager.pdf")
PNG = os.path.join(HERE, "stream-fax-tasks-onepager.png")

URL = ("https://www.riverrecords.ai/book-demo/"
       "?utm_source=onepager&utm_medium=print&utm_campaign=fax-tasks")

NAVY   = HexColor("#24599e")
DARK   = HexColor("#0c2747")
TEAL   = HexColor("#1f8e96")
TEALLT = HexColor("#7fd0d6")
INK    = HexColor("#20303a")
MUTE   = HexColor("#5d6b76")
RULE   = HexColor("#d7dee4")
WHITE  = HexColor("#ffffff")
BOXTXT = HexColor("#cdd8e6")   # body text on DARK, as in the nnpen offer box

PW, PH = letter            # 612 x 792
M = 50                     # margin
CW = PW - 2 * M            # content width


def wrap(c, text, font, size, maxw):
    words, lines, line = text.split(), [], ""
    for w in words:
        t = (line + " " + w).strip()
        if c.stringWidth(t, font, size) <= maxw:
            line = t
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def tracked(c, text, x, y, font, size, color, tracking=1.2):
    c.setFont(font, size)
    c.setFillColor(color)
    cx = x
    for ch in text:
        c.drawString(cx, y, ch)
        cx += c.stringWidth(ch, font, size) + tracking


def para(c, text, x, y, font, size, color, maxw, leading):
    c.setFillColor(color)
    for ln in wrap(c, text, font, size, maxw):
        c.setFont(font, size)
        c.drawString(x, y, ln)
        y -= leading
    return y


# ---- Status tags -----------------------------------------------------------
# PRO: on for every Stream Pro practice. ADD-ON: metered, on top of Pro.
# EARLY: built, switched on practice by practice (behind a per-practice flag).
PRO, ADDON, EARLY = "PRO", "ADD-ON", "EARLY ACCESS"


def tag(c, kind, x, y):
    """Draw a status pill with its left edge at x, baseline-aligned to y.
    Returns its width."""
    font, size = "Helvetica-Bold", 6.2
    tw = c.stringWidth(kind, font, size) + 0.6 * (len(kind) - 1)
    w, h = tw + 10, 10.5
    by = y - 2.4
    if kind == PRO:
        c.setFillColor(TEAL); c.roundRect(x, by, w, h, 5, stroke=0, fill=1)
        col = WHITE
    elif kind == ADDON:
        c.setFillColor(NAVY); c.roundRect(x, by, w, h, 5, stroke=0, fill=1)
        col = WHITE
    else:  # early access: outlined, dashed, so it reads as "not everyone yet"
        c.setStrokeColor(TEAL); c.setLineWidth(0.9); c.setDash(2, 1.4)
        c.setFillColor(WHITE); c.roundRect(x, by, w, h, 5, stroke=1, fill=1)
        c.setDash()
        col = TEAL
    tracked(c, kind, x + 5, y, font, size, col, 0.6)
    return w


# ---- Copy (mirror of copy.md) ----------------------------------------------
EYEBROW = "STREAM PRO  ·  FOR PRACTICE MANAGERS AND OPERATORS"
HEAD = ["The fax that comes in and the referral that",
        "goes out should both belong to someone."]
SUB = ("In most practices the first waits in a tray and the second lives in "
       "someone's memory. In Stream, outside paper goes to one Documents page, "
       "and each document filed to a patient goes to a named clinician to review. "
       "In early access, the plan from each visit becomes one shared task list, "
       "with a named person on each item. Your EHR keeps the record; Stream keeps "
       "the project. It works alongside any EHR: no integration, no write-back.")

ARRIVES = [
    ("Faxes, read on arrival.", ADDON,
     "On a number we provide (Inlet) or your own Spruce line (Connect). Each "
     "fax is read, summarized and matched to a patient for staff to confirm. "
     "A carrier retry is never billed twice."),
    ("Every patient document has a reviewer.", PRO,
     "Every document filed to a patient goes to a named clinician for review. "
     "Uploads take the same path."),
    ("One inbox, a queue per role.", EARLY,
     "Front desk opens on To file, clinicians on To review, and each row shows "
     "how long it has waited."),
    ("Multi-patient faxes are held.", PRO,
     "When 40 pages look like three patients, Stream stops and asks a person "
     "instead of guessing."),
    ("Filed under the problem.", EARLY,
     "The A1c in Tuesday's cardiology fax lands under diabetes, linked to its "
     "page. Nothing is filed into the chart without review."),
    ("Follow-ups the document asks for.", EARLY,
     "Proposed with the exact quote behind each one. None becomes a task until "
     "someone accepts it."),
]

LEAVES = [
    ("One task list for the practice.", EARLY,
     "Shared across the team and filtered by provider. A task linked to one of "
     "the patient's problems comes back up when that problem is next opened."),
    ("The plan becomes the list.", EARLY,
     "Sign the note, and each referral, lab, imaging study, follow-up visit and "
     "outside visit in the plan becomes a task, assigned to the clinician who "
     "signed. The practice sets what is tracked; uncheck any line you don't want."),
    ("Overdue, and what closes it.", EARLY,
     "Each task is flagged when it runs overdue. A referral is done when the "
     "consult note comes back, a lab when the result does."),
    ("Removed is not deleted.", EARLY,
     "Removing a task moves it to Withdrawn, marked with who removed it and "
     "when. Closed tasks show why they closed."),
]
CLOSING_NOTE = ("Closing a task is still one click: when the report comes back, "
                "someone on your team marks it done.")

LIMITS = [
    ("No EHR integration or write-back.", "The note copies over in one click."),
    ("It does not read your EHR.", "If a result arrives only there, Stream will not see it."),
    ("It sends no orders or referrals.", "They go out the way they do today. Stream tracks them."),
    ("It does not close tasks for you.", "Closing is one click, by a person."),
    ("No time-saved figure.", "Nobody has measured one, so we don't quote one."),
    ("Not for health systems.", "Built for independent practices, typically one to twenty clinicians."),
]

PRICE = ("Fax intake is a metered add-on to Stream Pro. Stream Inlet, on a number "
         "we provide: from $89/month for 500 pages, plus a $299 setup fee. Stream "
         "Connect, on your own Spruce line: from $59/month for 500 pages, $0 setup; "
         "Spruce bills its own subscription separately. Junk faxes are never billed.")

CTA = "Bring your fax volume and your referral list."
CTA2 = "We'll show you both on a call."
EA_LINE = ("Early access means exactly that: ask on the call and we will tell "
           "you where it stands for your practice.")


def make_qr():
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_Q, box_size=16, border=1)
    qr.add_data(URL)
    qr.make(fit=True)
    qr.make_image(fill_color="#0c2747", back_color="white").convert("RGB").save(QR_TMP)


def column(c, title, items, x, y, w):
    tracked(c, title, x, y, "Helvetica-Bold", 8.5, TEAL, 1.4)
    y -= 6
    c.setStrokeColor(RULE); c.setLineWidth(0.8); c.line(x, y, x + w, y)
    y -= 15
    for term, status, desc in items:
        c.setFont("Helvetica-Bold", 9.6); c.setFillColor(INK)
        c.drawString(x, y, term)
        tx = x + c.stringWidth(term, "Helvetica-Bold", 9.6) + 6
        tag(c, status, tx, y)
        y -= 12
        y = para(c, desc, x, y, "Helvetica", 8.3, MUTE, w, 10.6)
        y -= 6
    return y


def build():
    make_qr()
    c = canvas.Canvas(PDF, pagesize=letter)
    c.setTitle("Stream - fax handling and task tracking - one-pager")

    # ---- Header: River Records lockup only ----
    top = PH - 34
    ry = top - 46
    vcenter = (top + ry) / 2
    isz = 34
    c.drawImage(ImageReader(ICON), M, vcenter - isz / 2, isz, isz, mask="auto")
    c.setFont("Times-Bold", 19); c.setFillColor(INK)
    c.drawString(M + 43, vcenter + 1, "Stream")
    c.setFont("Helvetica", 7); c.setFillColor(MUTE)
    c.drawString(M + 43, vcenter - 10, "BY RIVER RECORDS")
    c.setFont("Helvetica-Bold", 7.5); c.setFillColor(INK)
    c.drawRightString(PW - M, vcenter + 2, "Fax handling and task tracking")
    c.setFont("Helvetica", 7); c.setFillColor(MUTE)
    c.drawRightString(PW - M, vcenter - 9,
                      "Built by physicians · Everything on this page is Stream Pro")
    c.setStrokeColor(RULE); c.setLineWidth(1); c.line(M, ry, PW - M, ry)

    # ---- Eyebrow / headline / subhead ----
    y = ry - 20
    tracked(c, EYEBROW, M, y, "Helvetica-Bold", 8.5, TEAL, 1.4)
    y -= 27
    c.setFont("Times-Bold", 23); c.setFillColor(NAVY)
    for ln in HEAD:
        c.drawString(M, y, ln)
        y -= 26
    y -= 2
    y = para(c, SUB, M, y, "Helvetica", 9.8, MUTE, CW, 13.4)

    # ---- Status key ----
    y -= 8
    kx = M
    c.setFont("Helvetica", 7.6); c.setFillColor(MUTE)
    for kind, label in [(PRO, "on for every Stream Pro practice"),
                        (ADDON, "metered, on top of Stream Pro"),
                        (EARLY, "built, switched on practice by practice")]:
        kx += tag(c, kind, kx, y) + 5
        c.setFont("Helvetica", 7.6); c.setFillColor(MUTE)
        c.drawString(kx, y, label)
        kx += c.stringWidth(label, "Helvetica", 7.6) + 16

    # ---- Two columns ----
    y -= 23
    gap = 26
    col_w = (CW - gap) / 2
    ya = column(c, "PAPER THAT ARRIVES", ARRIVES, M, y, col_w)
    xb = M + col_w + gap
    yb = column(c, "PLANS THAT LEAVE", LEAVES, xb, y, col_w)
    yb -= 1
    yb = para(c, CLOSING_NOTE, xb, yb, "Helvetica-Oblique", 8.3, INK, col_w, 10.6)
    y = min(ya, yb) - 4

    # ---- Limits box ----
    pad = 16
    lim_col = (CW - 2 * pad - 20) / 2
    rows = (len(LIMITS) + 1) // 2
    row_h = 22
    box_h = pad + 14 + rows * row_h + pad - 8
    box_y = y - box_h
    c.setFillColor(DARK)
    c.roundRect(M, box_y, CW, box_h, 9, stroke=0, fill=1)
    by = y - pad - 4
    tracked(c, "WHAT IT DOES NOT DO", M + pad, by, "Helvetica-Bold", 8, TEALLT, 1.4)
    by -= 17
    for i, (head, rest) in enumerate(LIMITS):
        col, row = i % 2, i // 2
        lx = M + pad + col * (lim_col + 20)
        ly = by - row * row_h
        c.setFont("Helvetica-Bold", 8.6); c.setFillColor(WHITE)
        c.drawString(lx, ly, head)
        para(c, rest, lx, ly - 10.5, "Helvetica", 7.9, BOXTXT, lim_col, 10)

    # ---- Price line ----
    y = box_y - 14
    y = para(c, PRICE, M, y, "Helvetica", 8.3, INK, CW, 10.8)

    # ---- Footer ----
    fy = y - 6
    c.setStrokeColor(RULE); c.setLineWidth(1); c.line(M, fy, PW - M, fy)
    qsize = 62
    qy = fy - 8 - qsize
    c.drawImage(ImageReader(QR_TMP), M, qy, qsize, qsize)
    fx = M + qsize + 14
    c.setFont("Helvetica-Bold", 11.5); c.setFillColor(NAVY)
    c.drawString(fx, fy - 20, CTA)
    c.drawString(fx, fy - 34, CTA2)
    c.setFont("Helvetica", 7.6); c.setFillColor(TEAL)
    c.drawString(fx, fy - 48, URL)
    c.setFont("Helvetica", 7.4); c.setFillColor(MUTE)
    c.drawString(fx, fy - 60, EA_LINE)

    c.showPage()
    c.save()

    # ---- PNG render ----
    try:
        import fitz
        doc = fitz.open(PDF)
        doc[0].get_pixmap(dpi=200).save(PNG)
    except Exception as e:
        print("PNG render skipped:", e)


if __name__ == "__main__":
    build()
    print("Wrote", PDF)
    print("Wrote", PNG)
