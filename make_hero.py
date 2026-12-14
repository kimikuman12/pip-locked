"""Local-only hero PNG renderer. NOT imported by main.py; never run by grader.
Draws Pip's locked anchors: copper bob, teal bow, 3-freckle triangle,
red scarf, mustard overalls — plus the 6-shot strip and 5 rules.
Usage: python3 make_hero.py  -> hero.png (requires Pillow)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
COPPER, TEAL, RED, MUSTARD, SKIN, INK, BG = (
    (184, 92, 51), (14, 124, 123), (192, 57, 43), (227, 160, 8),
    (255, 214, 178), (35, 28, 24), (250, 243, 230))


def font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default()


def pip(d, cx, cy, s=1.0, mouth="smile"):
    """Pip at centre cx,cy, scale s. Anchors identical in every shot."""
    r = 95 * s
    # body: mustard overalls, teal tee, brown boots
    d.rounded_rectangle([cx-70*s, cy+95*s, cx+70*s, cy+245*s], 22*s, fill=MUSTARD, outline=INK, width=max(2, int(5*s)))
    d.rectangle([cx-70*s, cy+95*s, cx+70*s, cy+135*s], fill=TEAL, outline=INK, width=max(2, int(4*s)))
    for dx in (-42, 42):
        d.rounded_rectangle([cx+(dx-26)*s, cy+245*s, cx+(dx+26)*s, cy+275*s], 8*s, fill=(110, 72, 40), outline=INK, width=max(2, int(4*s)))
    # red scarf
    d.rounded_rectangle([cx-62*s, cy+72*s, cx+62*s, cy+112*s], 16*s, fill=RED, outline=INK, width=max(2, int(5*s)))
    d.polygon([(cx+30*s, cy+105*s), (cx+72*s, cy+105*s), (cx+58*s, cy+185*s), (cx+28*s, cy+165*s)], fill=RED, outline=INK)
    # head + copper bob with fringe
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=SKIN, outline=INK, width=max(2, int(5*s)))
    d.pieslice([cx-r-8*s, cy-r-14*s, cx+r+8*s, cy+r*0.55], 180, 360, fill=COPPER, outline=INK, width=max(2, int(5*s)))
    d.rectangle([cx-r-8*s, cy-r*0.35, cx-r+16*s, cy+r*0.75], fill=COPPER, outline=INK, width=max(2, int(4*s)))
    d.rectangle([cx+r-16*s, cy-r*0.35, cx+r+8*s, cy+r*0.75], fill=COPPER, outline=INK, width=max(2, int(4*s)))
    d.rectangle([cx-r, cy-r*0.62, cx+r, cy-r*0.28], fill=COPPER)  # straight fringe
    # teal bow, left
    bx, by = cx-72*s, cy-r+6*s
    d.polygon([(bx, by), (bx-46*s, by-26*s), (bx-46*s, by+26*s)], fill=TEAL, outline=INK)
    d.polygon([(bx, by), (bx+46*s, by-26*s), (bx+46*s, by+26*s)], fill=TEAL, outline=INK)
    d.ellipse([bx-13*s, by-13*s, bx+13*s, by+13*s], fill=TEAL, outline=INK, width=max(2, int(4*s)))
    # green eyes
    for dx in (-36, 36):
        d.ellipse([cx+(dx-13)*s, cy-8*s, cx+(dx+13)*s, cy+22*s], fill=(255, 255, 255), outline=INK, width=max(2, int(3*s)))
        d.ellipse([cx+(dx-7)*s, cy, cx+(dx+7)*s, cy+16*s], fill=(46, 140, 70))
    # 3-freckle triangle, right cheek
    for dx, dy in ((44, 34), (60, 44), (44, 52)):
        d.ellipse([cx+(dx-4)*s, cy+(dy-4)*s, cx+(dx+4)*s, cy+(dy+4)*s], fill=COPPER)
    # mouth (lip-sync shapes)
    if mouth == "open":
        d.ellipse([cx-16*s, cy+38*s, cx+16*s, cy+66*s], fill=(140, 50, 45), outline=INK, width=max(2, int(3*s)))
    elif mouth == "o":
        d.ellipse([cx-10*s, cy+40*s, cx+10*s, cy+62*s], fill=(140, 50, 45), outline=INK, width=max(2, int(3*s)))
    else:
        d.arc([cx-22*s, cy+28*s, cx+22*s, cy+62*s], 15, 165, fill=INK, width=max(2, int(5*s)))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 118], fill=TEAL)
    d.text((44, 26), "LOCK THE LOOK", font=font(58), fill=(255, 255, 255))
    d.text((46, 88), "1 ID block + 5 rules = same Pip in 6 shots, 1 voice", font=font(24, False), fill=(220, 245, 244))
    pip(d, 300, 330, 1.05, "open")
    d.text((150, 680), "PIP — hero ref", font=font(30), fill=INK)
    anchors = ["copper bob + fringe", "teal bow (left)", "3-freckle triangle",
               "red scarf", "mustard overalls", "seed fixed · ref 0.75"]
    for i, a in enumerate(anchors):
        y = 205 + i * 52
        d.ellipse([600, y+8, 622, y+30], fill=[COPPER, TEAL, COPPER, RED, MUSTARD, INK][i], outline=INK, width=2)
        d.text((640, y), a, font=font(30, False), fill=INK)
    rules = ["1 REF sheet, approve hero", "2 SHOT template, vary 3 things",
             "3 LOCK seed + ref 0.75", "4 VOICE 1 clone ~130wpm, lip-sync",
             "5 FINISH deflicker, 24fps, 1080x1920"]
    for i, t in enumerate(rules):
        d.text((1060, 205 + i * 52), t, font=font(24), fill=INK)
    # 6-shot strip: same Pip, only camera/mouth change
    shots = [("WS enter", .42, "smile"), ("MS talk", .55, "open"), ("CU react", .72, "o"),
             ("MS walk", .55, "smile"), ("OTS", .5, "open"), ("WS exit", .42, "smile")]
    for i, (label, s, mouth) in enumerate(shots):
        x = 60 + i * 258
        d.rounded_rectangle([x, 735, x+238, 878], 14, fill=(255, 255, 255), outline=INK, width=3)
        pip(d, x+119, 768, s*0.42, mouth)
        d.text((x+14, 848), label, font=font(20), fill=INK)
    img.save("hero.png")
    print("wrote hero.png", img.size)


if __name__ == "__main__":
    main()
