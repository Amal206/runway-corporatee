# utils/pdf_generator.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.pdfgen import canvas

def generate_pdf(data, selected_profiles, include_rela2=True, include_memento=True):
    """Génère un PDF avec mise en page améliorée"""
    
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    styles = getSampleStyleSheet()
    story = []
    
    # Titre
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1E3A8A'),
        spaceAfter=12
    )
    story.append(Paragraph(f"{data['meta']['name']}", title_style))
    story.append(Paragraph(data['meta']['subtitle'], styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Contenu selon sélection
    if include_rela2:
        story.append(Paragraph("Protocole RELA²", styles['Heading2']))
        for step in data['rela2']:
            story.append(Paragraph(f"{step['step']} — {step['title']}", styles['Heading3']))
            story.append(Paragraph(f"But : {step['goal']}", styles['Normal']))
            story.append(Paragraph("Phrases-types :", styles['Normal']))
            for phrase in step['phrases']:
                story.append(Paragraph(f"• {phrase}", styles['Normal']))
            story.append(Spacer(1, 6))
    
    # Construction du document
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()