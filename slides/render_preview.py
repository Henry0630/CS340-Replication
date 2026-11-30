# -*- coding: utf-8 -*-
"""Render a slide deck to PNG previews without PowerPoint, Keynote or LibreOffice.

This is a small renderer for the subset of PowerPoint that these decks use:
filled rectangles, text boxes with wrapping, tables and pictures. It reads
the .pptx through python-pptx and draws it with PIL using the real Arial
metrics, so the PNG shows the true layout - including whether a line wraps
or overflows.

Usage:  python3 slides/render_preview.py <deck.pptx> <outdir> [slide numbers]
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu

EMU = 914400.0
DPI = 110

FONT_DIR = "/System/Library/Fonts/Supplemental"
FONT_FILES = {
    ("Arial", False): os.path.join(FONT_DIR, "Arial.ttf"),
    ("Arial", True): os.path.join(FONT_DIR, "Arial Bold.ttf"),
}
_font_cache = {}


def get_font(name, bold, size_pt):
    key = (name, bool(bold), round(size_pt, 1))
    if key not in _font_cache:
        path = FONT_FILES.get((name, bool(bold))) or FONT_FILES[("Arial", bool(bold))]
        px = max(1, int(round(size_pt * DPI / 72.0)))
        _font_cache[key] = ImageFont.truetype(path, px)
    return _font_cache[key]


def px(emu):
    return int(round(emu / EMU * DPI))


def rgb_of(color_obj, default=None):
    try:
        if color_obj is not None and color_obj.type is not None:
            return tuple(color_obj.rgb)
    except Exception:
        pass
    return default


def wrap(text, font, max_px, draw):
    """Wrap into lines that fit max_px, honouring explicit newlines."""
    out = []
    for hard in text.split("\n"):
        if not hard:
            out.append("")
            continue
        line = ""
        for word in hard.split(" "):
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=font) <= max_px or not line:
                line = trial
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def draw_text_frame(draw, shape, x, y, w, h):
    tf = shape.text_frame
    ml = px(shape.text_frame.margin_left) if shape.text_frame.margin_left is not None else px(91440)
    mr = px(shape.text_frame.margin_right) if shape.text_frame.margin_right is not None else px(91440)
    mt = px(shape.text_frame.margin_top) if shape.text_frame.margin_top is not None else px(45720)
    inner_x, inner_w = x + ml, max(1, w - ml - mr)
    cur = y + mt

    for para in tf.paragraphs:
        runs = [r for r in para.runs if r.text]
        if not runs:
            cur += int(12 * DPI / 72.0)
            continue
        text = "".join(r.text for r in runs)
        size = max([r.font.size.pt for r in runs if r.font.size] or [18])
        bold = any(bool(r.font.bold) for r in runs)
        name = runs[0].font.name or "Arial"
        color = rgb_of(runs[0].font.color, (0, 0, 0))
        font = get_font(name, bold, size)
        line_h = int(round(size * 1.22 * DPI / 72.0))
        lines = wrap(text, font, inner_w, draw)
        align = para.alignment
        for line in lines:
            tw = draw.textlength(line, font=font)
            if align == PP_ALIGN.RIGHT:
                tx = inner_x + inner_w - tw
            elif align == PP_ALIGN.CENTER:
                tx = inner_x + (inner_w - tw) / 2.0
            else:
                tx = inner_x
            draw.text((tx, cur), line, font=font, fill=color)
            cur += line_h
        if para.space_after is not None:
            cur += int(round(para.space_after.pt * DPI / 72.0))

    return cur - y


def draw_table(draw, shape, x, y):
    tbl = shape.table
    col_w = [px(c.width) for c in tbl.columns]
    row_h = [px(r.height) for r in tbl.rows]
    # let rows grow when the text needs more lines
    cy = y
    for ri, row in enumerate(tbl.rows):
        need = row_h[ri]
        for ci, cell in enumerate(row.cells):
            fill = rgb_of(cell.fill.fore_color, None)
            if fill is not None and cell.fill.type == 1:
                draw.rectangle([x + sum(col_w[:ci]), cy,
                                x + sum(col_w[:ci + 1]), cy + need],
                               fill=fill)
            for para in cell.text_frame.paragraphs:
                runs = [r for r in para.runs if r.text]
                if not runs:
                    continue
                text = "".join(r.text for r in runs)
                size = max([r.font.size.pt for r in runs if r.font.size] or [18])
                bold = any(bool(r.font.bold) for r in runs)
                color = rgb_of(runs[0].font.color, (0, 0, 0))
                font = get_font(runs[0].font.name or "Arial", bold, size)
                lh = int(round(size * 1.22 * DPI / 72.0))
                ml = px(cell.margin_left)
                mt = px(cell.margin_top)
                lines = wrap(text, font, col_w[ci] - ml - px(cell.margin_right), draw)
                # vertical centre in the row
                block = len(lines) * lh
                ty = cy + max(px(cell.margin_top), (need - block) // 2)
                for line in lines:
                    tw = draw.textlength(line, font=font)
                    draw.text((x + sum(col_w[:ci]) + ml, ty), line, font=font, fill=color)
                    ty += lh
                need = max(need, block + px(cell.margin_top) + px(cell.margin_bottom))
        row_h[ri] = need
        cy += need
    # borders
    bx = x
    for ri, rh in enumerate(row_h):
        draw.line([bx, cy, bx, cy + rh], fill=(0xC9, 0xD3, 0xDE), width=1)
        cy += rh
    bx = x
    for cw in col_w:
        draw.line([bx, y, bx, y + sum(row_h)], fill=(0xC9, 0xD3, 0xDE), width=1)
        bx += cw
    draw.line([bx, y, bx, y + sum(row_h)], fill=(0xC9, 0xD3, 0xDE), width=1)


def render(deck_path, outdir, only=None):
    prs = Presentation(deck_path)
    W, H = px(prs.slide_width), px(prs.slide_height)
    os.makedirs(outdir, exist_ok=True)
    written = []

    for idx, slide in enumerate(prs.slides):
        if only and idx not in only:
            continue
        img = Image.new("RGB", (W, H), "white")
        draw = ImageDraw.Draw(img)
        for shape in slide.shapes:
            x, y = px(shape.left), px(shape.top)
            w, h = px(shape.width), px(shape.height)
            if shape.shape_type == 13:                      # picture
                try:
                    from io import BytesIO
                    im = Image.open(BytesIO(shape.image.blob)).convert("RGB")
                    im = im.resize((max(1, w), max(1, h)))
                    img.paste(im, (x, y))
                except Exception as exc:
                    draw.rectangle([x, y, x + w, y + h], outline=(200, 0, 0), width=2)
                    draw.text((x + 6, y + 6), "image: %s" % exc, fill=(200, 0, 0))
            elif shape.has_table:
                draw_table(draw, shape, x, y)
            elif shape.has_text_frame and shape.text_frame.text.strip():
                fill = None
                if shape.shape_type == 1 and shape.fill.type == 1:
                    fill = rgb_of(shape.fill.fore_color, None)
                if fill:
                    draw.rectangle([x, y, x + w, y + h], fill=fill)
                draw_text_frame(draw, shape, x, y, w, h)
            elif shape.shape_type == 1:
                fill = rgb_of(shape.fill.fore_color, None)
                if fill:
                    draw.rectangle([x, y, x + w, y + h], fill=fill)
        name = os.path.join(outdir, "slide-%02d.png" % idx)
        img.save(name)
        written.append(name)
        print("wrote %s" % name)
    return written


if __name__ == "__main__":
    deck = sys.argv[1]
    outdir = sys.argv[2]
    nums = set(int(a) for a in sys.argv[3:]) if len(sys.argv) > 3 else None
    render(deck, outdir, nums)
