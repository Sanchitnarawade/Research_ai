import os
from datetime import datetime

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


class PDFService:
    """
    Generates professional AI research report PDF
    """

    OUTPUT_DIR = "media/reports"

    # ---------------------------------------
    # MAIN FUNCTION
    # ---------------------------------------
    @staticmethod
    def generate_report(company_name, data, website, competitors):
        """
        Creates structured PDF report and returns file path
        """

        if not os.path.exists(PDFService.OUTPUT_DIR):
            os.makedirs(PDFService.OUTPUT_DIR)

        filename = f"{company_name}_{int(datetime.now().timestamp())}.pdf"
        filepath = os.path.join(PDFService.OUTPUT_DIR, filename)

        doc = SimpleDocTemplate(filepath)

        styles = getSampleStyleSheet()
        elements = []

        # -----------------------------
        # TITLE
        # -----------------------------
        title = Paragraph(f"<b>{company_name} - AI Research Report</b>", styles["Title"])
        elements.append(title)
        elements.append(Spacer(1, 12))

        # -----------------------------
        # BASIC INFO
        # -----------------------------
        elements.append(Paragraph("<b>Company Overview</b>", styles["Heading2"]))
        elements.append(Spacer(1, 6))

        overview = f"""
        Website: {website}<br/>
        Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
        """

        elements.append(Paragraph(overview, styles["Normal"]))
        elements.append(Spacer(1, 12))

        # -----------------------------
        # SUMMARY SECTION
        # -----------------------------
        elements.append(Paragraph("<b>AI Summary</b>", styles["Heading2"]))
        elements.append(Spacer(1, 6))

        summary = data.get("summary", "No summary available")
        elements.append(Paragraph(summary, styles["Normal"]))
        elements.append(Spacer(1, 12))

        # -----------------------------
        # PRODUCTS
        # -----------------------------
        elements.append(Paragraph("<b>Products</b>", styles["Heading2"]))
        elements.append(Spacer(1, 6))

        products = data.get("products", [])

        if products:
            for p in products:
                elements.append(Paragraph(f"• {p}", styles["Normal"]))
        else:
            elements.append(Paragraph("No product data found", styles["Normal"]))

        elements.append(Spacer(1, 12))

        # -----------------------------
        # PAIN POINTS
        # -----------------------------
        elements.append(Paragraph("<b>Pain Points</b>", styles["Heading2"]))
        elements.append(Spacer(1, 6))

        pain_points = data.get("pain_points", [])

        if pain_points:
            for p in pain_points:
                elements.append(Paragraph(f"• {p}", styles["Normal"]))
        else:
            elements.append(Paragraph("No pain points identified", styles["Normal"]))

        elements.append(Spacer(1, 12))

        # -----------------------------
        # COMPETITORS TABLE
        # -----------------------------
        elements.append(Paragraph("<b>Competitors</b>", styles["Heading2"]))
        elements.append(Spacer(1, 6))

        table_data = [["Name", "Website"]]

        for c in competitors:
            table_data.append([
                c.get("name", ""),
                c.get("website", "")
            ])

        table = Table(table_data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
            ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
        ]))

        elements.append(table)

        # -----------------------------
        # FINAL BUILD
        # -----------------------------
        doc.build(elements)

        return filepath