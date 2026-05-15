from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
import time

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.lib.pagesizes import letter

from core.config import settings
from core.logger import logger

import uuid


class PDFService:

    def generate_pdf(
        self,
        topic,
        notes,
        start_time = time.time()
    ):

        pdf_name = (
            f"{uuid.uuid4()}.pdf"
        )

        pdf_path = (
            settings.OUTPUT_DIR /
            pdf_name
        )

        logger.info(
            "Generating PDF"
        )

        doc = SimpleDocTemplate(
            str(pdf_path),
            pagesize=letter
        )

        styles = getSampleStyleSheet()

        story = []

        title = Paragraph(
            f"<b>{topic}</b>",
            styles["Title"]
        )

        story.append(title)

        story.append(
            Spacer(1, 20)
        )

        content = Paragraph(
            notes.replace("\n", "<br/>"),
            styles["BodyText"]
        )

        story.append(content)

        doc.build(story)

        logger.info(
            "PDF generated"
        )
        

        pdf_time = round(
            time.time() - start_time,
            2
        )

        pdf_size = round(
            pdf_path.stat().st_size /
            1024,
            2
        )

        logger.info(
            f"""
            ===== PDF METRICS =====

            PDF Generation Time: {pdf_time}s
            PDF Size: {pdf_size} KB

            =======================
            """
        )

        return pdf_path