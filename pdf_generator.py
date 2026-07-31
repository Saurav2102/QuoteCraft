from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf(quotation):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b><font size=22>QuoteCraft</font></b>", styles["Title"])
    )

    elements.append(
        Paragraph("Professional Project Proposal", styles["Heading2"])
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"<b>Client:</b> {quotation['client']}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Project:</b> {quotation['project']}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Timeline:</b> {quotation['timeline']} Days",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"<b>Complexity:</b> {quotation['complexity']}",
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 20))

    table_data = [["Description", "Cost"]]

    for item in quotation["breakdown"]:

        table_data.append(
            [
                item["name"],
                f"₹{item['cost']:,}"
            ]
        )

    table_data.append(
        ["GST", f"₹{quotation['gst']:,}"]
    )

    table_data.append(
        ["TOTAL", f"₹{quotation['total']:,}"]
    )

    table = Table(table_data)

    table.setStyle(

        TableStyle(

            [

                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563EB")),

                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

                ("GRID", (0, 0), (-1, -1), 1, colors.grey),

                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

                ("BACKGROUND", (0, 1), (-1, -2), colors.whitesmoke),

                ("BACKGROUND", (0, -1), (-1, -1), colors.HexColor("#DBEAFE")),

                ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),

                ("BOTTOMPADDING", (0, 0), (-1, 0), 12),

                ("TOPPADDING", (0, 0), (-1, -1), 10),

            ]

        )

    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "<b>Recommended Technology Stack</b>",
            styles["Heading2"]
        )
    )

    stack = quotation["stack"]

    elements.append(
        Paragraph(
            f"Frontend: {stack['frontend']}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Backend: {stack['backend']}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Database: {stack['database']}",
            styles["BodyText"]
        )
    )

    elements.append(
        Paragraph(
            f"Deployment: {stack['deployment']}",
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Thank you for choosing QuoteCraft.",
            styles["BodyText"]
        )
    )

    doc.build(elements)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf