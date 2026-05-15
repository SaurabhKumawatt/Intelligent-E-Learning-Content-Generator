import zipfile
import uuid

from core.config import settings
from core.logger import logger


class ExportService:

    def create_zip_package(
        self,
        files
    ):

        zip_name = (
            f"{uuid.uuid4()}.zip"
        )

        zip_path = (
            settings.OUTPUT_DIR /
            zip_name
        )

        logger.info(
            "Creating ZIP package"
        )

        with zipfile.ZipFile(
            zip_path,
            "w"
        ) as zipf:

            for file_path in files:

                if file_path.exists():

                    zipf.write(
                        file_path,
                        arcname=file_path.name
                    )

        logger.info(
            "ZIP package created"
        )


        zip_size = round(
            zip_path.stat().st_size /
            (1024 * 1024),
            2
        )

        logger.info(
            f"""
            ===== EXPORT METRICS =====

            ZIP Size: {zip_size} MB
            Files Exported: {len(files)}

            ==========================
            """
        )

        return zip_path