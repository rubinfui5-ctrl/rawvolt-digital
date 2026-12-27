#!/usr/bin/env python
"""RAWVOLT Digital Stream v1 — Dec 27 2026.
Generates the first zero-COGS products from the brand spec (Arial Black, ice
#9FD8E8 on ink #0B0F11 — pulled from rawvolt-videos/index.html render CSS):

  out/wallpaper_pack/   12x 4K phone wallpapers  (FREE email magnet)
  out/manifesto_free.pdf  6-page brand manifesto (magnet, includes wallpapers link)
  out/The_Standard_Codex.pdf  90-day discipline system (PAID, Shopify digital)

Run: python generate_assets.py
"""
import os

import fpdf
from PIL import Image, ImageDraw, ImageFont

INK = (11, 15, 17)        # #0B0F11
ICE = (159, 216, 232)     # #9FD8E8
ICE_DIM = (111, 139, 149)  # #6F8B95
SNOW = (238, 244, 246)

BLACK = r"C:\Windows\Fonts\ariblk.ttf"
ARIALBD = r"C:\Windows\Fonts\arialbd.ttf"

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
WALLS = os.path.join(OUT, "wallpaper_pack")
W, H = 2160, 3840  # 4K portrait phone

WALLPAPER_LINES = [
    ("RAWVOLT", None),
    ("RAWVOLT", "LOCKED LIKE YOUR WORD"),
    ("THE STANDARD", "IS NOT FOR SALE"),
    ("STANDARDS DON'T", "NEGOTIATE"),
    ("NO LOUD LOGOS.", "JUST THE STANDARD."),
    ("HEAVYWEIGHT FLEECE.", "CLEAN LINES. ICE MARK."),
    ("16 YEARS ON THE DOORS.", "ZERO EXCUSES."),
    ("YOUR WORD", "IS THE PRODUCT"),
    ("THE ICE MARK", "NEVER RAISES ITS VOICE"),
    ("COLD OUTSIDE.", "STANDARD INSIDE."),
    ("KEEP YOUR WORD.", "WEAR THE MARK."),
    ("RAWVOLT", "LUXURY STREETWEAR"),
]


def font(size: int, path: str = BLACK):
    return ImageFont.truetype(path, size)


def draw_center(d: ImageDraw.ImageDraw, y: int, text: str, f,
                fill, tracking: int = 0) -> None:
    if tracking:
        text = (" " * 1).join(list(text)) if tracking == 1 else text
    bbox = d.textbbox((0, 0), text, font=f)
    w = bbox[2] - bbox[0]
    d.text(((W - w) / 2 - bbox[0], y), text, font=f, fill=fill)


def wallpaper(main: str, sub, inverted: bool, idx: int) -> str:
    bg, fg, dim = (ICE, INK, INK) if inverted else (INK, ICE, ICE_DIM)
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    # faint ice-glow rectangle, mark territory
    glow = tuple(int(c * 0.5 + (fg if not inverted else bg)[i] * 0.5)
                 for i, c in enumerate(bg))
    d.rectangle([180, H * 0.40, W - 180, H * 0.62], outline=glow, width=6)
    f_main = font(300 if len(main) <= 12 else 190)
    f_sub = font(72, ARIALBD)
    draw_center(d, H * 0.44, main, f_main, fg)
    if sub:
        draw_center(d, H * 0.56, sub, f_sub, dim)
    draw_center(d, H - 260, "R A W V O L T", font(56, ARIALBD), dim)
    path = os.path.join(WALLS, f"rawvolt_wall_{idx:02d}.png")
    img.save(path, optimize=False)
    return path


def build_wallpapers() -> int:
    os.makedirs(WALLS, exist_ok=True)
    for i, (main, sub) in enumerate(WALLPAPER_LINES, 1):
        inverted = i % 4 == 0  # every 4th inverted ice-on-ink
        wallpaper(main, sub, inverted, i)
    return len(WALLPAPER_LINES)


class Codex(fpdf.FPDF):
    def footer(self):
        if self.page_no() > 1:
            self.set_y(-42)
            self.set_font("ArialBD", "", 11)
            self.set_text_color(*ICE_DIM)
            self.cell(0, 10, "RAWVOLT — THE STANDARD CODEX", align="C")


def base_pdf() -> Codex:
    pdf = Codex(unit="pt", format=(595, 842))  # A5-ish, phone-friendly
    pdf.add_font("Black", "", BLACK)
    pdf.add_font("ArialBD", "", ARIALBD)
    pdf.set_auto_page_break(auto=True, margin=56)
    pdf.set_margins(56, 56, 56)
    return pdf


def cover(pdf: Codex, title: str, sub: str, tagline: str) -> None:
    pdf.add_page()
    pdf.set_fill_color(*INK)
    pdf.rect(0, 0, 595, 842, "F")
    pdf.set_y(250)
    pdf.set_font("Black", "", 52)
    pdf.set_text_color(*ICE)
    pdf.cell(0, 60, "RAWVOLT", align="C")
    pdf.ln(78)
    pdf.set_font("ArialBD", "", 20)
    pdf.set_text_color(*SNOW)
    pdf.cell(0, 28, title, align="C")
    pdf.ln(46)
    pdf.set_font("ArialBD", "", 13)
    pdf.set_text_color(*ICE_DIM)
    pdf.multi_cell(0, 20, sub, align="C")
    pdf.set_y(740)
    pdf.set_font("ArialBD", "", 11)
    pdf.cell(0, 16, tagline, align="C")


STANDARDS = [
    ("SAY LESS", "The word is the product. Announce it once. Then be it."),
    ("KEEP THE WORD", "A kept promise compounds. A broken one audits you forever."),
    ("SHOW UP EARLY", "The doors taught it first: early is on time."),
    ("TRAIN DAILY", "The body carries the standard. 30 minutes, no debate."),
    ("DRESS LIKE IT MATTERS", "Clean lines. No loud logos. The standard is quiet."),
    ("SPEAK TO THE POINT", "Short sentences. Zero filler. Ice doesn't ramble."),
    ("FINISH WHAT YOU START", "Half-built is same as not built. Close it."),
    ("CARRY THE LOAD", "Nobody hears the complaint. They see the result."),
    ("PROTECT THE CIRCLE", "Loyalty is the first luxury."),
    ("NO EXCUSES", "16 years on the doors. Zero excuses. Same rule."),
    ("COUNT THE COST", "Know what it takes. Pay it. Stop negotiating."),
    ("LEAVE IT BETTER", "Every room, every rep, every day."),
]


def standards_page(pdf: Codex) -> None:
    pdf.add_page()
    pdf.set_font("Black", "", 22)
    pdf.set_text_color(*INK)
    pdf.cell(0, 30, "THE 12 STANDARDS")
    pdf.ln(14)
    pdf.set_font("ArialBD", "", 9)
    pdf.set_text_color(*ICE_DIM)
    pdf.cell(0, 14, "Pick 3. Log them daily for 90 days. Review every Sunday.")
    pdf.ln(22)
    for name, line in STANDARDS:
        pdf.set_font("ArialBD", "", 13)
        pdf.set_text_color(*INK)
        pdf.cell(0, 18, name)
        pdf.ln(17)
        pdf.set_font("ArialBD", "", 9.5)
        pdf.set_text_color(*ICE_DIM)
        pdf.multi_cell(0, 13, line)
        pdf.ln(7)


def how_it_works(pdf: Codex) -> None:
    pdf.add_page()
    pdf.set_font("Black", "", 22)
    pdf.set_text_color(*INK)
    pdf.cell(0, 30, "HOW IT WORKS")
    pdf.ln(20)
    steps = [
        ("1. PICK 3", "Three standards from page 3. Write them on the pledge page. Sign it."),
        ("2. LOG DAILY", "One line a night: what you said, did you keep it. Y or N. 90 lines total."),
        ("3. REVIEW SUNDAY", "Six review pages. Score the week. Cut what failed. Keep what held."),
        ("4. CLOSE THE BOOK", "Day 90: signed, scored, done. That's a standard, held."),
    ]
    for head, body in steps:
        pdf.set_font("ArialBD", "", 14)
        pdf.set_text_color(*INK)
        pdf.cell(0, 20, head)
        pdf.ln(19)
        pdf.set_font("ArialBD", "", 10.5)
        pdf.set_text_color(*ICE_DIM)
        pdf.multi_cell(0, 15, body)
        pdf.ln(12)


def pledge(pdf: Codex) -> None:
    pdf.add_page()
    pdf.set_font("Black", "", 22)
    pdf.set_text_color(*INK)
    pdf.cell(0, 30, "THE PLEDGE")
    pdf.ln(24)
    pdf.set_font("ArialBD", "", 12)
    pdf.set_text_color(*ICE_DIM)
    pdf.multi_cell(0, 18,
                   "For the next 90 days I hold these three standards.\n"
                   "Not for applause. Because my word is the product.")
    pdf.ln(28)
    pdf.set_font("ArialBD", "", 11)
    pdf.set_text_color(*INK)
    for i in (1, 2, 3):
        pdf.cell(0, 20, f"STANDARD {i}:  ", )
        pdf.line(130, pdf.get_y() + 15, 540, pdf.get_y() + 15)
        pdf.ln(38)
    pdf.ln(26)
    pdf.cell(0, 20, "SIGNED:  ")
    pdf.line(105, pdf.get_y() + 15, 400, pdf.get_y() + 15)
    pdf.ln(38)
    pdf.cell(0, 20, "DATE:     ")
    pdf.line(105, pdf.get_y() + 15, 400, pdf.get_y() + 15)


def log_grid(pdf: Codex, start_day: int, days: int) -> None:
    pdf.add_page()
    pdf.set_font("Black", "", 18)
    pdf.set_text_color(*INK)
    pdf.cell(0, 26, f"DAILY LOG — DAYS {start_day}-{start_day + days - 1}")
    pdf.ln(18)
    pdf.set_font("ArialBD", "", 9)
    pdf.set_text_color(*ICE_DIM)
    pdf.cell(0, 14, "What I said I'd do                                    Kept? Y / N")
    pdf.ln(16)
    for d in range(start_day, start_day + days):
        pdf.set_font("ArialBD", "", 10)
        pdf.set_text_color(*ICE)
        pdf.cell(34, 22, f"{d:02d}")
        pdf.set_draw_color(*ICE_DIM)
        pdf.line(100, pdf.get_y() + 16, 480, pdf.get_y() + 16)
        pdf.set_text_color(*ICE_DIM)
        pdf.cell(30, 22, "", )
        pdf.cell(20, 22, "Y/N")
        pdf.ln(22)


def review(pdf: Codex, week: int) -> None:
    pdf.add_page()
    pdf.set_font("Black", "", 18)
    pdf.set_text_color(*INK)
    pdf.cell(0, 26, f"WEEKLY REVIEW — WEEK {week}")
    pdf.ln(20)
    pdf.set_font("ArialBD", "", 10.5)
    pdf.set_text_color(*ICE_DIM)
    for q in ("Days kept __ / 7",
              "The standard I broke most: ______________________",
              "Why it broke: __________________________________",
              "What changes Monday: ___________________________",
              "Score this week out of 10: ______"):
        pdf.multi_cell(0, 22, q)
        pdf.ln(6)


def closing(pdf: Codex, cta: str) -> None:
    pdf.add_page()
    pdf.set_fill_color(*INK)
    pdf.rect(0, 0, 595, 842, "F")
    pdf.set_y(300)
    pdf.set_font("Black", "", 30)
    pdf.set_text_color(*ICE)
    pdf.cell(0, 40, "STANDARD, HELD.", align="C")
    pdf.ln(60)
    pdf.set_font("ArialBD", "", 12)
    pdf.set_text_color(*SNOW)
    pdf.multi_cell(0, 20, cta, align="C")
    pdf.set_y(760)
    pdf.set_font("ArialBD", "", 9)
    pdf.set_text_color(*ICE_DIM)
    pdf.cell(0, 14, "RAWVOLT — LUXURY STREETWEAR", align="C")


def build_codex() -> str:
    pdf = base_pdf()
    cover(pdf, "THE STANDARD CODEX",
          "90 days. One line a night.\nStandards don't negotiate.",
          "RAWVOLT DIGITAL — EDITION ONE")
    how_it_works(pdf)
    standards_page(pdf)
    pledge(pdf)
    for w in range(1, 13):
        review(pdf, w)
    for start in (1, 11, 21, 31, 41, 51, 61, 71, 81):
        log_grid(pdf, start, 10)
    closing(pdf, "You held it. Now wear it.\n"
                 "deals.thatsonmeandyou.com\n"
                 "utm: codex_complete — 10% off with code ICESTANDARD")
    path = os.path.join(OUT, "The_Standard_Codex.pdf")
    pdf.output(path)
    return path


def build_manifesto() -> str:
    pdf = base_pdf()
    cover(pdf, "LOCKED LIKE YOUR WORD",
          "The RAWVOLT manifesto — free.\nWhat the ice mark means.",
          "FREE — RAWVOLT DIGITAL")
    pdf.add_page()
    pdf.set_font("Black", "", 20)
    pdf.set_text_color(*INK)
    pdf.cell(0, 28, "WHERE THE MARK COMES FROM")
    pdf.ln(18)
    pdf.set_font("ArialBD", "", 11)
    pdf.set_text_color(*ICE_DIM)
    pdf.multi_cell(0, 17,
                   "The man behind RAWVOLT spent 16 years working the doors.\n\n"
                   "On the doors, your word is the whole product. You say the "
                   "line once, calm, and it holds. No shouting. No second "
                   "chances. The ones who last don't raise their voice — they "
                   "raise their standard.\n\n"
                   "That's the ice mark. Cold surface. Kept word. Luxury "
                   "that doesn't need to tell you it's luxury.")
    pdf.ln(12)
    pdf.set_font("Black", "", 20)
    pdf.set_text_color(*INK)
    pdf.cell(0, 28, "THE 12 STANDARDS")
    pdf.ln(16)
    pdf.set_font("ArialBD", "", 10.5)
    pdf.set_text_color(*ICE_DIM)
    for name, _ in STANDARDS[:6]:
        pdf.cell(0, 18, "  " + name)
        pdf.ln(18)
    pdf.multi_cell(0, 16, "The full 12 — and the 90-day system that holds them — "
                          "live in The Standard Codex.")
    closing(pdf, "Free 4K wallpaper pack with this manifesto.\n"
                 "deals.thatsonmeandyou.com")
    path = os.path.join(OUT, "manifesto_free.pdf")
    pdf.output(path)
    return path


def main() -> None:
    n = build_wallpapers()
    print(f"wallpapers: {n} files -> {WALLS}")
    for fn in (build_codex, build_manifesto):
        p = fn()
        print(f"{os.path.basename(p)}: {os.path.getsize(p)} bytes")


if __name__ == "__main__":
    main()
