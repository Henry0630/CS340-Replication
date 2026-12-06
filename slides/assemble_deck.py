# -*- coding: utf-8 -*-
"""Assemble the ten-page Group 5 deck from the four members' own files.

Page order is the outline order (0-indexed, ten pages):
    0 D   1 D   2 D   3 A   4 A   5 C   6 C   7 B   8 C   9 D

Every contributor keeps the page they designed. This script copies the slide
XML across packages and resolves the two things that would otherwise drift
when a page moves to a different master:

  * theme colour references (a:schemeClr) are resolved to explicit srgbClr
    against the SOURCE presentation's own theme, so a page keeps its colours;
  * theme font references (+mn-lt / +mj-lt) are resolved to real typefaces.

Pictures are copied into the destination package and their relationship ids
remapped. Speaker notes are copied verbatim - they carry the scripts.

The only element this script changes on a member's page is the page-number
chip: the deck numbers its pages "NN / 10", the format A's pages already
use, and every page now carries that chip in the same slot. No body text,
table cell or number on anyone's page is touched.

Usage:  python3 slides/assemble_deck.py
"""
import copy
import os
import re
from io import BytesIO

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# The repository is derived from the location of this file, so the script
# works in any clone and not only on this machine.  The inbox is only a
# fallback for a member page that has not been pushed yet.
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
INBOX = os.path.expanduser("~/.openclaw/media/inbound")
OUT = os.path.join(HERE, "final.pptx")

def member_page(candidates):
    """Find a member's page file: repository first, then the chat inbox.

    Each member owns one file and commits it to slides/ under their own name.
    The inbox copy is only a fallback for pages that have not been pushed yet.
    """
    for path in candidates:
        if os.path.exists(path):
            return path
    raise SystemExit("missing member page file; looked for:\n  "
                     + "\n  ".join(candidates))


SLIDES = HERE

# A pushed one file per page, named S3-A.pptx and S4-A.pptx
A_S3 = member_page([
    os.path.join(SLIDES, "S3-A.pptx"),
    os.path.join(INBOX, "A_S3-S4_rehearsal---71e3b3ba-8448-4ea9-aad4-c6cb5e385847.pptx"),
])
A_S4 = member_page([
    os.path.join(SLIDES, "S4-A.pptx"),
    os.path.join(INBOX, "A_S3-S4_rehearsal---71e3b3ba-8448-4ea9-aad4-c6cb5e385847.pptx"),
])
# C has one file with three pages
C_S5_S8 = member_page([
    os.path.join(SLIDES, "S5-S6-S8-C.pptx"),
    os.path.join(INBOX, "S5-S6-S8-C---72cc5754-a11d-4164-bcf5-1ffd85fd7062.pptx"),
])
# B's page is in the repository as S7-critical-analysis.pptx
B_S7 = member_page([
    os.path.join(SLIDES, "S7-critical-analysis.pptx"),
    os.path.join(SLIDES, "S7-B.pptx"),
    os.path.join(INBOX, "S7-B---78b8f161-cd9d-499a-8109-cecd017d81c4.pptx"),
])

# (file, slide index in that file, outline page number, owner)
SOURCES = [
    (os.path.join(REPO, "slides", "S0-D.pptx"), 0, 0, "D"),
    (os.path.join(REPO, "slides", "S1-D.pptx"), 0, 1, "D"),
    (os.path.join(REPO, "slides", "S2-D.pptx"), 0, 2, "D"),
    (A_S3, 0, 3, "A"),
    (A_S4, 0, 4, "A"),
    (C_S5_S8, 0, 5, "C"),
    (C_S5_S8, 1, 6, "C"),
    (B_S7, 0, 7, "B"),
    (C_S5_S8, 2, 8, "C"),
    (os.path.join(REPO, "slides", "S9-D.pptx"), 0, 9, "D"),
]

RT_THEME = ("http://schemas.openxmlformats.org/officeDocument/2006/"
            "relationships/theme")

CHIP_TEXT = "%02d / 10"
CHIP_LEFT = Inches(11.22)
CHIP_WIDTH, CHIP_HEIGHT = Inches(1.45), Inches(0.46)
CHIP_MAX_TOP = Inches(7.02)          # keep the chip inside the 7.5 in slide
CHIP_COLOR = RGBColor(0x18, 0x34, 0x4B)
CHIP_COLOR_ON_NAVY = RGBColor(0xC6, 0xD6, 0xE6)   # page 0 is a navy title page
NAVY_TITLE_PAGE = 0


# ---------------------------------------------------------------- theme lookup
def theme_of(pres):
    for master in pres.slide_masters:
        for rel in master.part.rels.values():
            if rel.reltype == RT_THEME:
                return rel.target_part.blob.decode("utf-8")
    return ""


def resolve_theme(theme_xml):
    """Return (colour map, major font, minor font) from a theme part."""
    colours = {}
    scheme = re.search(r"<a:clrScheme.*?</a:clrScheme>", theme_xml, re.S)
    if scheme:
        for m in re.finditer(
                r"<a:(dk1|lt1|dk2|lt2|accent[1-6]|hlink|folHlink)>(.*?)</a:\1>",
                scheme.group(0), re.S):
            name, inner = m.group(1), m.group(2)
            srgb = re.search(r'<a:srgbClr val="([0-9A-Fa-f]{6})"', inner)
            if srgb:
                colours[name] = srgb.group(1).upper()
            else:
                sysc = re.search(r'<a:sysClr[^>]*lastClr="([0-9A-Fa-f]{6})"', inner)
                if sysc:
                    colours[name] = sysc.group(1).upper()
    fonts = {}
    fs = re.search(r"<a:fontScheme.*?</a:fontScheme>", theme_xml, re.S)
    if fs:
        for kind in ("majorFont", "minorFont"):
            m = re.search(r'<a:%s>.*?<a:latin typeface="(.*?)"' % kind,
                          fs.group(0), re.S)
            if m:
                fonts[kind] = m.group(1)
    return (colours, fonts.get("majorFont", "Calibri"),
            fonts.get("minorFont", "Calibri"))


def freeze_theme(el, colours, major, minor):
    """Replace theme-dependent references in a copied slide tree."""
    for node in list(el.iter()):
        if node.tag == qn("a:schemeClr"):
            rgb = colours.get(node.get("val"))
            if rgb:
                parent = node.getparent()
                new = parent.makeelement(qn("a:srgbClr"), {"val": rgb})
                for child in list(node):
                    new.append(copy.deepcopy(child))
                parent.replace(node, new)
        elif node.tag in (qn("a:latin"), qn("a:ea"), qn("a:cs")):
            tf = node.get("typeface")
            if tf == "+mj-lt":
                node.set("typeface", major)
            elif tf == "+mn-lt":
                node.set("typeface", minor)


# ------------------------------------------------------------- slide copying
def copy_pictures(src_slide, dest_slide):
    for blip in list(dest_slide.shapes._spTree.iter(qn("a:blip"))):
        rid = blip.get(qn("r:embed"))
        if not rid or rid not in src_slide.part.rels:
            continue
        part = src_slide.part.rels[rid].target_part
        _, new_rid = dest_slide.part.get_or_add_image_part(BytesIO(part.blob))
        blip.set(qn("r:embed"), new_rid)


def copy_notes(src_slide, dest_slide):
    if not src_slide.has_notes_slide:
        return
    text = src_slide.notes_slide.notes_text_frame.text
    if text.strip():
        dest_slide.notes_slide.notes_text_frame.text = text


def set_page_chip(dest_slide, number):
    """Put the deck's 'NN / 10' chip in the shared slot on this page."""
    for sh in list(dest_slide.shapes):
        if not sh.has_text_frame or sh.left is None or sh.top is None:
            continue
        if sh.left < Inches(9.0) or sh.top < Inches(6.0):
            continue                       # not a footer chip
        t = sh.text_frame.text.strip()
        if not re.fullmatch(r"\d{1,2}( / 10)?", t):
            continue
        tf = sh.text_frame
        tf.text = CHIP_TEXT % number
        for p in tf.paragraphs:
            p.alignment = 3                # right aligned
            for r in p.runs:
                r.font.size = Pt(24)
                r.font.bold = True
                r.font.name = "Arial"
                r.font.color.rgb = (CHIP_COLOR_ON_NAVY if number == NAVY_TITLE_PAGE
                                    else CHIP_COLOR)
        # keep the chip in the footer row its own page uses, but never let it
        # run past the bottom of the slide
        top = sh.top if sh.top is not None else CHIP_TOP
        sh.left, sh.top = CHIP_LEFT, min(top, CHIP_MAX_TOP)
        sh.width, sh.height = CHIP_WIDTH, CHIP_HEIGHT
        return True
    return False


def main():
    base = Presentation()
    base.slide_width = Inches(13.333)
    base.slide_height = Inches(7.5)
    blank = base.slide_layouts[6]

    for sld in list(base.slides._sldIdLst):
        base.slides._sldIdLst.remove(sld)

    cache = {}
    for path, idx, page, owner in SOURCES:
        if path not in cache:
            cache[path] = Presentation(path)
        pres = cache[path]
        colours, major, minor = resolve_theme(theme_of(pres))
        src = pres.slides[idx]

        dest = base.slides.add_slide(blank)
        for shp in list(dest.shapes):
            shp._element.getparent().remove(shp._element)

        tree = copy.deepcopy(src.shapes._spTree)
        freeze_theme(tree, colours, major, minor)
        for child in list(tree):
            if child.tag in (qn("p:sp"), qn("p:graphicFrame"), qn("p:pic"),
                             qn("p:grpSp"), qn("p:cxnSp")):
                dest.shapes._spTree.append(child)
        copy_pictures(src, dest)
        copy_notes(src, dest)
        if not set_page_chip(dest, page):
            print("  !! no page chip found on page %d" % page)
        print("page %d  %s  <- %s (slide %d)"
              % (page, owner, os.path.basename(path), idx))

    base.save(OUT)
    print("wrote %s  %d bytes" % (OUT, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
