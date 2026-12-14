# Product photo prompt formula entry: template plus filled example.
# Every photographic decision is a named slot; defaults are filled in.
import os

TEXT = (
    "FORMULA: [PRODUCT + material/color], centered hero shot, "
    "[ANGLE: 45-degree three-quarter], [LENS: 85mm, f/8, tack-sharp], "
    "[LIGHTING: softbox upper-left + white bounce right, gentle shadow], "
    "[BACKGROUND: seamless matte #F7F7F5, subtle reflection], "
    "[STYLE: premium e-commerce, true color, no props/hands/text], "
    "square crop, label readable.\n"
    "EXAMPLE: matte black wireless earbuds case, centered hero shot, "
    "45-degree three-quarter, 85mm f/8 tack-sharp, softbox upper-left + "
    "white bounce right, seamless matte #F7F7F5 with gentle shadow, "
    "premium e-commerce, true color, no props/hands/text, square crop, "
    "logo readable."
)


def main():
    # Guard the gate: under 120 words and at most 780 characters.
    assert len(TEXT.split()) < 120
    assert 1 <= len(TEXT) <= 780
    for slot in ("[ANGLE:", "[LENS:", "[LIGHTING:", "[BACKGROUND:", "[STYLE:"):
        assert slot in TEXT, slot
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
