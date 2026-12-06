"""Render the README's Aegisub workflow animation with Pillow."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


FONT_DIR = Path("C:/Windows/Fonts")
TITLE = ImageFont.truetype(str(FONT_DIR / "segoeuib.ttf"), 33)
LABEL = ImageFont.truetype(str(FONT_DIR / "segoeuib.ttf"), 19)
BODY = ImageFont.truetype(str(FONT_DIR / "segoeui.ttf"), 16)
STEPS = (
    ("Select lines", "Subtitle grid"),
    ("Run macro", "Lua or MoonScript"),
    ("Preview effect", "ASS and libass"),
    ("Export subtitles", "Save the ASS file"),
)
WIDTH, HEIGHT = 960, 260
FRAMES = []

for current in range(len(STEPS)):
    frame = Image.new("RGB", (WIDTH, HEIGHT), "#101b2b")
    draw = ImageDraw.Draw(frame)
    draw.text((36, 30), "Aegisub Automation Pack", fill="#f1f5f9", font=TITLE)
    draw.text((36, 78), "Subtitle typesetting workflow", fill="#bccbd9", font=BODY)

    for idx, (name, description) in enumerate(STEPS):
        x = 36 + 225 * idx
        active = idx == current
        draw.rounded_rectangle(
            (x, 128, x + 211, 218), radius=14,
            fill="#344762" if active else "#1d2c42",
            outline="#9abce8" if active else "#47607c",
            width=2,
        )
        for text, y, font, color in (
            (name, 151, LABEL, "#f1f5f9"),
            (description, 181, BODY, "#d0deec"),
        ):
            bbox = draw.textbbox((x + 16, y), text, font=font)
            assert bbox[0] >= x + 14 and bbox[2] <= x + 192 and bbox[3] <= 208
            draw.text((x + 16, y), text, fill=color, font=font)

    FRAMES.append(frame)

target = Path(__file__).resolve().parents[1] / "assets" / "aegisub-workflow.gif"
FRAMES[0].save(
    target,
    save_all=True,
    append_images=FRAMES[1:],
    duration=[1400, 1400, 1400, 1800],
    loop=0,
    disposal=2,
)
