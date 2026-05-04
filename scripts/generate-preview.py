from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "spritesheet.webp"
MEDIA = ROOT / "media"
CELL_W = 192
CELL_H = 208


def checker(size: tuple[int, int]) -> Image.Image:
    image = Image.new("RGBA", size, (255, 255, 255, 255))
    draw = ImageDraw.Draw(image)
    tile = 16
    for y in range(0, size[1], tile):
        for x in range(0, size[0], tile):
            if (x // tile + y // tile) % 2:
                draw.rectangle((x, y, x + tile - 1, y + tile - 1), fill=(224, 224, 224, 255))
    return image


def main() -> None:
    MEDIA.mkdir(exist_ok=True)
    sheet = Image.open(SHEET).convert("RGBA")

    frames = []
    for col in range(8):
        frame = checker((CELL_W, CELL_H))
        crop = sheet.crop((col * CELL_W, CELL_H, (col + 1) * CELL_W, CELL_H * 2))
        frame.alpha_composite(crop)
        frames.append(frame.resize((CELL_W * 2, CELL_H * 2), Image.Resampling.NEAREST))

    frames[0].save(
        MEDIA / "running-preview.gif",
        save_all=True,
        append_images=frames[1:],
        duration=110,
        loop=0,
        disposal=2,
    )

    strip = checker((CELL_W * 8, CELL_H))
    strip.alpha_composite(sheet.crop((0, CELL_H, CELL_W * 8, CELL_H * 2)))
    strip.save(MEDIA / "running-preview-strip.png")


if __name__ == "__main__":
    main()
