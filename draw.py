"""Draw the 29 November 2026 world-news infographic (1024x1024 PNG)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (250, 248, 243)
NAVY = (16, 36, 64)
CARD = (255, 255, 255)
INK = (24, 24, 24)
GREY = (92, 96, 104)
ACCENT = (196, 38, 28)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

f_title = ImageFont.truetype(FONT_BOLD, 52)
f_date = ImageFont.truetype(FONT_BOLD, 30)
f_tag = ImageFont.truetype(FONT_BOLD, 17)
f_head = ImageFont.truetype(FONT_BOLD, 25)
f_body = ImageFont.truetype(FONT_REG, 18)
f_foot = ImageFont.truetype(FONT_REG, 16)

# (tag, colour, headline, detail paragraph)
STORIES = [
    ("MIDDLE EAST", (178, 34, 34),
     "Tankers hit mines in the Strait of Hormuz",
     "Iran says two oil tankers struck naval mines; Tehran also claims a US "
     "drone hit a fishing boat. The rial falls past 3 million to the dollar "
     "for the first time."),
    ("UKRAINE", (30, 90, 168),
     "Russia fires 140 drones at Ukraine overnight",
     "At least three people killed; rescuers pull a 14-year-old girl alive "
     "from the rubble in Zaporizhzhia. Zelenskyy warns Russia is preparing "
     "a major attack on the power grid."),
    ("SPAIN", (180, 120, 10),
     "Spain votes in snap general election",
     "Polls point to a People's Party win that could end Prime Minister "
     "Pedro Sanchez's eight years in power."),
    ("TAIWAN", (22, 130, 110),
     "Taiwan votes in local elections",
     "The ruling party concedes the Taipei mayoral race as results come in, "
     "with China watching the outcome closely."),
    ("BRITAIN", (90, 60, 160),
     "Drones repelled over RAF Lakenheath",
     "The US Air Force confirms its forces responded to suspected drones "
     "over the base in England. No people or aircraft were affected, "
     "the Air Force says."),
    ("AFGHANISTAN", (150, 60, 20),
     "School blast kills 10 children in Kunar",
     "An explosion near a primary and middle school kills 10 people, mostly "
     "children, and wounds more than 110 others."),
    ("CULTURE", (40, 110, 60),
     "Beach Boys co-founder Mike Love dies at 85",
     "Tributes pour in for the singer who co-wrote the band's biggest hits, "
     "including 'Good Vibrations'."),
]


def wrap(text, font, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header band
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.rectangle([0, 128, W, 134], fill=ACCENT)
    d.text((36, 16), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    d.text((36, 80), "Sunday, 29 November 2026", font=f_date, fill=(255, 214, 64))

    # Story cards
    top, row_h, gap = 146, 116, 6
    for i, (tag, colour, head, details) in enumerate(STORIES):
        y0 = top + i * (row_h + gap)
        y1 = y0 + row_h
        d.rounded_rectangle([28, y0, W - 28, y1], radius=10, fill=CARD,
                            outline=(222, 222, 222), width=1)
        d.rectangle([28, y0 + 8, 40, y1 - 8], fill=colour)
        tx = 58
        d.text((tx, y0 + 8), tag, font=f_tag, fill=colour)
        d.text((tx, y0 + 30), head, font=f_head, fill=INK)
        # Body lines, wrapped to the card width (up to three lines)
        body = wrap(details, f_body, W - tx - 40, d)
        by = y0 + 60
        for line in body[:3]:
            d.text((tx, by), line, font=f_body, fill=GREY)
            by += 21

    # Footer
    d.text((36, 998), "Sources: wire reports of 29 November 2026  |  One image, one day.",
           font=f_foot, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
