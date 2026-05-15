import os
import time

from core.logger import logger


def cleanup_temp_files(
    folder,
    max_age_hours=2
):

    current_time = time.time()

    for filename in os.listdir(folder):

        file_path = os.path.join(
            folder,
            filename
        )

        if os.path.isfile(file_path):

            file_age = (
                current_time -
                os.path.getmtime(file_path)
            )

            if (
                file_age >
                max_age_hours * 3600
            ):

                try:

                    os.remove(file_path)

                    logger.info(
                        f"Deleted temp file: "
                        f"{filename}"
                    )

                except Exception as e:

                    logger.error(
                        f"Cleanup failed: "
                        f"{str(e)}"
                    )