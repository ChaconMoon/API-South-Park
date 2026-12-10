r"""
Generate South Park API DevBlog header and social thumbnails using GIMP 3.

This script drives GIMP 3 (Flatpak ``org.gimp.GIMP`` or native ``gimp``) in
headless Python-Fu batch mode to produce:

- WebP DevBlog header (``1920x1080``) in ``website/posts/thumbnails/``
- JPEG social media thumbnail (``1920x1002``) in
  ``website/posts/social_media_thumbnails/``
- Editable GIMP project (``.xcf``) in ``website/posts/thumbnails/Templates/``

Features:
- Blurred, aspect-filled background with subtle dark scrim.
- Large auto-fitted ``South Park Regular`` text filling most of the canvas
  with white fill and thick dark outer outline.
- Automatic synthetic rectangular acute accents (``Á``, ``É``, ``Í``, ``Ó``,
  ``Ú``) drawn on a dedicated editable GIMP layer so accented Spanish vowels
  render natively in ``South Park Regular`` without font fallback.

Example:
    poetry run python scripts/generate_blog_thumbnail.py \
        --background website/posts/thumbnails/Kenny_Deaths_Background.png \
        --name The_Kenny_Deaths_Update \
        --title-en "THE KENNY\\nDEATHS\\nUPDATE" \
        --title-es "ACTUALIZACIÓN\\nDE LAS MUERTES\\nDE KENNY"

"""

from __future__ import annotations

import argparse
import json
import logging
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LOGGER = logging.getLogger(__name__)

REPO_ROOT = Path(__file__).resolve().parent.parent
THUMBNAILS_DIR = REPO_ROOT / "website" / "posts" / "thumbnails"
TEMPLATES_DIR = THUMBNAILS_DIR / "Templates"
SOCIAL_DIR = REPO_ROOT / "website" / "posts" / "social_media_thumbnails"

GIMP_BATCH_SCRIPT = r'''
import json
import math
import os

import gi

gi.require_version("Gegl", "0.4")
gi.require_version("Gimp", "3.0")
from gi.repository import Gegl, Gimp, Gio

Gegl.init(None)

config_path = os.environ["SP_THUMB_CONFIG"]
with open(config_path, encoding="utf-8") as fh:
    cfg = json.load(fh)

canvas_w = int(cfg["width"])
canvas_h = int(cfg["height"])
social_h = int(cfg["social_height"])
font_name = cfg["font_name"]
max_font_size = float(cfg["font_size"])
line_spacing = float(cfg["line_spacing"])
outline_width = float(cfg["outline_width"])
overlay_opacity = float(cfg["overlay_opacity"])
blur_radius = float(cfg["blur_radius"])
save_xcf = bool(cfg["save_xcf"])

font = Gimp.Font.get_by_name(font_name)
if font is None:
    raise RuntimeError(f"Font not found in GIMP: {font_name!r}")

bg_file = Gio.File.new_for_path(cfg["background"])

ACUTE_MAP = {
    "Á": "A",
    "É": "E",
    "Í": "I",
    "Ó": "O",
    "Ú": "U",
    "á": "a",
    "é": "e",
    "í": "i",
    "ó": "o",
    "ú": "u",
}


def _strip_accents(title: str) -> tuple[str, list[tuple[int, int]]]:
    """Strip acute accents and return cleaned text plus (line_idx, char_idx) list."""
    clean_lines: list[str] = []
    accents: list[tuple[int, int]] = []
    for line_idx, line in enumerate(title.split("\n")):
        chars: list[str] = []
        for char_idx, ch in enumerate(line):
            if ch in ACUTE_MAP:
                accents.append((line_idx, char_idx))
                chars.append(ACUTE_MAP[ch])
            else:
                chars.append(ch)
        clean_lines.append("".join(chars))
    return "\n".join(clean_lines), accents


def _measure_text(
    img: Gimp.Image, text: str, font_size: float, unit_px: Gimp.Unit
) -> tuple[int, int]:
    """Measure rendered width and height of a single text snippet in GIMP."""
    if not text:
        return 0, 0
    tmp = Gimp.TextLayer.new(img, text, font, font_size, unit_px)
    tmp.set_outline(Gimp.TextOutline.STROKE_FILL)
    tmp.set_outline_direction(Gimp.TextOutlineDirection.OUTER)
    tmp.set_outline_width(outline_width, unit_px)
    w, h = tmp.get_width(), tmp.get_height()
    return w, h


def _draw_rotated_rect(
    img: Gimp.Image,
    layer: Gimp.Layer,
    cx: float,
    cy: float,
    rect_w: float,
    rect_h: float,
    angle_deg: float,
    border: float,
) -> None:
    """Draw a tilted rounded white rectangle with dark border centered at (cx, cy)."""
    rad = math.radians(angle_deg)
    cos_a = math.cos(rad)
    sin_a = math.sin(rad)

    def _rounded_poly(w: float, h: float, radius: float, segs: int = 8) -> list[float]:
        r = min(radius, w / 2.0, h / 2.0)
        hw = w / 2.0 - r
        hh = h / 2.0 - r
        arcs = [
            (hw, -hh, -math.pi / 2.0, 0.0),
            (hw, hh, 0.0, math.pi / 2.0),
            (-hw, hh, math.pi / 2.0, math.pi),
            (-hw, -hh, math.pi, 1.5 * math.pi),
        ]
        pts: list[float] = []
        for acx, acy, a0, a1 in arcs:
            for step in range(segs + 1):
                ang = a0 + (a1 - a0) * (step / segs)
                x = acx + r * math.cos(ang)
                y = acy + r * math.sin(ang)
                pts.append(cx + x * cos_a - y * sin_a)
                pts.append(cy + x * sin_a + y * cos_a)
        return pts

    Gimp.context_push()
    Gimp.context_set_antialias(True)

    inner_radius = rect_w * 0.18
    # Outer dark border rounded rectangle
    outer_pts = _rounded_poly(
        rect_w + 2.0 * border, rect_h + 2.0 * border, inner_radius + border * 0.55
    )
    img.select_polygon(Gimp.ChannelOps.REPLACE, outer_pts)
    Gimp.context_set_foreground(Gegl.Color.new("#1c1c1c"))
    layer.edit_fill(Gimp.FillType.FOREGROUND)

    # Inner white fill rounded rectangle
    inner_pts = _rounded_poly(rect_w, rect_h, inner_radius)
    img.select_polygon(Gimp.ChannelOps.REPLACE, inner_pts)
    Gimp.context_set_foreground(Gegl.Color.new("#ffffff"))
    layer.edit_fill(Gimp.FillType.FOREGROUND)

    Gimp.Selection.none(img)
    Gimp.context_pop()


def _add_fake_accents(
    img: Gimp.Image,
    clean_text: str,
    accents: list[tuple[int, int]],
    text_layer: Gimp.TextLayer,
    font_size: float,
    unit_px: Gimp.Unit,
) -> None:
    """Create an editable layer with rectangular acute accents above stripped vowels."""
    if not accents:
        return

    accent_layer = Gimp.Layer.new(
        img,
        "Accents",
        canvas_w,
        canvas_h,
        Gimp.ImageType.RGBA_IMAGE,
        100.0,
        Gimp.LayerMode.NORMAL,
    )
    img.insert_layer(accent_layer, None, 0)

    lines = clean_text.split("\n")
    _, off_x, off_y = text_layer.get_offsets()
    box_w = text_layer.get_width()
    box_h = text_layer.get_height()
    line_h = box_h / max(1, len(lines))

    # Measure rectangle proportions relative to font_size
    rect_w = max(12.0, font_size * 0.11)
    rect_h = max(24.0, font_size * 0.24)
    border = max(6.0, outline_width * 0.72)

    for line_idx, char_idx in accents:
        line = lines[line_idx]
        full_w, _ = _measure_text(img, line, font_size, unit_px)
        prefix_w, _ = _measure_text(img, line[:char_idx], font_size, unit_px)
        upto_w, _ = _measure_text(img, line[: char_idx + 1], font_size, unit_px)

        line_start_x = off_x + (box_w - full_w) / 2.0
        char_center_x = line_start_x + (prefix_w + upto_w) / 2.0
        # Place tilted acute accent (/) cleanly above the top of the letter
        line_top_y = off_y + line_idx * line_h
        accent_cy = line_top_y - font_size * 0.13

        _draw_rotated_rect(
            img,
            accent_layer,
            char_center_x,
            accent_cy,
            rect_w,
            rect_h,
            angle_deg=35.0,
            border=border,
        )


def _build_variant(variant: dict) -> None:
    raw_title = variant["title"]
    clean_title, accents = _strip_accents(raw_title)
    webp_path = variant["webp_path"]
    jpg_path = variant["jpg_path"]
    xcf_path = variant["xcf_path"]

    img = Gimp.Image.new(canvas_w, canvas_h, Gimp.ImageBaseType.RGB)

    # 1. Background layer (aspect-fill cover to canvas_w x canvas_h)
    bg_layer = Gimp.file_load_layer(Gimp.RunMode.NONINTERACTIVE, img, bg_file)
    bg_layer.set_name("Background")
    img.insert_layer(bg_layer, None, 0)

    src_w = bg_layer.get_width()
    src_h = bg_layer.get_height()
    scale = max(canvas_w / src_w, canvas_h / src_h)
    new_w = max(canvas_w, round(src_w * scale))
    new_h = max(canvas_h, round(src_h * scale))
    if new_w != src_w or new_h != src_h:
        bg_layer.scale(new_w, new_h, False)
    bg_layer.set_offsets((canvas_w - new_w) // 2, (canvas_h - new_h) // 2)
    bg_layer.resize_to_image_size()

    if blur_radius > 0:
        blur_filter = Gimp.DrawableFilter.new(
            bg_layer, "gegl:gaussian-blur", "Background Blur"
        )
        blur_cfg = blur_filter.get_config()
        blur_cfg.set_property("std-dev-x", blur_radius)
        blur_cfg.set_property("std-dev-y", blur_radius)
        blur_filter.update()
        bg_layer.merge_filter(blur_filter)

    # 2. Semi-transparent dark scrim for text readability
    if overlay_opacity > 0:
        scrim = Gimp.Layer.new(
            img,
            "Dark Overlay",
            canvas_w,
            canvas_h,
            Gimp.ImageType.RGBA_IMAGE,
            overlay_opacity,
            Gimp.LayerMode.NORMAL,
        )
        img.insert_layer(scrim, None, 0)
        Gimp.context_push()
        Gimp.context_set_foreground(Gegl.Color.new("#000000"))
        scrim.fill(Gimp.FillType.FOREGROUND)
        Gimp.context_pop()

    # 3. Editable South Park text layer sized to fill most of the frame
    font_size = max_font_size
    unit_px = Gimp.Unit.pixel()
    text_layer = Gimp.TextLayer.new(img, clean_title, font, font_size, unit_px)
    text_layer.set_name("Title")
    img.insert_layer(text_layer, None, 0)

    text_layer.set_color(Gegl.Color.new("#ffffff"))
    text_layer.set_justification(Gimp.TextJustification.CENTER)
    text_layer.set_line_spacing(line_spacing)
    text_layer.set_outline(Gimp.TextOutline.STROKE_FILL)
    text_layer.set_outline_direction(Gimp.TextOutlineDirection.OUTER)
    text_layer.set_outline_color(Gegl.Color.new("#1c1c1c"))
    text_layer.set_outline_width(outline_width, unit_px)
    text_layer.set_outline_join_style(Gimp.JoinStyle.ROUND)
    text_layer.set_outline_antialias(True)

    max_text_w = int(canvas_w * 0.88)
    max_text_h = int(canvas_h * 0.78)
    while font_size > 80.0 and (
        text_layer.get_width() > max_text_w or text_layer.get_height() > max_text_h
    ):
        font_size -= 6.0
        text_layer.set_font_size(font_size, unit_px)

    off_x = (canvas_w - text_layer.get_width()) // 2
    off_y = (canvas_h - text_layer.get_height()) // 2
    # Shift slightly down if top line has accents so fake tilde has top breathing room
    if any(line_idx == 0 for line_idx, _ in accents):
        max_y = canvas_h - text_layer.get_height() - 16
        off_y = min(max_y, off_y + int(font_size * 0.12))
    text_layer.set_offsets(off_x, off_y)

    # 4. Synthetic rectangular acute accents on a dedicated editable layer
    _add_fake_accents(img, clean_title, accents, text_layer, font_size, unit_px)

    # Save editable XCF project
    if save_xcf and xcf_path:
        Gimp.file_save(Gimp.RunMode.NONINTERACTIVE, img, Gio.File.new_for_path(xcf_path))

    # Export flattened 1920x1080 WebP header
    export_img = img.duplicate()
    export_img.flatten()
    Gimp.file_save(
        Gimp.RunMode.NONINTERACTIVE, export_img, Gio.File.new_for_path(webp_path)
    )

    # Export center-cropped 1920x1002 JPEG for social media previews
    crop_y = max(0, (canvas_h - social_h) // 2)
    export_img.crop(canvas_w, social_h, 0, crop_y)
    Gimp.file_save(
        Gimp.RunMode.NONINTERACTIVE, export_img, Gio.File.new_for_path(jpg_path)
    )

    export_img.delete()
    img.delete()


for item in cfg["variants"]:
    _build_variant(item)
'''


def _find_gimp_command() -> list[str]:
    """Return the command prefix to launch GIMP 3 in batch mode."""
    native = shutil.which("gimp")
    if native:
        return [native]

    flatpak = shutil.which("flatpak")
    if flatpak:
        return [flatpak, "run", "org.gimp.GIMP"]

    msg = "GIMP 3 was not found in PATH or via Flatpak (org.gimp.GIMP)."
    raise RuntimeError(msg)


def _normalize_title(text: str) -> str:
    """Decode literal backslash-n sequences from CLI arguments into newlines."""
    return text.replace("\\n", "\n")


def _build_gimp_batch_cmd(gimp_cmd: list[str], cfg_path: Path) -> list[str]:
    """Build the headless GIMP 3 command line for native or Flatpak installs."""
    if Path(gimp_cmd[0]).name == "flatpak":
        return [
            gimp_cmd[0],
            "run",
            f"--env=SP_THUMB_CONFIG={cfg_path}",
            "org.gimp.GIMP",
            "-i",
            "--batch-interpreter=python-fu-eval",
            "-b",
            GIMP_BATCH_SCRIPT,
            "--quit",
        ]
    return [
        *gimp_cmd,
        "-i",
        "--batch-interpreter=python-fu-eval",
        "-b",
        GIMP_BATCH_SCRIPT,
        "--quit",
    ]


def _collect_variants(args: argparse.Namespace) -> list[dict[str, str]]:
    """Build variant specifications for requested languages."""
    variants: list[dict[str, str]] = []
    for lang, raw_title in (("EN", args.title_en), ("ES", args.title_es)):
        if not raw_title:
            continue
        base = f"{args.name}_{lang}"
        variants.append(
            {
                "lang": lang,
                "title": _normalize_title(raw_title),
                "webp_path": str(THUMBNAILS_DIR / f"{base}.webp"),
                "jpg_path": str(SOCIAL_DIR / f"{base}.jpg"),
                "xcf_path": str(TEMPLATES_DIR / f"{base}.xcf"),
            }
        )
    return variants


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments for thumbnail generation."""
    parser = argparse.ArgumentParser(
        description=(
            "Generate South Park API DevBlog WebP headers, JPEG social thumbnails, "
            "and editable GIMP XCF templates."
        )
    )
    parser.add_argument(
        "--background",
        required=True,
        type=Path,
        help="Path to the background image (PNG/JPG/WEBP).",
    )
    parser.add_argument(
        "--name",
        required=True,
        help="Base output name without language suffix (e.g. The_Kenny_Deaths_Update).",
    )
    parser.add_argument(
        "--title-en",
        help="English title text (use \\n for line breaks).",
    )
    parser.add_argument(
        "--title-es",
        help="Spanish title text (use \\n for line breaks).",
    )
    parser.add_argument(
        "--font",
        default="South Park Regular",
        help="GIMP font name (default: 'South Park Regular').",
    )
    parser.add_argument(
        "--font-size",
        type=float,
        default=340.0,
        help="Maximum font size in pixels before auto-fit (default: 340).",
    )
    parser.add_argument(
        "--line-spacing",
        type=float,
        default=24.0,
        help="Line spacing in pixels between lines (default: 24).",
    )
    parser.add_argument(
        "--outline-width",
        type=float,
        default=16.0,
        help="Outer text stroke width in pixels (default: 16).",
    )
    parser.add_argument(
        "--overlay-opacity",
        type=float,
        default=28.0,
        help="Dark background scrim opacity 0-100 (default: 28).",
    )
    parser.add_argument(
        "--blur-radius",
        type=float,
        default=18.0,
        help="Gaussian blur radius for background (default: 18).",
    )
    parser.add_argument(
        "--no-xcf",
        action="store_true",
        help="Skip saving editable .xcf files under Templates/.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run GIMP 3 headless to generate requested DevBlog thumbnail variants."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = _parse_args(argv)

    bg_path = args.background.resolve()
    if not bg_path.is_file():
        LOGGER.error("Background image not found: %s", bg_path)
        return 1

    variants = _collect_variants(args)
    if not variants:
        LOGGER.error("Provide at least one of --title-en or --title-es.")
        return 1

    THUMBNAILS_DIR.mkdir(parents=True, exist_ok=True)
    SOCIAL_DIR.mkdir(parents=True, exist_ok=True)
    if not args.no_xcf:
        TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)

    config = {
        "background": str(bg_path),
        "width": 1920,
        "height": 1080,
        "social_height": 1002,
        "font_name": args.font,
        "font_size": args.font_size,
        "line_spacing": args.line_spacing,
        "outline_width": args.outline_width,
        "overlay_opacity": args.overlay_opacity,
        "blur_radius": args.blur_radius,
        "save_xcf": not args.no_xcf,
        "variants": variants,
    }

    gimp_cmd = _find_gimp_command()
    with tempfile.NamedTemporaryFile(
        mode="w",
        prefix=".sp_thumb_",
        suffix=".json",
        dir=REPO_ROOT,
        encoding="utf-8",
        delete=False,
    ) as tmp:
        json.dump(config, tmp)
        cfg_path = Path(tmp.name)

    try:
        cmd = _build_gimp_batch_cmd(gimp_cmd, cfg_path)
        env = {**os.environ, "SP_THUMB_CONFIG": str(cfg_path)}
        LOGGER.info("Running GIMP 3 to generate %d variant(s)...", len(variants))
        result = subprocess.run(  # noqa: S603
            cmd,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            LOGGER.error("GIMP exited with code %d", result.returncode)
            if result.stderr:
                LOGGER.error("stderr:\n%s", result.stderr.strip())
            return result.returncode
    finally:
        cfg_path.unlink(missing_ok=True)

    for item in variants:
        LOGGER.info("Generated [%s] WebP: %s", item["lang"], item["webp_path"])
        LOGGER.info("Generated [%s] Social JPG: %s", item["lang"], item["jpg_path"])
        if not args.no_xcf:
            LOGGER.info("Generated [%s] GIMP XCF: %s", item["lang"], item["xcf_path"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
