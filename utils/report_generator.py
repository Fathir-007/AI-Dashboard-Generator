from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(summary, insights, output_path="AI_Dashboard_Report.pdf"):

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(output_path)

    elements = []

    elements.append(
        Paragraph("<b>AI Dashboard Generator Report</b>", styles["Title"])
    )

    elements.append(
        Paragraph("<br/><b>Dataset Summary</b>", styles["Heading2"])
    )

    for key, value in summary.items():

        elements.append(
            Paragraph(f"{key} : {value}", styles["BodyText"])
        )

    elements.append(
        Paragraph("<br/><b>AI Insights</b>", styles["Heading2"])
    )

    for insight in insights:

        elements.append(
            Paragraph(f"• {insight}", styles["BodyText"])
        )

    doc.build(elements)

    return output_path