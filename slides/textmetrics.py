# -*- coding: utf-8 -*-
"""Text measurement with the real font files.

The layout checks must use the same fonts PowerPoint will use. Helvetica AFM
widths (the usual quick approximation) are narrower than Arial Bold, which
made every check pass while the rendered slide wrapped and overlapped.

This module measures with PIL and the actual Arial files on this machine.

Arial and Arial Bold are metric-compatible with the fonts PowerPoint uses on
Windows and macOS, so a line that fits here fits in the deck.
"""
import os

from PIL import ImageFont

FONT_DIR = "/System/Library/Fonts/Supplemental"
FILES = {
    (False): os.path.join(FONT_DIR, "Arial.ttf"),
    (True): os.path.join(FONT_DIR, "Arial Bold.ttf"),
}
SCALE = 8          # render at 8x the point size for sub-point accuracy
_cache = {}


def _font(pt, bold):
    key = (round(pt, 1), bool(bold))
    if key not in _cache:
        path = FILES[bool(bold)]
        _cache[key] = ImageFont.truetype(path, max(1, int(round(pt * SCALE))))
    return _cache[key]


def width_in(text, pt, bold=False):
    """Width of a single line of text, in inches."""
    if not text:
        return 0.0
    f = _font(pt, bold)
    pts = f.getlength(text) / float(SCALE)
    return pts / 72.0


def wrapped_lines(text, pt, box_w_in, bold=False):
    """Number of lines the text needs inside a box of the given width."""
    if not text:
        return 1
    lines = 0
    for hard in text.split("\n"):
        if not hard:
            lines += 1
            continue
        line, n = "", 1
        for word in hard.split(" "):
            trial = (line + " " + word).strip()
            if width_in(trial, pt, bold) <= box_w_in or not line:
                line = trial
            else:
                n += 1
                line = word
        lines += n
    return lines


def fits(text, pt, box_w_in, box_h_in, bold=False, line_h=1.22):
    """True when the text fits the box without wrapping past its height."""
    n = wrapped_lines(text, pt, box_w_in, bold)
    need = n * pt * line_h / 72.0
    return need <= box_h_in + 0.01, n, need
