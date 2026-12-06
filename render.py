#!/usr/bin/env python3
"""Render the news-image-20261206 entry: a one-page newspaper front page.

Build-time tool only (needs Pillow + DejaVu/Liberation fonts on this VM).
The submitted program is main.py, which only copies the rendered entry.png
(stdlib only), so the grader needs no Pillow and no network.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (163, 22, 33)
NAVY = (31, 42, 68)
RULE = (120, 110, 95)
MUTED = (90, 84, 72)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines fitting width px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------- stories: (headline, fact) ----------------
TOP = ("HADJAR ON POLE AS F1 SEASON ENDS IN ABU DHABI",
       "Isack Hadjar starts first in the 58-lap Abu Dhabi Grand Prix, the 2026 "
       "season finale at Yas Marina. (Radio Times)")

REGIONS = [
    ("EUROPE", [
        ("Russian drone kills two in Izyum",
         "A Russian drone kills two men in Izyum and a 12-year-old boy in "
         "Dnipropetrovsk. (RSOE-EDIS)"),
        ("Euro 2028 qualifying draw held in Belfast",
         "UEFA draws 54 national teams into 12 qualifying groups for Euro 2028 "
         "at 6pm CET. (Particle News)"),
        ("Manchester Airport station shuts for 29 hours",
         "The station closes for 29 hours for a \u00a3115m rail upgrade project. "
         "(Travel and Tour World)"),
        ("Burgas to announce Eurovision 2027 plans",
         "Bulgaria's BNT holds a press conference in Burgas on Eurovision 2027 "
         "during Nikulden. (EuropeDispatch)"),
        ("Northern Cyprus votes for parliament",
         "227,642 voters elect 50 MPs at 998 polling stations on Sunday "
         "6 December. (The Levant Files)"),
        ("Lyon Festival of Lights shows 27 works",
         "Lyon's Festival of Lights shows 27 artworks, with Sunday sessions "
         "from 6pm to 10pm. (Travel and Tour World)"),
        ("UK awards Quantinuum quantum contract",
         "The UK government awards Quantinuum a contract to build a "
         "fault-tolerant quantum computing platform. (PR Newswire)"),
    ]),
    ("MIDDLE EAST", [
        ("Iraq and Syria agree to ease tensions",
         "Iraq's PM al-Sudani and Syria's President al-Sharaa agree closer "
         "coordination to ease regional tensions by phone. (tafs.uz)"),
        ("Eisenkot deadline to form Israeli government",
         "Gadi Eisenkot's mandate from President Herzog expires at midnight "
         "Sunday; he plans to announce a government. (AP)"),
        ("Doha Forum enters second day",
         "The 24th Doha Forum continues Sunday under the theme 'Redefining "
         "Global Trust'. (Press TV)"),
        ("EgyptAir resumes Cairo\u2013Aleppo flights",
         "EgyptAir starts four weekly Cairo\u2013Aleppo flights from 6 December, "
         "the first in over a decade. (Travel and Tour World)"),
        ("Al-Sharaa: 3 million Syrians have returned",
         "Syria's President al-Sharaa tells the Doha Forum over 3 million "
         "refugees have returned home. (tafs.uz)"),
    ]),
    ("ASIA \u2014 EAST & SOUTHEAST", [
        ("China fires water cannon at Philippine ship",
         "China Coast Guard uses water cannon on a Philippine Coast Guard vessel "
         "near research ship Tan Suo Er Hao. (Reuters)"),
        ("Bangladesh builds first military drone plant",
         "PM Tarique Rahman lays the foundation stone for the country's first "
         "military drone factory in Bogura. (Deshweek)"),
        ("Jakarta hosts first Rallycross World Cup",
         "28 drivers from 12 nations race at Ancol Circuit in the FIA Rallycross "
         "World Cup's first Jakarta round. (Travel and Tour World)"),
        ("Manila's Westside Resort opens today",
         "Westside Resort opens its mass gaming floor and restaurants in the "
         "$1.7bn Entertainment City project. (iGamingToday)"),
        ("ICC witness: Duterte ran Davao police",
         "A witness tells the ICC in The Hague that Duterte controlled Davao "
         "police. (The Manila Times)"),
    ]),
    ("AFRICA", [
        ("Kenya rains spread to 30 counties",
         "Rain spreads Sunday to 30 Kenyan counties; 14 face afternoon "
         "thunderstorms, forecasters say. (K24)"),
        ("Africa 3x3 Cup ends in Madagascar",
         "The FIBA Africa 3x3 Cup ends Sunday in Antananarivo with 18 men's "
         "and 14 women's teams. (freelanews)"),
        ("Al Ahly play in Togo on Sunday",
         "Al Ahly visit ASKO Kara in Lom\u00e9 in the CAF Champions League after "
         "a 4\u20130 win. (CAF)"),
        ("Gambia awaits election results tonight",
         "Gambia's electoral commission is expected to announce results on "
         "Sunday night. (Reuters / AP)"),
    ]),
    ("OCEANIA", [
        ("Labour holds two New Zealand seats",
         "McAnulty holds Wairarapa by 71 votes; Dansey holds Hamilton East "
         "by 189. (Democracy Project)"),
        ("Heatwave grips all of Australia",
         "Temperatures forecast above 40\u00b0C in every state, some places "
         "over 45\u00b0C. (What's Happening)"),
    ]),
    ("SOUTH ASIA", [
        ("Eight hostages killed at Pakistan mine",
         "Gunmen kill eight hostages at Barrick's Reko Diq mine in Balochistan, "
         "including an Australian and two South Africans. (BBC)"),
        ("Modi prays at Madurai temple",
         "PM Narendra Modi visits the Subramaniya Swami Temple in Madurai "
         "at 4.45pm today. (The Hindu BusinessLine)"),
        ("64 bonded workers freed in Bengal",
         "Authorities rescue 64 people from bonded labour in West Bengal over "
         "the past six months. (The Hindu)"),
        ("DMK lawmaker arrested in Tamil Nadu",
         "DMK MLA Vasantham Karthikeyan is arrested over alleged threats to "
         "a woman official. (The Hindu)"),
        ("Murmu leads Ambedkar tribute in Delhi",
         "President Droupadi Murmu leads the 71st Mahaparinirwan Diwas tribute "
         "to B. R. Ambedkar in New Delhi. (Nation Press)"),
    ]),
    ("THE AMERICAS", [
        ("Salvadoran wins world equestrian top job",
         "Sabrina Ib\u00e1\u00f1ez of El Salvador wins the FEI presidency with 79 of "
         "114 votes in Jiangyin, China. (PR Newswire)"),
        ("Mitla Festival of Light opens",
         "Mitla Navidad M\u00e1gica opens in Oaxaca with illuminated walks, live "
         "shows, an ice rink and train rides. (El Heraldo de M\u00e9xico)"),
        ("Mexicans march for independent electoral body",
         "Marea Mexicana marches in 45 cities and five abroad demanding an "
         "autonomous, citizen-led INE. (El Financiero)"),
        ("Seven Brazilian towns repeat mayoral votes",
         "Seven municipalities elect new mayors after courts annulled the "
         "2024 winning tickets. (TV Sim Brasil)"),
        ("Gr\u00eamio meet Palmeiras in Copa final",
         "Gr\u00eamio face Palmeiras in a one-off Copa do Brasil final at Man\u00e9 "
         "Garrincha, Bras\u00edlia, at 4pm. (365scores)"),
        ("USWNT beat Mexico 3\u20131 in Houston",
         "Evelyn Shores scores the 73rd-minute winner as the United States "
         "beat Mexico 3\u20131. (AP)"),
    ]),
]

# column plan: (region indexes) per column
COLUMNS = [[0, 1], [2, 3, 4], [5, 6]]

FOOTER = ("Sources include Reuters, BBC, AP, The Hindu, PR Newswire, Radio Times, "
          "El Financiero and others \u2014 all stories first reported 6 December 2026.")


def draw_region_header(draw, x, y, w, name, fnt):
    draw.rectangle([x, y, x + w, y + 26], fill=NAVY)
    draw.text((x + 8, y + 5), name, font=fnt, fill=(255, 255, 255))
    return y + 26


def story_height(draw, headline, fact, width, hf, ff):
    hl = wrap(draw, headline, hf, width)
    fl = wrap(draw, fact, ff, width)
    return len(hl) * 16 + len(fl) * 13 + 6


def draw_story(draw, x, y, width, headline, fact, hf, ff):
    hl = wrap(draw, headline, hf, width)
    yy = y
    for line in hl:
        draw.text((x, yy), line, font=hf, fill=INK)
        yy += 16
    fl = wrap(draw, fact, ff, width)
    for line in fl:
        draw.text((x, yy), line, font=ff, fill=(40, 40, 40))
        yy += 13
    return yy + 6


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    masthead_f = font(SERIF_B, 62)
    date_f = font(SANS_B, 27)
    tag_f = font(SANS, 15)
    kicker_f = font(SANS_B, 12)
    banner_h_f = font(SERIF_B, 25)
    banner_f_f = font(SANS, 14)
    region_f = font(SANS_B, 13)
    head_f = font(SERIF_B, 15)
    fact_f = font(SANS, 11.5)
    foot_f = font(SANS, 11)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tw = draw.textlength(title, font=masthead_f)
    draw.text(((W - tw) / 2, 6), title, font=masthead_f, fill=INK)
    draw.line([(24, 76), (W - 24, 76)], fill=RULE, width=2)
    date = "SUNDAY 6 DECEMBER 2026"
    dw = draw.textlength(date, font=date_f)
    draw.text(((W - dw) / 2, 82), date, font=date_f, fill=RED)
    tag = "35 stories from every region \u2014 the world on Sunday, in one page"
    gw = draw.textlength(tag, font=tag_f)
    draw.text(((W - gw) / 2, 116), tag, font=tag_f, fill=MUTED)
    draw.line([(24, 140), (W - 24, 140)], fill=INK, width=3)
    draw.line([(24, 144), (W - 24, 144)], fill=INK, width=1)

    # ---- top story banner ----
    by = 152
    draw.text((24, by), "TOP STORY", font=kicker_f, fill=RED)
    hl = wrap(draw, TOP[0], banner_h_f, W - 48)
    yy = by + 16
    for line in hl:
        draw.text((24, yy), line, font=banner_h_f, fill=INK)
        yy += 29
    fl = wrap(draw, TOP[1], banner_f_f, W - 48)
    for line in fl:
        draw.text((24, yy), line, font=banner_f_f, fill=(40, 40, 40))
        yy += 18
    draw.line([(24, yy + 6), (W - 24, yy + 6)], fill=RULE, width=1)
    col_top = yy + 14

    # ---- region columns ----
    col_bottom = 988
    margin, gutter = 24, 14
    col_w = (W - 2 * margin - 2 * gutter) // 3
    xs = [margin + i * (col_w + gutter) for i in range(3)]

    for ci, region_idxs in enumerate(COLUMNS):
        x = xs[ci]
        # measure total height of this column's content
        total = 0
        for ri in region_idxs:
            name, stories = REGIONS[ri]
            total += 26 + 6
            for h, f in stories:
                total += story_height(draw, h, f, col_w, head_f, fact_f)
            total += 10  # gap after region
        slack = max(0, (col_bottom - col_top) - total)
        n_stories = sum(len(REGIONS[ri][1]) for ri in region_idxs)
        extra = slack / max(1, n_stories)
        y = col_top
        for ri in region_idxs:
            name, stories = REGIONS[ri]
            y = draw_region_header(draw, x, y, col_w, name, region_f)
            y += 5
            for h, f in stories:
                y = draw_story(draw, x, y, col_w, h, f, head_f, fact_f)
                y += extra
            y += 8
        # column divider
        if ci < 2:
            draw.line([(x + col_w + gutter // 2, col_top),
                       (x + col_w + gutter // 2, col_bottom)], fill=RULE, width=1)

    # ---- footer ----
    draw.line([(24, 994), (W - 24, 994)], fill=RULE, width=1)
    fw = draw.textlength(FOOTER, font=foot_f)
    if fw > W - 48:
        # shrink to fit on one line by wrapping into two centred lines
        lines = wrap(draw, FOOTER, foot_f, W - 48)
        yy = 1000
        for line in lines:
            lw = draw.textlength(line, font=foot_f)
            draw.text(((W - lw) / 2, yy), line, font=foot_f, fill=MUTED)
            yy += 13
    else:
        draw.text(((W - fw) / 2, 1000), FOOTER, font=foot_f, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
