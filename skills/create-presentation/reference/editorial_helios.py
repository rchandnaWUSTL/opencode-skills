"""Helios-inspired editorial slide primitives.

Uses the HDS Carbon g100 neutral values and the Terraform product purple as a
presentation accent; this is a slide adaptation, not an official HDS template.
Uses the bundled, unmodified HashiCorp on-dark logo by default; no network or
external fonts are required. See the skill for layout and accessibility guidance.
Requires python-pptx and Pillow.
"""
from pathlib import Path
from helios_kit import Deck, rgb
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

BG = '161616'       # HDS Carbon g100 page
PANEL = '262626'    # HDS Carbon g100 primary surface
PANEL_ALT = '393939'
WHITE = 'F4F4F4'    # HDS Carbon g100 strong foreground
TEXT = 'E0E0E0'
PURPLE = 'BE95FF'   # HDS Carbon g100 highlight foreground
PURPLE_DEEP = '7B42BC'  # Terraform brand color
GREEN = 'A7F0BA'
INK = '161616'

class EditorialDeck(Deck):
    """Editable primitives for short, readable slide narratives."""
    def __init__(self, banner=None, logo=None, mark=False, embed_notes=False):
        if logo is None:
            logo = str(Path(__file__).parent / 'assets' / 'hashicorp-primary-white.png')
        super().__init__(banner, logo=logo, mark=mark, embed_notes=embed_notes)

    def new(self, background=BG):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = rgb(background)
        if self.banner:
            self.text(slide, self.banner, .75, .27, 8, .30, 13, PURPLE, bold=True)
        if self.logo and Path(self.logo).is_file():
            slide.shapes.add_picture(self.logo, Inches(11.04), Inches(.18), height=Inches(.40))
        return slide

    def text(self, slide, content, x, y, w, h, size=26, color=WHITE,
             bold=False, font='Arial'):
        shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        frame = shape.text_frame
        frame.clear()
        frame.word_wrap = True
        frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
        frame.vertical_anchor = MSO_ANCHOR.TOP
        for i, line in enumerate(content.split('\n')):
            paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
            paragraph.space_before = paragraph.space_after = Pt(0)
            run = paragraph.add_run()
            run.text, run.font.name, run.font.size = line, font, Pt(size)
            run.font.bold = bold
            run.font.color.rgb = rgb(color)
        return shape

    def box(self, slide, x, y, w, h, fill=PANEL, border=None):
        return self.rect(slide, x, y, w, h, fill=fill, line=border, lw=1)

    def arrow(self, slide, x, y, color=PURPLE):
        return self.shape(slide, MSO_SHAPE.RIGHT_ARROW, x, y, .43, .30, fill=color)
