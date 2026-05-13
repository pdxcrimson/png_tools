# PNG Palette Optimizer

A command-line tool that reduces PNG file sizes by converting full-color images to indexed (palette-based) color using the optimal bit depth.

## What It Does

For each PNG found in a directory (searched recursively), the tool:

1. Reads the image and converts it to RGBA8 format
2. Builds a color palette from all unique colors in the image
3. Calculates the minimum bit depth required to represent the palette (1, 2, 4, or 8 bits)
4. Re-encodes the PNG using indexed color with maximum compression (level 9)
5. Saves the result to an `output/` subfolder alongside the original

This is most effective on images that use a limited number of colors, such as pixel art, icons, sprites, and simple graphics.

## Requirements

- [uv](https://docs.astral.sh/uv/) (installs Python and dependencies for you)

### Installing uv

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows:**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Setting up the project

Initialize the project and add the dependency:  

```bash
uv init
uv add pypng
```

This creates a virtual environment in `.venv/`, a `pyproject.toml` tracking your dependencies, and a `uv.lock` lockfile for reproducible installs. You don't need to manually activate the environment.

If you're cloning this project on a new machine, just run:

```bash
uv sync
```

## Usage

Run the script with `uv run` so it automatically uses the managed environment:

```bash
uv run png_optimizer.py
```

You will be prompted to enter a directory path (relative to your current working directory):

```
PNG optimizer
Type the directory that you want optimized:
> assets/sprites
```

The script will walk the directory recursively, process every `.png` file it finds, and write optimized versions to an `output/` folder within each source folder.

**Example:** if the input is `assets/sprites/player.png`, the output will be `assets/sprites/output/player.png`.

## Limitations

- **Skips grayscale images** — only RGB/RGBA images are processed.
- **Maximum 256 colors** — PNG indexed color supports up to 8-bit (256 color) palettes. Images with more than 256 unique colors will likely cause an error and be skipped.
- **No in-place replacement** — originals are never modified; outputs always go to the `output/` subfolder.
- A debug file `pngout.txt` is written to the working directory for each processed image, containing the raw palette and pixel map data.

## Notes

- The bit depth is rounded up to the nearest valid PNG bit depth (1, 2, 4, or 8).