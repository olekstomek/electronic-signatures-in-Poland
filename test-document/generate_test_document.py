from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import ParagraphStyle
import math

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", F + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", F + "DejaVuSansMono.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("DV", 1, 0, "DVB"); addMapping("DV", 0, 0, "DV")

NAVY = HexColor("#1F3A5F")
TEAL = HexColor("#2A7F8E")
GOLD = HexColor("#C9A227")
RED = HexColor("#A23B2C")
GREY = HexColor("#5B6573")
LIGHT = HexColor("#EEF2F6")
LINE = HexColor("#C8D0DA")

W, H = A4
OUT = "qes_test_document.pdf"

c = canvas.Canvas(OUT, pagesize=A4, invariant=1, pageCompression=1, initialFontName="DV", initialFontSize=9)
c.setTitle("Test document – qualified electronic signature")
c.setAuthor("Test document")
c.setSubject("Reference file for comparing qualified electronic signatures (PAdES)")
c.setKeywords("test, PAdES, QES, qualified electronic signature, eIDAS")
c.setCreator("reportlab")

M = 50  # margin

# --- header band ---
c.setFillColor(NAVY)
c.rect(0, H - 92, W, 92, stroke=0, fill=1)
c.setFillColor(white)
c.setFont("DVB", 19)
c.drawString(M, H - 48, "Test document – qualified e-signature")
c.setFont("DV", 10)
c.drawString(M, H - 68, "Reference file for comparing electronic signatures (PAdES)")
c.setFillColor(GOLD)
c.rect(0, H - 96, W, 4, stroke=0, fill=1)

# --- metadata box ---
y0 = H - 200
c.setFillColor(LIGHT)
c.setStrokeColor(LINE)
c.roundRect(M, y0, 255, 88, 6, stroke=1, fill=1)
c.setFillColor(NAVY)
c.setFont("DVB", 10)
c.drawString(M + 12, y0 + 70, "Document metadata")
rows = [
    ("Identifier:", "TEST-QES-2026-001"),
    ("Version:", "1.0 (EN)"),
    ("Created:", "2026-11-30"),
    ("Format:", "PDF, 1 page, A4"),
]
for i, (k, v) in enumerate(rows):
    yy = y0 + 52 - i * 14
    c.setFont("DV", 8.5); c.setFillColor(GREY); c.drawString(M + 12, yy, k)
    c.setFont("DVM", 8.5); c.setFillColor(NAVY); c.drawString(M + 105, yy, v)


# --- graphic: document + seal + certificate chain ---
def seal(cx, cy, r):
    # rosette
    c.setFillColor(GOLD)
    p = c.beginPath()
    n = 24
    for i in range(2 * n):
        rr = r if i % 2 == 0 else r * 0.86
        a = math.pi * i / n
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(RED)
    c.circle(cx, cy, r * 0.74, stroke=0, fill=1)
    c.setStrokeColor(white); c.setLineWidth(1)
    c.circle(cx, cy, r * 0.62, stroke=1, fill=0)
    # key icon
    c.setStrokeColor(white); c.setLineWidth(2.2)
    c.circle(cx - r * 0.22, cy, r * 0.16, stroke=1, fill=0)
    c.line(cx - r * 0.06, cy, cx + r * 0.36, cy)
    c.line(cx + r * 0.36, cy, cx + r * 0.36, cy - r * 0.14)
    c.line(cx + r * 0.22, cy, cx + r * 0.22, cy - r * 0.11)

# document sheet
dx, dy, dw, dh = 400, H - 268, 112, 150
c.setFillColor(white); c.setStrokeColor(NAVY); c.setLineWidth(1.5)
p = c.beginPath()
p.moveTo(dx, dy); p.lineTo(dx + dw, dy); p.lineTo(dx + dw, dy + dh - 22)
p.lineTo(dx + dw - 22, dy + dh); p.lineTo(dx, dy + dh); p.close()
c.drawPath(p, stroke=1, fill=1)
c.setFillColor(LIGHT)
p = c.beginPath()
p.moveTo(dx + dw - 22, dy + dh); p.lineTo(dx + dw - 22, dy + dh - 22); p.lineTo(dx + dw, dy + dh - 22); p.close()
c.drawPath(p, stroke=1, fill=1)
c.setStrokeColor(LINE); c.setLineWidth(3)
for i, L in enumerate([90, 75, 85, 60, 80, 45]):
    c.line(dx + 14, dy + dh - 30 - i * 13, dx + 14 + L * dw / 120 * 0.85, dy + dh - 30 - i * 13)
# signature scribble
c.setStrokeColor(NAVY); c.setLineWidth(1.3)
p = c.beginPath(); p.moveTo(dx + 14, dy + 22)
p.curveTo(dx + 25, dy + 40, dx + 32, dy + 5, dx + 42, dy + 24)
p.curveTo(dx + 50, dy + 38, dx + 56, dy + 10, dx + 66, dy + 20)
c.drawPath(p, stroke=1, fill=0)
seal(dx + dw - 8, dy + 18, 30)

# certificate chain
cx0, cy0 = M, H - 300
c.setFont("DVB", 10); c.setFillColor(NAVY)
c.drawString(cx0, cy0 + 70, "Chain of trust")
chain = [("Root CA", "national root\ncertification authority"), ("Intermediate CA", "qualified trust\nservice provider"),
         ("Signer certificate", "end entity\n(key in QSCD/HSM)")]
bw, bh, gap = 100, 50, 18
for i, (t, s) in enumerate(chain):
    bx = cx0 + i * (bw + gap)
    c.setFillColor([NAVY, TEAL, GOLD][i]); c.setStrokeColor([NAVY, TEAL, GOLD][i])
    c.roundRect(bx, cy0, bw, bh, 5, stroke=0, fill=1)
    c.setFillColor(white); c.setFont("DVB", 9); c.drawCentredString(bx + bw / 2, cy0 + 34, t)
    c.setFont("DV", 7)
    for j, ln in enumerate(s.split("\n")):
        c.drawCentredString(bx + bw / 2, cy0 + 21 - j * 9, ln)
    if i < 2:
        ax = bx + bw + 3
        c.setStrokeColor(GREY); c.setFillColor(GREY); c.setLineWidth(1.5)
        c.line(ax, cy0 + bh / 2, ax + gap - 8, cy0 + bh / 2)
        p = c.beginPath(); p.moveTo(ax + gap - 6, cy0 + bh / 2)
        p.lineTo(ax + gap - 12, cy0 + bh / 2 + 4); p.lineTo(ax + gap - 12, cy0 + bh / 2 - 4); p.close()
        c.drawPath(p, stroke=0, fill=1)
c.setFont("DV", 7); c.setFillColor(GREY)
c.drawString(cx0, cy0 - 12, "Illustrative diagram. The actual chain depends on the provider and is recorded in the signature.")

# --- body text ---
st = ParagraphStyle("b", fontName="DV", fontSize=9.5, leading=14, textColor=HexColor("#222222"), spaceAfter=7)
h2 = ParagraphStyle("h", fontName="DVB", fontSize=11.5, leading=15, textColor=NAVY, spaceBefore=4, spaceAfter=5)
li = ParagraphStyle("l", parent=st, leftIndent=12, bulletIndent=2, spaceAfter=3, bulletFontName="DV", bulletFontSize=9.5)
mono = ParagraphStyle("m", parent=st, fontName="DVM", fontSize=9, textColor=NAVY)

story = [
    Paragraph("Purpose of this document", h2),
    Paragraph("This file is intended for technical testing only. Every qualified signature provider "
              "receives an <b>identical copy</b> of this file, so all differences between the output files "
              "come from the signing process itself: the PAdES structure, the certificate, the timestamp "
              "and the validation data.", st),
    Paragraph("Sample content", h2),
    Paragraph("I, the undersigned, declare that this document is a sample only and has no legal effect. "
              "Its content is not a contract, a declaration of intent or an application to any authority.", st),
    Paragraph("Diacritics test (Polish characters):", st),
    Paragraph("Zażółć gęślą jaźń. ZAŻÓŁĆ GĘŚLĄ JAŹŃ. ąćęłńóśźż ĄĆĘŁŃÓŚŹŻ", mono),
    Paragraph("What is compared after signing", h2),
]
for t in ["PAdES baseline level (B-B, B-T, B-LT, B-LTA) and signature subfilter (ETSI.CAdES.detached),",
          "key algorithm and length, and the hash function,",
          "certificate validity period and whether the key is single-use,",
          "issuer, certificate policies and QCStatements,",
          "timestamp and embedded OCSP/CRL data,",
          "file size growth and how the signature is appended (incremental update)."]:
    story.append(Paragraph(t, li, bulletText="•"))

frame = Frame(M, 150, W - 2 * M, H - 335 - 150, showBoundary=0, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
frame.addFromList(story, c)

# --- signature placeholder zone (centre-bottom, corners left free) ---
zx, zy, zw, zh = 150, 70, W - 300, 62
c.setStrokeColor(LINE); c.setLineWidth(1); c.setDash(4, 3)
c.roundRect(zx, zy, zw, zh, 6, stroke=1, fill=0)
c.setDash()
c.setFont("DV", 8); c.setFillColor(GREY)
c.drawCentredString(W / 2, zy + zh / 2 + 3, "Suggested position for the visible signature")
c.drawCentredString(W / 2, zy + zh / 2 - 9, "(page corners are left empty for providers with fixed positions)")

# footer
c.setStrokeColor(LINE); c.line(M, 50, W - M, 50)
c.setFont("DV", 7); c.setFillColor(GREY)
c.drawCentredString(W / 2, 38, "Test document · contains no personal data · TEST-QES-2026-001")

c.showPage()
c.save()
print(OUT)
