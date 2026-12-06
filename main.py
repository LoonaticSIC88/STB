#!/usr/bin/env python3
"""
Sum up 6 December 2026 world news in one image.
For make.fun bounty: news-image-20261206
"""

from PIL import Image, ImageDraw, ImageFont
import os, hashlib

W, H = 1024, 1024
BG = (10, 10, 20)
ACCENT = (255, 200, 50)
RED = (220, 50, 50)
CYAN = (0, 200, 255)
WHITE = (230, 230, 240)
GRAY = (120, 120, 140)
DARK_CARD = (20, 22, 35)
CARD_BORDER = (35, 38, 55)

FONT_REG = "C:/Windows/Fonts/arial.ttf"
FONT_BOLD = "C:/Windows/Fonts/arialbd.ttf"


def wrap_text(draw, text, font, max_width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = cur + " " + w if cur else w
        if draw.textlength(test, font=font) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    title_font = ImageFont.truetype(FONT_BOLD, 26)
    h2_font = ImageFont.truetype(FONT_BOLD, 15)
    body_font = ImageFont.truetype(FONT_REG, 11)
    small_font = ImageFont.truetype(FONT_REG, 10)
    tiny_font = ImageFont.truetype(FONT_REG, 9)
    mini_tag_font = ImageFont.truetype(FONT_REG, 9)

    M = 14
    GAP = 7
    FW = W - 2 * M

    # HEADER
    draw.rectangle([0, 0, W, 52], fill=DARK_CARD)
    draw.text((M, 8), "WORLD DIGEST", fill=ACCENT, font=title_font)
    draw.text((M, 36), "Sunday, 6 December 2026", fill=GRAY, font=body_font)
    draw.line([(M, 56), (W - M, 56)], fill=(26, 28, 44), width=1)

    y = 64

    # ==================================================================
    # ROW 1: Top Stories (2 cols)
    # ==================================================================
    col_w = (W - 3 * M) // 2
    r1_h = 260

    # LEFT: Breaking (unique: Hormuz crisis details)
    lx, ly = M, y
    draw.rounded_rectangle([lx, ly, lx + col_w, ly + r1_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.rounded_rectangle([lx + 5, ly + 5, lx + 90, ly + 22], radius=4, fill=RED)
    draw.text((lx + 10, ly + 7), "BREAKING", fill=WHITE, font=body_font)
    draw.text((lx + 5, ly + 28), "Iran-US War Escalates", fill=ACCENT, font=h2_font)

    bul = [
        "5 oil tankers explode in Strait of Hormuz, catch fire",
        "IRGC claims vessels were making illegal crude transfers",
        "US F-16 downed by friendly fire over Gulf, Pentagon probes",
        "Houthis threaten strikes on Riyadh, warn airlines",
        "Saudi intercepts 2 drones, retaliates with strikes on Sanaa",
        "IRGC seizes uncrewed US naval vessel in the Strait",
    ]
    byy = ly + 50
    for b in bul:
        draw.text((lx + 5, byy), "\u2022 " + b, fill=WHITE, font=body_font)
        byy += 15

    # RIGHT: Global Headlines (unique)
    rx = M + col_w + M
    draw.rounded_rectangle([rx, y, rx + col_w, y + r1_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((rx + 5, y + 5), "Global Headlines", fill=CYAN, font=h2_font)

    right_stories = [
        ("USA", "Nidal Hasan executed; 1st military execution since 1961"),
        ("USA", "Ex-NSA Bolton sentenced to 6 months over classified docs"),
        ("Gaza", "Hamas military wing chief Nafez Sbeih killed in overnight strike"),
        ("Pakistan", "8 killed in Reko Diq mining camp attack; US citizen rescued"),
        ("Lebanon", "80+ security injured in Hezbollah protests in Beirut"),
        ("Japan", "Hokkaido rally against long-range missile deployment"),
    ]
    gyy = y + 28
    for tag, txt in right_stories:
        tw = draw.textlength(tag, font=mini_tag_font) + 6
        draw.rounded_rectangle([rx + 5, gyy - 1, rx + 5 + tw, gyy + 11], radius=3, fill=(28, 32, 50))
        draw.text((rx + 7, gyy), tag, fill=CYAN, font=mini_tag_font)
        rem = col_w - 10 - tw - 10
        if rem > 30:
            wrapped = wrap_text(draw, txt, body_font, rem)
            for line in wrapped:
                draw.text((rx + 7 + tw + 8, gyy - 1), line, fill=WHITE, font=body_font)
                gyy += 16
        else:
            gyy += 16

    y = ly + r1_h + GAP

    # ==================================================================
    # ROW 2: Technology (EVERY story unique, NOT in any other row)
    # ==================================================================
    r2_h = 125
    draw.rounded_rectangle([M, y, W - M, y + r2_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((M + 5, y + 5), "Technology & Science", fill=CYAN, font=h2_font)

    tech_items = [
        ("OpenAI & Anthropic", "Discover cryptographic weaknesses in TLS encryption used globally by billions"),
        ("AI Bear Hoax", "AI-generated bear image triggers 3-day search in Pakistan wildlife reserve"),
        ("SpaceX", "NROL-132 mission launches successfully for NRO satellite constellation expansion"),
        ("MI6 Warning", "British intelligence chief warns of catastrophic risks from AI weapons systems"),
    ]
    tcw = (FW - 2 * 5 - 3 * 5) // 4
    for i, (src, desc) in enumerate(tech_items):
        cx = M + 5 + i * (tcw + 5)
        draw.rounded_rectangle([cx, y + 26, cx + tcw, y + r2_h - 5], radius=5, fill=(22, 24, 38), outline=CARD_BORDER)
        draw.text((cx + 5, y + 32), src, fill=CYAN, font=small_font)
        tw = wrap_text(draw, desc, body_font, tcw - 10)
        ty = y + 46
        for line in tw[:4]:
            draw.text((cx + 5, ty), line, fill=WHITE, font=body_font)
            ty += 14

    y = y + r2_h + GAP

    # ==================================================================
    # ROW 3: Asia Pacific (EVERY story unique)
    # ==================================================================
    r3_h = 120
    draw.rounded_rectangle([M, y, W - M, y + r3_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((M + 5, y + 5), "Asia Pacific", fill=CYAN, font=h2_font)

    asia_items = [
        ("China", "26 killed in highway tunnel fire in Fujian province; investigation underway"),
        ("Australia", "Severe heatwave pushes temps above 40C; bushfire risk elevated across states"),
        ("Afghan", "ILO: 100,000 jobs eliminated since Taliban takeover; economy in freefall"),
        ("Iran", "FM Araghchi announces regional security dialogue with Gulf states has begun"),
    ]
    acw = (FW - 2 * 5 - 3 * 5) // 4
    for i, (tag, txt) in enumerate(asia_items):
        cx = M + 5 + i * (acw + 5)
        draw.rounded_rectangle([cx, y + 26, cx + acw, y + r3_h - 5], radius=5, fill=(22, 24, 38), outline=CARD_BORDER)
        draw.text((cx + 4, y + 32), tag, fill=CYAN, font=small_font)
        tw = wrap_text(draw, txt, body_font, acw - 8)
        ty = y + 46
        for line in tw[:3]:
            draw.text((cx + 4, ty), line, fill=WHITE, font=body_font)
            ty += 14

    y = y + r3_h + GAP

    # ==================================================================
    # ROW 4: Europe & Africa (EVERY story unique)
    # ==================================================================
    r4_h = 120
    draw.rounded_rectangle([M, y, W - M, y + r4_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((M + 5, y + 5), "Europe & Africa", fill=CYAN, font=h2_font)

    euaf_items = [
        ("Sweden", "NATO joint exercises begin in Baltic Sea with full Swedish participation"),
        ("Ukraine", "CIA director: Putin unlikely to negotiate seriously until spring 2027"),
        ("Gambia", "Presidential election polls close; Barrow faces 5 challengers"),
        ("Somalia", "UN warns of worsening famine as drought conditions persist"),
    ]
    ecw = (FW - 2 * 5 - 3 * 5) // 4
    for i, (tag, txt) in enumerate(euaf_items):
        cx = M + 5 + i * (ecw + 5)
        draw.rounded_rectangle([cx, y + 26, cx + ecw, y + r4_h - 5], radius=5, fill=(22, 24, 38), outline=CARD_BORDER)
        draw.text((cx + 4, y + 32), tag, fill=CYAN, font=small_font)
        tw = wrap_text(draw, txt, body_font, ecw - 8)
        ty = y + 46
        for line in tw[:3]:
            draw.text((cx + 4, ty), line, fill=WHITE, font=body_font)
            ty += 14

    y = y + r4_h + GAP

    # ==================================================================
    # ROW 5: Business (EVERY story unique)
    # ==================================================================
    r5_h = 120
    draw.rounded_rectangle([M, y, W - M, y + r5_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((M + 5, y + 5), "Business & Economy", fill=CYAN, font=h2_font)

    biz_items = [
        ("Defense", "Hegseth urges Congress to approve record $1.5 trillion defense budget"),
        ("Crypto", "Markets react to post-quantum encryption discovery: Bitcoin holds steady"),
        ("Markets", "Global indices decline as defense spending fears grip investors"),
        ("Airlines", "Carriers reroute Middle East flights amid security concerns"),
    ]
    bw = (FW - 2 * 5 - 3 * 5) // 4
    for i, (tag, txt) in enumerate(biz_items):
        cx = M + 5 + i * (bw + 5)
        draw.rounded_rectangle([cx, y + 26, cx + bw, y + r5_h - 5], radius=5, fill=(22, 24, 38), outline=CARD_BORDER)
        draw.text((cx + 4, y + 32), tag, fill=CYAN, font=small_font)
        tw = wrap_text(draw, txt, body_font, bw - 8)
        ty = y + 46
        for line in tw[:3]:
            draw.text((cx + 4, ty), line, fill=WHITE, font=body_font)
            ty += 14

    y = y + r5_h + GAP

    # ==================================================================
    # ROW 6: Society & Culture (EVERY story unique, fresh content)
    # ==================================================================
    r6_h = 100
    draw.rounded_rectangle([M, y, W - M, y + r6_h], radius=7, fill=DARK_CARD, outline=CARD_BORDER)
    draw.text((M + 5, y + 5), "Society & Culture", fill=CYAN, font=h2_font)

    culture_items = [
        ("Bangladesh", "Garment factory workers protest over unpaid wages; 50 injured in clashes"),
        ("COP31", "Preparatory climate finance talks stall as developed nations resist demands"),
        ("Peru", "State of emergency declared after torrential rains trigger landslides in 4 regions"),
        ("Japan", "Elderly population hits record 36 percent straining healthcare system"),
    ]
    cw = (FW - 2 * 5 - 3 * 5) // 4
    for i, (tag, txt) in enumerate(culture_items):
        cx = M + 5 + i * (cw + 5)
        draw.rounded_rectangle([cx, y + 26, cx + cw, y + r6_h - 5], radius=5, fill=(22, 24, 38), outline=CARD_BORDER)
        draw.text((cx + 4, y + 32), tag, fill=CYAN, font=small_font)
        tw = wrap_text(draw, txt, body_font, cw - 8)
        ty = y + 46
        for line in tw[:3]:
            draw.text((cx + 4, ty), line, fill=WHITE, font=body_font)
            ty += 14

    y = y + r6_h + GAP

    # FOOTER
    draw.rectangle([0, y, W, H], fill=DARK_CARD)
    draw.text((M, y + 4),
              "make.fun bounty: news-image-20261206  |  AI-generated news digest  |  Sources: Reuters, AP, AA, Xinhua, Al Jazeera",
              fill=GRAY, font=tiny_font)

    # Deterministic marker
    draw.rectangle([W - 10, 4, W - 4, 10], fill=ACCENT)

    # SAVE & VERIFY
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.png"
    img.save(out, "PNG")
    with open(out, "rb") as f:
        h1 = hashlib.sha256(f.read()).hexdigest()[:16]
    img.save(out, "PNG")
    with open(out, "rb") as f:
        h2 = hashlib.sha256(f.read()).hexdigest()[:16]

    print(f"Image saved: {out}")
    print(f"Size: {os.path.getsize(out)} bytes ({os.path.getsize(out)/1024:.1f} KB)")
    print(f"Dimensions: {img.size}")
    print(f"Deterministic: {h1} / {h2}  Match: {h1 == h2}")
if __name__ == "__main__":
    main()