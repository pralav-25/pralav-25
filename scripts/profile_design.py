#!/usr/bin/env python3
"""Render the profile's editorial artwork locally, without API calls or fonts."""

import argparse
from html import escape
from pathlib import Path

THEMES = {
    "dark": {
        "bg": "#10161b",
        "ink": "#f4f5ed",
        "muted": "#a8b5b6",
        "line": "#2b373c",
        "accent": "#d6f369",
        "panel": "#1a252a",
    },
    "light": {
        "bg": "#f4f5ee",
        "ink": "#182822",
        "muted": "#56685e",
        "line": "#ced7ca",
        "accent": "#426019",
        "panel": "#e6ebdd",
    },
}
FONT = "Arial, Helvetica, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Consolas, monospace"


def svg(width, height, title, description, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title>\n<desc id="desc">{escape(description)}</desc>\n'
        f'<g font-family="{FONT}">{body}</g>\n</svg>\n'
    )


def ridge(path, tone, steps, dx, dy):
    """Repeat a crest at increasing intervals, masking the more distant hills."""
    strokes = []
    for i in range(steps):
        distance = i * dy + 0.24 * i * i
        weight = 2.4 - 1.1 * i / steps
        opacity = (1 - i / steps) ** 1.25
        strokes.append(
            f'<path d="{path}" transform="translate({i * dx} {distance:.2f})" '
            f'stroke-width="{weight:.2f}" stroke-opacity="{opacity:.3f}"/>'
        )
    return (
        f'<path d="{path} V420 H-140 Z" fill="url(#sky)"/>\n'
        f'<g fill="none" stroke="url(#{tone})">\n'
        + "\n".join(strokes)
        + "\n</g>"
    )


def hero(theme):
    """A pair of drifting curves, in daylight and after dark."""
    if theme == "dark":
        sky, horizon = "#031526", "#0b263b"
        ink, muted = "#f6f7ee", "#a9c8d9"
        far, middle, crest, water = "#235478", "#459be3", "#b2efdf", "#2377e8"
        sun = "#ff5827"
    else:
        sky, horizon = "#faf8ef", "#e1f0f1"
        ink, muted = "#10283e", "#355571"
        far, middle, crest, water = "#8eb0c2", "#2971b1", "#006e79", "#15518a"
        sun = "#fa5425"

    distant = "M-140 264 C110 214 193 344 427 243 S657 102 797 168 S999 42 1240 137"
    left = "M-140 259 C103 235 190 353 395 278 S567 129 721 211 S1038 138 1240 180"
    right = "M-140 278 C170 238 318 394 621 275 S875 35 988 102 S1113 199 1240 157"
    near = "M-140 307 C104 232 224 409 552 305 S792 219 950 258 S1080 322 1240 268"
    return svg(
        1120,
        350,
        "Pralav Singh — Machine learning and open source",
        "Two sets of blue data curves form a landscape beneath a vermilion sun.",
        f"""
<defs>
  <clipPath id="frame"><rect width="1120" height="350" rx="18"/></clipPath>
  <linearGradient id="sky" gradientUnits="userSpaceOnUse" x2="0" y2="350">
    <stop stop-color="{sky}"/><stop offset="1" stop-color="{horizon}"/>
  </linearGradient>
  <linearGradient id="far"><stop stop-color="{far}"/><stop offset="1" stop-color="{far}"/></linearGradient>
  <linearGradient id="middle" x2="0" y2="1">
    <stop stop-color="{middle}"/><stop offset="1" stop-color="{far}"/>
  </linearGradient>
  <linearGradient id="crest" x2="0" y2="1">
    <stop stop-color="{crest}"/><stop offset=".44" stop-color="{middle}"/><stop offset="1" stop-color="{water}"/>
  </linearGradient>
</defs>
<g clip-path="url(#frame)">
<rect width="1120" height="350" fill="url(#sky)"/>
<circle cx="772" cy="92" r="32" fill="{sun}"/>
{ridge(distant, "far", 14, -2, 5)}
<path d="{distant}" transform="translate(0 -9)" fill="none" stroke="{far}" stroke-width="3" stroke-linecap="round" stroke-dasharray=".1 12"/>
{ridge(left, "crest", 17, -2, 5)}
{ridge(right, "crest", 24, 3, 5)}
{ridge(near, "middle", 16, 2, 6)}
<text x="56" y="137" font-family="Georgia, 'Times New Roman', serif" font-size="86" letter-spacing="-3.6" fill="{ink}">Pralav Singh</text>
<text x="61" y="189" font-size="26" letter-spacing=".35" fill="{muted}">Machine learning &amp; open source</text>
</g>
""",
    )


FEATURES = {
    "shiftwatch": (
        "01",
        "MODELS + MONITORING",
        "#b4b6fc",
        "#4b4291",
        "Two contrasting distribution curves represent monitoring changes in data.",
    ),
    "dataset-gate": (
        "02",
        "DATA QUALITY",
        "#d6f369",
        "#426019",
        "A table of checks passes through a data-quality gate.",
    ),
    "interleave": (
        "03",
        "INTERACTIVE SYSTEMS",
        "#f3b78e",
        "#8b432b",
        "Two worker traces cross and arrive at a shared state.",
    ),
    "structiq": (
        "04",
        "APIS + APPLICATIONS",
        "#89d4d7",
        "#225e68",
        "A bridge and mapped locations represent maintenance workspaces.",
    ),
}


def feature(name, theme):
    number, label, dark, light, description = FEATURES[name]
    t = THEMES[theme]
    color = dark if theme == "dark" else light
    drawings = {
        "shiftwatch": '<path d="M34 113h436M66 64v71" opacity=".3"/><path d="M67 112c46 0 50-56 88-56s43 56 92 56"/><path d="M183 112c47 0 58-67 99-67s51 67 119 67" stroke-dasharray="6 5"/><circle cx="155" cy="56" r="5"/><circle cx="282" cy="45" r="5"/>',
        "dataset-gate": '<rect x="74" y="53" width="145" height="76" rx="8"/><path d="M74 78h145m-97-25v76m49-76v76m-97-26h145" opacity=".35"/><path d="M247 91h54m-9-8 9 8-9 8"/><rect x="330" y="52" width="78" height="78" rx="15"/><path d="m348 91 14 14 29-32" stroke-width="4"/>',
        "interleave": '<path d="M56 65h113c44 0 61 51 102 51h155"/><path d="M56 116h114c42 0 62-51 104-51h152" stroke-dasharray="7 5"/><circle cx="108" cy="65" r="8"/><circle cx="319" cy="65" r="8"/><circle cx="371" cy="116" r="8"/><path d="M427 56v69"/>',
        "structiq": '<path d="M58 121h366M90 121V65m305 56V65M90 87h305M91 65q151 103 303 0M139 90v31m50-18v18m53-13v13m51-18v18m51-31v31"/><circle cx="91" cy="55" r="7"/><circle cx="394" cy="55" r="7"/>',
    }
    return svg(
        500,
        158,
        label.title(),
        description,
        f'''
<rect width="500" height="158" rx="12" fill="{t["panel"]}"/>
<rect x=".5" y=".5" width="499" height="157" rx="12" fill="none" stroke="{t["line"]}"/>
<text x="22" y="28" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.5" fill="{color}">{label}</text>
<text x="474" y="29" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{number}</text>
<g fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{drawings[name]}</g>
''',
    )


def button(label, width, primary=False):
    fill, ink = ("#d6f369", "#182822") if primary else ("#1a252a", "#f4f5ed")
    return svg(
        width,
        40,
        label,
        f"Navigation link: {label}",
        f'''
<rect x=".5" y=".5" width="{width - 1}" height="39" rx="8" fill="{fill}" stroke="{fill}"/>
<text x="{width / 2}" y="25" text-anchor="middle" font-size="14" font-weight="700" fill="{ink}">{escape(label)}</text>
''',
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", type=Path, default=Path(__file__).resolve().parents[1] / "assets"
    )
    output = parser.parse_args().out
    output.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (output / f"profile-hero-{theme}.svg").write_text(hero(theme), encoding="utf-8")
        for name in FEATURES:
            (output / f"feature-{name}-{theme}.svg").write_text(
                feature(name, theme), encoding="utf-8"
            )
    for name, label, width, primary in [
        ("portfolio", "Explore my portfolio ↗", 188, True),
        ("email", "Let's connect ↗", 142, False),
        ("demo", "Try ShiftWatch ↗", 155, False),
    ]:
        (output / f"link-{name}.svg").write_text(
            button(label, width, primary), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
