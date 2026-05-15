from dotenv import load_dotenv

import os

from pathlib import Path


# -----------------------------------
# LOAD ENV
# -----------------------------------

load_dotenv()


# -----------------------------------
# BASE DIRECTORY
# -----------------------------------

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
    .parent
)


# -----------------------------------
# SETTINGS
# -----------------------------------

class Settings:

    # ---------------- API ----------------

    GROQ_API_KEY = os.getenv(
        "GROQ_API_KEY",
        ""
    )

    TAVILY_API_KEY = os.getenv(
        "TAVILY_API_KEY",
        ""
    )

    # ---------------- MODEL ----------------

    MODEL_NAME = os.getenv(
        "MODEL_NAME",
        "llama-3.1-8b-instant"
    )

    # ---------------- LOGGING ----------------

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    # ---------------- DIRECTORIES ----------------

    OUTPUT_DIR = BASE_DIR / "outputs"

    TEMP_DIR = BASE_DIR / "temp"

    CACHE_DIR = BASE_DIR / "cache"

    LOG_DIR = BASE_DIR / "logs"

    # ---------------- GENERATION ----------------

    MAX_RETRIES = int(
        os.getenv(
            "MAX_RETRIES",
            3
        )
    )

    REQUEST_TIMEOUT = int(
        os.getenv(
            "REQUEST_TIMEOUT",
            60
        )
    )

    # ---------------- VIDEO ----------------

    VIDEO_WIDTH = 1280

    VIDEO_HEIGHT = 720

    VIDEO_FPS = 24

    # ---------------- AUDIO ----------------

    AUDIO_VOICE = os.getenv(
        "AUDIO_VOICE",
        "en-US-AriaNeural"
    )

    # ---------------- CACHE ----------------

    ENABLE_CACHE = (
        os.getenv(
            "ENABLE_CACHE",
            "true"
        ).lower() == "true"
    )

    # ---------------- ENVIRONMENT ----------------

    ENVIRONMENT = os.getenv(
        "ENVIRONMENT",
        "development"
    )


# -----------------------------------
# INSTANCE
# -----------------------------------

settings = Settings()


# -----------------------------------
# CREATE REQUIRED DIRECTORIES
# -----------------------------------

required_dirs = [

    settings.OUTPUT_DIR,

    settings.TEMP_DIR,

    settings.CACHE_DIR,

    settings.LOG_DIR
]

for directory in required_dirs:

    directory.mkdir(
        parents=True,
        exist_ok=True
    )