#!/usr/bin/env python3
"""Generate the European Disability Card type metadata and card templates.

Reads scripts/translations.json (the card's name, description and claim
labels in the 24 official languages of the EU) and writes:

    templates/svg/EuropeanDisabilityCard_<TEMPLATE>_<locale>.svg
        the front side of the card (Annex I to Directive (EU) 2024/2841),
        one template per locale: 'European Disability Card' in English and
        in the locale's language, field labels as '<locale>/<English>'
    credentials/<VERSION>/EuropeanDisabilityCardVCT.json
        the SD-JWT VC Type Metadata, pinning each template with uri#integrity

and updates vct#integrity in the examples. Run generate_examples.py
afterwards to sign the examples again.

Run it only for a version that isn't released yet. A released version is
frozen (see the README): change TEMPLATE and VERSION first.

Run:  python3 scripts/generate_type.py
"""

import base64
import hashlib
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://disability.digicredential.eu/"
VERSION = "0.2.0"
TEMPLATE = "v1"
VCT = f"{SITE}credentials/{VERSION}/EuropeanDisabilityCardVCT.json"

# Annex I, point 3: dark blue RGB 0, 68, 148 and light blue RGB 0, 110, 183.
DARK_BLUE = "#004494"
LIGHT_BLUE = "#006eb7"
# Annex I, point 6: Arial Regular or, where not possible, another sans-serif font.
FONT = "Arial, 'Liberation Sans', 'Helvetica Neue', Helvetica, sans-serif"

# Claims in display order: (name, mandatory, sd, shown on the card).
CLAIMS = [
    ("given_name", True, "allowed", True),
    ("family_name", True, "allowed", True),
    ("birthdate", True, "allowed", True),
    ("picture", False, "allowed", False),
    ("document_number", True, "allowed", True),
    ("date_of_issuance", True, "never", True),
    ("date_of_expiry", True, "never", True),
    ("issuing_country", True, "never", True),
    ("issuing_authority", False, "allowed", False),
    ("assistance", False, "allowed", True),
]
# The six data fields on the front side, top to bottom (Annex I picture).
FIELDS = ["given_name", "family_name", "birthdate", "document_number",
          "date_of_issuance", "date_of_expiry"]

# The card is ID-1 (85.60 mm x 53.98 mm), drawn at 10 units per millimetre.
W, H = 856, 540

# Uncontracted braille: the dots (1-6) of each letter.
BRAILLE = {
    "a": "1", "b": "12", "c": "14", "d": "145", "e": "15", "f": "124",
    "g": "1245", "h": "125", "i": "24", "j": "245", "k": "13", "l": "123",
    "m": "134", "n": "1345", "o": "135", "p": "1234", "q": "12345",
    "r": "1235", "s": "234", "t": "2345", "u": "136", "v": "1236",
    "w": "2456", "x": "1346", "y": "13456", "z": "1356",
}
# Annex I, point 7: 'European Disability Card' in braille using the Marburg
# code dimensions (Marburg Medium): 2.5 mm between the dots of a cell, 6.0 mm
# from cell to cell and 10.0 mm from line to line, dots 1.5 mm across. Three
# lines, placed as in the Annex I picture.
BRAILLE_LINES = [("european", 203, 30), ("disability", 144, 130), ("card", 203, 229)]


def star(cx: float, cy: float, r: float) -> str:
    """A five-pointed star, point up, as an SVG polygon."""
    points = []
    for i in range(10):
        radius = r if i % 2 == 0 else r * 0.382
        angle = math.pi / 2 + i * math.pi / 5
        points.append(f"{cx + radius * math.cos(angle):.1f},{cy - radius * math.sin(angle):.1f}")
    return f'<polygon points="{" ".join(points)}"/>'


def star_circle(cx: float, cy: float, r: float, star_r: float) -> str:
    """The circle of 12 stars symbolising the Union."""
    return "".join(
        star(cx + r * math.sin(i * math.pi / 6), cy - r * math.cos(i * math.pi / 6), star_r)
        for i in range(12)
    )


def braille_dots() -> str:
    dots = []
    for word, x0, y0 in BRAILLE_LINES:
        for n, letter in enumerate(word):
            for dot in BRAILLE[letter]:
                d = int(dot) - 1
                x = x0 + n * 60 + (d // 3) * 25
                y = y0 + (d % 3) * 25
                dots.append(f'<circle cx="{x}" cy="{y}" r="7.5"/>')
    return "".join(dots)


def heading_lines(name: str, max_width: float):
    """Split the card's name in the locale's language into one or two lines
    and choose a font size that fits them in max_width.

    Assumes an average glyph width of 0.52 em, which is generous for Arial.
    """
    size = min(40.0, max_width / (0.52 * len(name)))
    if size >= 30:
        return [name], round(size, 1)
    words = name.split()
    best = None
    for i in range(1, len(words)):
        lines = [" ".join(words[:i]), " ".join(words[i:])]
        longest = max(len(line) for line in lines)
        if best is None or longest < best[1]:
            best = (lines, longest)
    lines, longest = best
    return lines, round(min(34.0, max_width / (0.52 * longest)), 1)


def svg_template(locale: str, tr: dict, en: dict) -> str:
    labels = tr["labels"]
    english = en["name"]
    # The heading block: from the circle of stars to the hologram.
    head_x, head_w = 151, 531
    centre = head_x + head_w / 2

    heading = [f'<text x="{centre}" y="92" font-size="46" text-anchor="middle">{escape(english)}</text>']
    if locale != "en":
        lines, size = heading_lines(tr["name"], head_w)
        y = 140
        for line in lines:
            heading.append(f'<text x="{centre}" y="{y}" font-size="{size}" text-anchor="middle">{escape(line)}</text>')
            y += round(size * 1.12)

    strips, fields = [], []
    for i, claim in enumerate(FIELDS):
        y = 224 + i * 51
        label = en["labels"][claim] if locale == "en" else f'{labels[claim]}/{en["labels"][claim]}'
        strips.append(f'<rect x="316" y="{y}" width="520" height="41"/>')
        fields.append(
            f'<text x="326" y="{y + 13}" font-size="10.5" fill="{DARK_BLUE}">{escape(label)}</text>'
            f'<text x="326" y="{y + 34}" font-size="19" font-weight="700" fill="#0b1f44" clip-path="url(#field)">{{{{{claim}}}}}</text>'
        )

    title = english if locale == "en" else f'{english} – {tr["name"]}'
    desc = ". ".join(f"{labels[c]}: {{{{{c}}}}}" for c in ["issuing_country", *FIELDS, "assistance"])

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc" xml:lang="{locale}">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(desc)}</desc>
  <defs>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="32"/></clipPath>
    <clipPath id="field"><rect x="316" y="224" width="510" height="296"/></clipPath>
    <clipPath id="hologram"><rect x="696" y="21" width="138" height="89" rx="22"/></clipPath>
  </defs>
  <g clip-path="url(#card)" font-family="{FONT}">
    <!-- Dark blue card with light blue circles (Annex I, point 3) -->
    <rect width="{W}" height="{H}" fill="{DARK_BLUE}"/>
    <circle cx="644" cy="59" r="398" fill="{LIGHT_BLUE}" opacity="0.3"/>
    <circle cx="644" cy="59" r="195" fill="{LIGHT_BLUE}" opacity="0.6"/>

    <!-- Country code surrounded by the circle of 12 stars (Annex I, point 5) -->
    <g fill="#ffffff">{star_circle(78, 76, 52, 8.5)}</g>
    <text x="78" y="88" font-size="34" font-weight="700" fill="#ffffff" text-anchor="middle">{{{{issuing_country}}}}</text>

    <!-- Hologram -->
    <g clip-path="url(#hologram)">
      <rect x="696" y="21" width="138" height="89" fill="#c4c8d0" opacity="0.85"/>
      <g font-size="10.5" fill="#ffffff" opacity="0.9">
        {"".join(f'<text x="{690 - (i % 2) * 40}" y="{33 + i * 13}">{escape(english)} {escape(english)}</text>' for i in range(7))}
      </g>
      <g fill="#ffffff">{star_circle(765, 65, 26, 4.5)}</g>
    </g>

    <!-- Picture of the card holder: a wallet shows it from the picture claim -->
    <rect x="20" y="224" width="210" height="296" fill="#ffffff"/>
    <g fill="#dbe6f3">
      <circle cx="125" cy="330" r="44"/>
      <path d="M41 520 C41 432 88 392 125 392 C162 392 209 432 209 520 Z"/>
    </g>

    <!-- Data fields (Annex I, points 2 and 4) -->
    <g fill="#ffffff">{"".join(strips)}</g>

    <!-- 'European Disability Card' in braille, Marburg code dimensions (Annex I, point 7) -->
    <g fill="#a7a9ac" opacity="0.65">{braille_dots()}</g>

    <!-- Field labels and values -->
    {"".join(fields)}

    <!-- 'European Disability Card' in English and in the locale's language (Annex I, point 7) -->
    <g fill="#ffffff">
      {"".join(heading)}
    </g>

    <!-- The optional letter 'A' (Annex I, point 8) -->
    <text x="834" y="213" font-size="44" fill="#ffffff" text-anchor="end">{{{{assistance}}}}</text>
  </g>
</svg>
'''


def sri(data: bytes) -> str:
    return "sha256-" + base64.b64encode(hashlib.sha256(data).digest()).decode()


def main():
    translations = json.loads((ROOT / "scripts" / "translations.json").read_text())
    en = translations["en"]
    display, templates = [], {}
    for locale, tr in translations.items():
        path = ROOT / "templates" / "svg" / f"EuropeanDisabilityCard_{TEMPLATE}_{locale}.svg"
        content = svg_template(locale, tr, en)
        path.write_text(content)
        print(f"wrote {path.relative_to(ROOT)}")
        uri = SITE + str(path.relative_to(ROOT))
        display.append({
            "locale": locale,
            "name": tr["name"],
            "description": tr["description"],
            "rendering": {
                "simple": {"background_color": DARK_BLUE, "text_color": "#ffffff"},
                "svg_templates": [{"uri": uri, "uri#integrity": sri(content.encode())}],
            },
        })

    claims = []
    for name, mandatory, sd, on_card in CLAIMS:
        claim = {
            "path": [name],
            "display": [{"locale": loc, "label": tr["labels"][name]} for loc, tr in translations.items()],
        }
        if mandatory:
            claim["mandatory"] = True
        claim["sd"] = sd
        if on_card:
            claim["svg_id"] = name
        claims.append(claim)

    vct = {
        "vct": VCT,
        "name": "European Disability Card",
        "description": (
            "The European Disability Card of Directive (EU) 2024/2841 as an IETF SD-JWT VC: "
            "the holder's disability status, or entitlement to specific services based on a "
            "disability, is recognised by the issuing Member State. Draft, not a specification "
            "of the European Commission."
        ),
        "display": display,
        "claims": claims,
    }
    out = ROOT / "credentials" / VERSION / "EuropeanDisabilityCardVCT.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(vct, indent=2, ensure_ascii=False) + "\n")
    integrity = sri(out.read_bytes())
    print(f"wrote {out.relative_to(ROOT)} ({integrity})")
    update_examples(integrity)


def update_examples(integrity: str) -> None:
    """Set vct#integrity next to every use of this vct in examples/*.json and
    examples/sd-jwt-vc/*-claims.json. Run generate_examples.py afterwards to
    sign the examples again."""

    def update(node) -> bool:
        changed = False
        if isinstance(node, dict):
            if node.get("vct") == VCT and node.get("vct#integrity") != integrity:
                node["vct#integrity"] = integrity
                changed = True
            for value in node.values():
                changed |= update(value)
        elif isinstance(node, list):
            for value in node:
                changed |= update(value)
        return changed

    examples = ROOT / "examples"
    for path in sorted([*examples.glob("*.json"), *examples.glob("sd-jwt-vc/*-claims.json")]):
        data = json.loads(path.read_text())
        if update(data):
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
            print(f"updated vct#integrity in {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
