"""Draws the images in assets/. Run from the repo root: python3 scripts/draw.py"""
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(bg="#10151d", line="#30363d", ink="#e6edf3", soft="#8b949e", faint="#262c36"),
    "light": dict(bg="#f6f8fa", line="#d1d9e0", ink="#1f2328", soft="#59636e", faint="#dfe4ea"),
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
    s = 2.4
    cloud = "M0 14h54M8 14v-5h9v-5h16v5h11v5"
    ground = "".join(f"M{x} {y}h{w}" for x, y, w in [(40, 184, 9), (118, 189, 5), (205, 185, 12), (330, 190, 6), (402, 186, 9), (520, 189, 11), (611, 185, 5), (700, 190, 9), (790, 186, 7)])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="200" viewBox="-5 0 850 200" role="img" aria-label="Asutosh Maharana, developer at SDSLabs, IIT Roorkee">
<style>
text{{font-family:{FONT}}}
.jump{{animation:j 3.4s linear infinite}}.run{{animation:r 3.4s linear infinite}}.sky{{animation:s 26s linear infinite}}
.a{{animation:l .26s steps(1) infinite}}.b{{animation:l .26s steps(1) -.13s infinite}}
@keyframes j{{0%,35%,58%,100%{{transform:translateY(0)}}39%{{transform:translateY(-36px)}}43%{{transform:translateY(-55px)}}46.5%{{transform:translateY(-60px)}}50%{{transform:translateY(-55px)}}54%{{transform:translateY(-36px)}}}}
@keyframes r{{from{{transform:translateX(850px)}}to{{transform:translateX(-50px)}}}}
@keyframes s{{from{{transform:translateX(120px)}}to{{transform:translateX(-900px)}}}}
@keyframes l{{0%{{opacity:1}}50%,100%{{opacity:0}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.b{{opacity:0}}.run{{transform:translateX(640px)}}}}
</style>
<clipPath id="c"><rect x="1" y="1" width="838" height="198" rx="12"/></clipPath>
<rect x=".5" y=".5" width="839" height="199" rx="12" fill="{c['bg']}" stroke="{c['line']}"/>
<g clip-path="url(#c)">
<g class="sky" fill="none" stroke="{c['faint']}" stroke-width="2"><path d="{cloud}" transform="translate(620 60)"/><path d="{cloud}" transform="translate(860 38)"/><path d="{cloud}" transform="translate(1180 66)"/></g>
<path d="M0 176.500h840" stroke="{c['soft']}" stroke-width="1.500"/><path d="{ground}" stroke="{c['line']}" stroke-width="2"/>
<g class="run"><path transform="translate(0 {177-12*3})" d="{pixels(CACTUS,3)}" fill="{c['soft']}"/></g>
<g transform="translate(418 {178-21*s:.1f})"><g class="jump" fill="{c['ink']}"><path d="{pixels(BODY,s)}"/><path class="a" d="{pixels(LEGS[0],s,17)}"/><path class="b" d="{pixels(LEGS[1],s,17)}"/></g></g>
</g>
<text x="32" y="62" font-size="38" font-weight="700" fill="{c['ink']}">Asutosh Maharana</text>
<text x="32" y="95" font-size="21" fill="{c['soft']}">Developer at SDSLabs, IIT Roorkee</text>
<text x="808" y="58" font-size="20" text-anchor="end" fill="{c['soft']}" style="font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">AMX</text>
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
