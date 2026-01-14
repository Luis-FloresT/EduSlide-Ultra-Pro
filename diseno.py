from pptx.util import Pt, Inches
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def embellecer_presentacion(prs, bg_rgb, txt_rgb, fuente_nombre):
    """Aplica jerarquía visual y branding institucional."""
    for slide in prs.slides:
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = RGBColor(*bg_rgb)
        
        # Barra decorativa inferior
        line = slide.shapes.add_shape(1, 0, Inches(7.2), Inches(10), Inches(0.1))
        line.fill.solid()
        line.fill.fore_color.rgb = RGBColor(200, 200, 200)

        for shape in slide.shapes:
            if not shape.has_text_frame: continue
            if "Title" in shape.name or shape == slide.shapes.title:
                for paragraph in shape.text_frame.paragraphs:
                    paragraph.alignment = PP_ALIGN.CENTER
                    for run in paragraph.runs:
                        run.font.size, run.font.bold = Pt(36), True
                        run.font.color.rgb, run.font.name = RGBColor(*txt_rgb), fuente_nombre
            else:
                for paragraph in shape.text_frame.paragraphs:
                    paragraph.alignment = PP_ALIGN.LEFT
                    for run in paragraph.runs:
                        run.font.size, run.font.color.rgb = Pt(18), RGBColor(*txt_rgb)
                        run.font.name = fuente_nombre