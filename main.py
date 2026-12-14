import os

TEXT = (
    "LOCKED CATALOG FORMULA — swap [PRODUCT] only; all else fixed for series consistency. "
    "Photoreal studio shot of [PRODUCT], centered, 75% of square 1:1 frame, 10% marketplace safe margin. "
    "Background: seamless matte white #FFFFFF, no horizon. Angle/lens: front three-quarter 15°, eye-level, 100mm, f/11, deep focus. "
    "Lighting seed: softbox 45° left, fill card right, same soft contact shadow every SKU. "
    "Surface switch: matte=soft diffusion; glossy=strip-light reflections; transparent=black cards, defined edges. "
    "Style: premium e-commerce, true color. Negative: no props, hands, text, logo, blur, warped shape. "
    "EXAMPLE: speckled ceramic mug, matte switch, centered 75% square, white #FFFFFF, 15° 100mm f/11, softbox left, contact shadow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
