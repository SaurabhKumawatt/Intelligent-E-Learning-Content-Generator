import shutil
import os

from core.config import settings


def run_healthcheck():

    results = {

        "ffmpeg": False,

        "temp_dir": False,

        "output_dir": False,

        "groq_key": False
    }

    # ffmpeg
    if shutil.which("ffmpeg"):

        results["ffmpeg"] = True

    # temp dir
    if os.path.exists(
        settings.TEMP_DIR
    ):

        results["temp_dir"] = True

    # output dir
    if os.path.exists(
        settings.OUTPUT_DIR
    ):

        results["output_dir"] = True

    # api key
    if settings.GROQ_API_KEY:

        results["groq_key"] = True

    return results