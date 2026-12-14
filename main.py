import os

# Three variants were drafted; the winner locks every photographic
# decision as a fill-in slot while keeping the outdoor-terrain angle.
VARIANTS = [
    # V1: terrain-first, but lighting/style slots were too vague.
    "FORMULA: [PRODUCT] on [TERRAIN], [ANGLE], [LENS], [LIGHTING], "
    "[BACKGROUND], [STYLE]. EXAMPLE: headlamp on wet rock at dawn.",
    # V2: studio-first, but the real-terrain proof got buried.
    "FORMULA: studio product photo of [PRODUCT], [LIGHTING], [LENS], "
    "[ANGLE], [BACKGROUND], [STYLE]. EXAMPLE: tent on studio backdrop.",
    # V3 (chosen): terrain hero shot + locked studio decisions + negatives.
    (
        "FORMULA (swap only brackets): [PRODUCT + color/material], hero "
        "shot on [REAL TERRAIN: wet rock/moss/sand], [ANGLE: 45-degree "
        "low], [LENS: 85mm, f/8], [LIGHTING: softbox key left + rim "
        "right], [BACKGROUND: blurred trail/forest, no people/text], "
        "[FRAME: product fills 70%, 4:5], [STYLE: studio-clean "
        "e-commerce, true color, sharp texture]. Negative: no hands, "
        "logo distortion, clutter, CGI look.\n"
        "EXAMPLE: matte orange 350-lumen headlamp with woven strap, hero "
        "shot on wet granite beside moss, 45-degree low angle, 85mm f/8, "
        "softbox key left + cool rim right, blurred pine-trail "
        "background, fills 70% of 4:5 frame, studio-clean e-commerce, "
        "true color, sharp strap texture, rain droplets; no hands, "
        "text, clutter or CGI look."
    ),
]

ENTRY = VARIANTS[2]


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
