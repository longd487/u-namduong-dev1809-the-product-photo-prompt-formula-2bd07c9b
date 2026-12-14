import os

ENTRY = """FORMULA (swap only [brackets]): Studio photo of [product+material+color], [pose: upright, hero side to camera], centered, 80% of frame, on [background: seamless matte-white cyclorama], lit by [lighting: softbox upper-left, bounce card right, faint rim light], shot at [angle: eye-level, 15 degrees above] with [lens: 85mm, f/8, sharp front-to-back], [style: crisp e-commerce hero shot, true color, soft shadow], no props, text, hands or watermark.
EXAMPLE: Studio photo of a matte sage ceramic mug, handle right, centered, 80% of frame, on seamless matte-white cyclorama, lit by softbox upper-left, bounce card right, rim light, eye-level, 15 degrees above, 85mm, f/8, sharp front-to-back, crisp e-commerce hero shot, true color, soft shadow, no props, text, hands or watermark."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
