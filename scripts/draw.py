"""Draws the images in assets/. Run from the repo root: python3 scripts/draw.py"""
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#10151d", line="#30363d", ink="#e6edf3", soft="#8b949e"),
    "light": dict(bg="#f6f8fa", line="#d1d9e0", ink="#1f2328", soft="#59636e"),
}
BODY = """
           ########
          ##########
          ## #######
          ##########
          ##########
          #####
          #########
#        #####
#      #######
##    #########
###  ######## #
#############
#############
 ###########
  #########
   #######
    ######
""".strip("\n").split("\n")
LEGS = (["     ### ##", "     ##   ##", "     #", "     ##"], ["     ### ##", "      ##  #", "          #", "          ##"])
CACTUS = ["   ##", "   ##  #", "#  ##  #", "#  ##  #", "#  ##  #", "#  #####", "#####", "   ##", "   ##", "   ##", "   ##", "   ##"]


def pixels(rows, size, top=0):
    out = ""
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            if row[x] != "#":
                x += 1
                continue
            start = x
            while x < len(row) and row[x] == "#":
                x += 1
            out += f"M{start*size} {(y+top)*size}h{(x-start)*size}v{size}h-{(x-start)*size}z"
    return out


def header(c):
    # The cactus crosses in 3.4 s of a 5.2 s loop. The jump is a true parabola centred on the moment it passes.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="108" viewBox="-5 0 850 108" role="img" aria-label="A dinosaur jumping over a cactus">
<style>
.jump{{animation:jump 5.2s infinite}}.cactus{{animation:run 5.2s linear infinite}}
.a{{animation:step .26s steps(1) infinite}}.b{{animation:step .26s steps(1) -.13s infinite}}
@keyframes jump{{0%,47.5%{{transform:none;animation-timing-function:cubic-bezier(.33,.67,.67,1)}}53.8%{{transform:translateY(-52px);animation-timing-function:cubic-bezier(.33,0,.67,.33)}}60.2%,100%{{transform:none}}}}
@keyframes run{{from{{transform:translateX(850px)}}65.4%,to{{transform:translateX(-50px)}}}}
@keyframes step{{0%{{opacity:1}}50%,to{{opacity:0}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.b{{opacity:0}}.cactus{{transform:translateX(640px)}}}}
</style>
<path d="M0 103.500h840" stroke="{c['line']}" stroke-width="1.500"/>
<path class="cactus" d="{pixels(CACTUS, 2.6, 28)}" fill="{c['soft']}"/>
<g transform="translate(96 54)"><g class="jump" fill="{c['ink']}"><path d="{pixels(BODY, 2.4)}"/><path class="a" d="{pixels(LEGS[0], 2.4, 17)}"/><path class="b" d="{pixels(LEGS[1], 2.4, 17)}"/></g></g>
</svg>"""


ICONS = {
    "pe-analyser": ("#f0642d", "Pe Analyser", "See where your UPI money goes, offline", "M7 5h10M7 9.500h10M7 5h3.500a4.500 4.500 0 0 1 0 9H7l7 6"),
    "dex": ("#3d9be9", "Dex", "A shared link library with an AI agent", "M10 14a4 4 0 0 0 5.700 0l3-3A4 4 0 0 0 13 5.300l-1 1M14 10a4 4 0 0 0-5.700 0l-3 3A4 4 0 0 0 11 18.700l1-1"),
    "progress-roadmap": ("#9270f5", "Progress Roadmap", "Turns an Obsidian checklist into a map", "M8 6h7.500a3 3 0 0 1 0 6h-7a3 3 0 0 0 0 6H16M6 4a2 2 0 1 0 0 4 2 2 0 0 0 0-4M18 16a2 2 0 1 0 0 4 2 2 0 0 0 0-4"),
    "highlight-to-note": ("#d9a514", "Highlight to Note", "Sends PDF highlights to Obsidian", "M9 11l-3 3v3l-2 3h6l1.500-1.500h3l3-3M9 11l5.500 5.500M9 11l7-7 5.500 5.500-7 7"),
}


def card(c, colour, name, line, icon):
    # Two cards fill the 840 px of the header. The gaps are part of the image, since GitHub drops margins.
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="420" height="86" viewBox="-5 0 420 86" role="img" aria-label="{name}: {line}">
<style>text{{font-family:{FONT}}}</style>
<rect x=".5" y=".5" width="409" height="75" rx="10" fill="{c['bg']}" stroke="{c['line']}"/>
<rect x="16" y="16" width="44" height="44" rx="10" fill="{colour}" fill-opacity=".16"/>
<path transform="translate(26 26)" d="{icon}" fill="none" stroke="{colour}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<text x="76" y="34" font-size="16" font-weight="600" fill="{c['ink']}">{name}</text>
<text x="76" y="55" font-size="14" fill="{c['soft']}">{line}</text>
</svg>"""


for theme, c in THEMES.items():
    open(f"assets/header-{theme}.svg", "w").write(header(c))
    for key, (colour, name, line, icon) in ICONS.items():
        open(f"assets/{key}-{theme}.svg", "w").write(card(c, colour, name, line, icon))
