# Accelerate Your Mind Codex Pet

<p align="center">
  <img src="media/hero.png" alt="Accelerate your mind character artwork" width="720">
</p>

`精神を加速させろ` / `Accelerate your mind.` is a custom Codex pet with a fixed intense face, a deadpan standing pose, and noisy running text that cycles red, blue, and green.

<p align="center">
  <img src="media/running-preview.gif" alt="Running animation preview" width="576">
</p>

## Install

Download the latest zip from:

```text
https://github.com/KetsuMonda/Codex_pet/releases/latest
```

Copy this folder into your Codex custom pets directory:

```text
~/.codex/pets/accelerate-your-mind/
```

The final folder should contain:

```text
~/.codex/pets/accelerate-your-mind/
  pet.json
  spritesheet.webp
```

On Windows PowerShell, from this repository:

```powershell
.\scripts\install.ps1
```

On macOS or Linux:

```bash
./scripts/install.sh
```

Then open Codex:

1. Go to `Settings` -> `Appearance` -> `Avatar`.
2. Select `精神を加速させろ`.
3. Press `Wake Pet` if the pet is not visible.

## Files

- `pet.json` is the Codex custom pet manifest.
- `spritesheet.webp` is the 8 x 9 Codex pet animation atlas.
- `media/hero.png` is the original large reference artwork.
- `media/running-preview.gif` is a preview of the running text color loop.

## Compatibility

This pet uses the local custom pet format currently loaded by the Codex app from:

```text
${CODEX_HOME:-$HOME/.codex}/pets/<pet-name>/
```

The spritesheet is a transparent-capable WebP atlas sized `1536x1872`, arranged as 8 columns by 9 rows of `192x208` cells.

## License

Artwork and package files are dedicated to the public domain under CC0 1.0 Universal. See [LICENSE.md](LICENSE.md).

This project is an unofficial custom pet package and is not affiliated with OpenAI.
