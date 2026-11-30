"""Export the assembled deck to PDF using the local renderer.

Keynote cannot be driven on this machine - the deck uses Calibri, Consolas
and Segoe UI, which are not installed here, so opening it raises a font
replacement panel that blocks AppleScript. This renders the slides directly
instead. The result is a raster PDF backup: the text is not selectable, and
fonts that are missing here are drawn with Arial.

Usage:  python3 slides/make_pdf.py <deck.pptx> <out.pdf>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_preview as rp

deck = sys.argv[1]
out = sys.argv[2]
tmp = out + ".pages"

rp.DPI = 200                      # raster resolution for the PDF
paths = rp.render(deck, tmp)

from PIL import Image
imgs = [Image.open(p).convert("RGB") for p in paths]
imgs[0].save(out, "PDF", resolution=200.0, save_all=True, append_images=imgs[1:])
for p in paths:
    os.remove(p)
os.rmdir(tmp)
print("wrote %s  %d bytes  %d pages" % (out, os.path.getsize(out), len(imgs)))
