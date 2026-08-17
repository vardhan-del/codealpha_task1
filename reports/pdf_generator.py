from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def generate_report_pdf(report):
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=50,
        rightMargin=50,
        topMargin=50,
        bottomMargin=50,
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Justify", alignment=TA_JUSTIFY))
    styles.add(ParagraphStyle(name="Heading", fontSize=18, leading=22, spaceAfter=14))
    styles.add(ParagraphStyle(name="Subheading", fontSize=14, leading=18, spaceAfter=10, textColor="#1f2937"))

    content = []
    content.append(Paragraph(report.title, styles["Heading"]))
    content.append(Paragraph(f"Student: {report.student_name}", styles["Normal"]))
    content.append(Paragraph(f"Roll Number: {report.roll_number}", styles["Normal"]))
    content.append(Paragraph(f"Topic: {report.get_topic_display}", styles["Normal"]))
    content.append(Paragraph(f"Word Count: {report.word_count()}", styles["Normal"]))
    content.append(Spacer(1, 18))

    content.append(Paragraph("Report", styles["Subheading"]))
    for paragraph in report.content.split("\n\n"):
        content.append(Paragraph(paragraph.strip().replace("\n", " "), styles["Justify"]))
        content.append(Spacer(1, 12))

    content.append(Spacer(1, 12))
    content.append(Paragraph("References", styles["Subheading"]))
    for line in report.references.split("\n"):
        if line.strip():
            content.append(Paragraph(line.strip(), styles["Normal"]))

    doc.build(content)
    pdf_value = buffer.getvalue()
    buffer.close()
    return pdf_value
