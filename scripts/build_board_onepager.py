"""Build the one-page board PDF (deliverables/store13_board_onepager.pdf).

Usage: python scripts/build_board_onepager.py deliverables/store13_board_onepager.pdf
Style matches Maven Hardware's Weekly Store Recap: dark green band, light green panels.
"""
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

GREEN = colors.HexColor("#1F4E3D"); PANEL = colors.HexColor("#E8F0EC")
INK = colors.HexColor("#1F2328"); MUTED = colors.HexColor("#5F6B66"); WHITE = colors.white
PAGE_W, PAGE_H = letter; BAND_H = 1.05 * inch; M = 0.6 * inch; CW = PAGE_W - 2 * M

base = ParagraphStyle("base", fontName="Helvetica", fontSize=9.4, leading=12.4, textColor=INK)
h2 = ParagraphStyle("h2", parent=base, fontName="Helvetica-Bold", fontSize=11, textColor=GREEN, spaceBefore=7, spaceAfter=4)
h3 = ParagraphStyle("h3", parent=base, fontName="Helvetica-Bold", fontSize=10, textColor=GREEN, spaceAfter=3)
head = ParagraphStyle("hd", parent=base, fontSize=11.2, leading=15)
small = ParagraphStyle("sm", parent=base, fontSize=7.6, leading=9.8, textColor=MUTED)
tile_l = ParagraphStyle("tl", parent=base, fontName="Helvetica-Bold", fontSize=7.4, textColor=GREEN)
tile_v = ParagraphStyle("tv", parent=base, fontName="Helvetica-Bold", fontSize=19, leading=24, textColor=GREEN)
tile_s = ParagraphStyle("ts", parent=base, fontSize=7.6, leading=9.8, textColor=MUTED)
cell = ParagraphStyle("c", parent=base, fontSize=8.6, leading=11)
cellh = ParagraphStyle("ch", parent=cell, fontName="Helvetica-Bold", textColor=GREEN)

def panel(fl, width, pad=9):
    t = Table([[f] for f in fl], colWidths=[width])
    t.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), PANEL), ("ROUNDEDCORNERS", [5,5,5,5]),
        ("LEFTPADDING", (0,0), (-1,-1), pad), ("RIGHTPADDING", (0,0), (-1,-1), pad),
        ("TOPPADDING", (0,0), (-1,-1), 2), ("BOTTOMPADDING", (0,0), (-1,-1), 2),
        ("TOPPADDING", (0,0), (-1,0), pad-1), ("BOTTOMPADDING", (0,-1), (-1,-1), pad-1)]))
    return t

def row(panels, gap):
    n = len(panels); t = Table([panels], colWidths=[(CW+gap)/n]*n)
    t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),0),
        ("RIGHTPADDING",(0,0),(-1,-1),gap),("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),0)]))
    t.hAlign = "LEFT"; return t

def header(c, doc):
    c.saveState(); c.setFillColor(GREEN); c.rect(0, PAGE_H-BAND_H, PAGE_W, BAND_H, stroke=0, fill=1)
    c.setFillColor(WHITE); c.setFont("Helvetica-Bold", 22); c.drawString(M, PAGE_H-0.5*inch, "Store #13 Recommendation")
    c.setFont("Helvetica", 10.5)
    c.drawString(M, PAGE_H-0.78*inch, "Board meeting of December 14, 2026  ·  Maven Hardware  ·  For the Board")
    c.restoreState()

s = []
s += [Paragraph("1. RECOMMENDATION", h2), panel([Paragraph(
    "<b>Do not approve store #13 at this meeting.</b> Make <b>Coos Bay</b> the lead candidate, pass on Redmond, "
    "hold Newberg, and bring a go or no-go decision back by <b>end of Q1 2027</b>, once store-level profit data "
    "and Riverside's <b>18-month</b> results are in.", head)], CW, pad=11)]

s.append(Paragraph("2. THE NUMBERS", h2))
tiles = [("MATURE STORE SALES", "$84 / sq ft", "11 stores, FY2025 (range $78 to $97)"),
         ("YEAR-1 FORECAST MISS", "-12.3%", "Average of last 3 openings vs forecast"),
         ("RIVERSIDE (NEWEST)", "$61 / sq ft", "Annualized; missed Year-1 by 17.5%"),
         ("BEND MEMBERS IN REDMOND", "21%", "About 5,200 of 24,800 members")]
gap = 0.14*inch; tw = (CW+gap)/4 - gap
s.append(row([panel([Paragraph(l, tile_l), Paragraph(v, tile_v), Paragraph(sb, tile_s)], tw) for l, v, sb in tiles], gap))

s.append(Paragraph("3. THE THREE TOWNS", h2))
rows = [["", "Redmond", "Newberg", "Coos Bay"],
 ["Year-1 sales, forecast less 12.3%", "<b>$2.63M</b>", "<b>$2.37M</b>", "<b>$1.75M</b>"],
 ["Population 2025 / 5-year change", "<b>38,199</b> / <b>+19.6%</b>", "<b>26,720</b> / <b>+11.4%</b>", "<b>16,204</b> / <b>-1.9%</b>"],
 ["Median household income", "<b>$84,164</b>", "<b>$93,232</b>", "<b>$56,524</b>"],
 ["Big-box competition", "Home Depot, Lowe's in town", "Home Depot <b>8</b> mi", "None within about <b>44</b> mi"],
 ["Sales taken from our stores", "About <b>$0.39M</b> from Bend", "Unknown, from Woodburn", "About <b>$0</b>"],
 ["Annual lease / build-out", "<b>$390K</b> / <b>$2.1M</b>", "<b>$460K</b> / <b>$2.3M</b>", "<b>$250K</b> / <b>$1.7M</b>"],
 ["Gross profit after lease per $1 built", "<b>$0.21</b>", "<b>$0.18</b>", "<b>$0.22</b>"],
 ["Verdict", "<b>Pass</b>", "<b>Hold</b>", "<b>Lead candidate</b>"]]
data = [[Paragraph(c, cellh if (i == 0 or j == 0) else cell) for j, c in enumerate(r)] for i, r in enumerate(rows)]
cw0 = 2.25*inch; t = Table(data, colWidths=[cw0] + [(CW-cw0)/3]*3)
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),PANEL),("ROUNDEDCORNERS",[5,5,5,5]),
  ("LINEBELOW",(0,0),(-1,-2),0.4,colors.white),("LINEBELOW",(0,0),(-1,0),0.8,GREEN),
  ("BACKGROUND",(3,0),(3,-1),colors.HexColor("#D3E3DA")),
  ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),2.2),("BOTTOMPADDING",(0,0),(-1,-1),2.2),
  ("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),7)]))
s.append(t)

s.append(Paragraph("4. WHY", h2))
sw = (CW+gap)/2 - gap
s.append(row([
 panel([Paragraph("Why not now", h3),
   Paragraph("&bull; All <b>3</b> recent openings missed Real Estate's Year-1 forecast, by <b>8.5%</b> to <b>17.5%</b>.", base),
   Paragraph("&bull; Riverside, the newest, is still at <b>$61</b> per sq ft against <b>$84</b> for mature stores.", base),
   Paragraph("&bull; We have no store-level payroll or operating costs, so no site's payback can be shown yet.", base)], sw),
 panel([Paragraph("Why Coos Bay leads", h3),
   Paragraph("&bull; Only open market: no big box within about <b>44</b> mi, no Maven store within <b>75</b> mi.", base),
   Paragraph("&bull; Lowest cost: <b>$250K</b> lease, <b>$1.7M</b> build-out.", base),
   Paragraph("&bull; Risks: small, flat, lower-income town; <b>150</b>-mile truck run from Albany.", base)], sw)], gap))

s.append(Paragraph("5. NEXT STEPS", h2))
acts = [("Store-by-store profit report, Coos Bay payback, and Riverside's 18-month results", "Finance", "Feb 27, 2027"),
        ("Coos Bay site visit and truck-run cost; Bend and Woodburn sales by customer ZIP code", "Real Estate and Operations", "Mar 15, 2027"),
        ("Bring a go or no-go decision on Coos Bay to the Board", "Zeus Martinez", "Mar 31, 2027")]
s.append(panel([Paragraph(f"{i}. {a} &mdash; {w} &mdash; by {d}", base) for i, (a, w, d) in enumerate(acts, 1)], CW, pad=11))

s.append(Spacer(1, 7))
rule = Table([[""]], colWidths=[CW], rowHeights=[1]); rule.setStyle(TableStyle([("LINEABOVE",(0,0),(-1,-1),0.8,GREEN)])); s.append(rule)
s.append(Paragraph("<font color='#1F4E3D'><b>Data checks:</b></font> Profit figures stop at gross profit after lease; payroll and other store costs are not in our files. "
 "Bend sales from Redmond use loyalty sign-up towns as a stand-in, assuming half would move. Woodburn's loss to Newberg is unknown. "
 "The 12.3% forecast correction rests on only 3 openings. Population is for city limits, not trade areas. "
 "Sources: Finance FY2025 results; Real Estate site file; Portland State University population estimates (Dec 2025); Census via Data USA (2024); Home Depot and Lowe's store locators (Dec 6, 2026).", small))

doc = SimpleDocTemplate(sys.argv[1], pagesize=letter, leftMargin=M, rightMargin=M, topMargin=BAND_H+0.12*inch,
  bottomMargin=0.45*inch, title="Store #13 Recommendation - Board, Dec 14 2026", author="Maven Hardware")
doc.build(s, onFirstPage=header, onLaterPages=header)
from pypdf import PdfReader
print("pages", len(PdfReader(sys.argv[1]).pages))
