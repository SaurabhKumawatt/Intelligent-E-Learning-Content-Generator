import asyncio
import edge_tts
import hashlib

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential
)

from core.logger import logger
from core.config import settings


class TTSService:

    def __init__(self):

        self.output_dir = (
            settings.OUTPUT_DIR / "audio"
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(
            multiplier=2,
            min=2,
            max=10
        )
    )
    async def generate_audio(
        self,
        text: str,
        language: str = "English"
    ):

        # -----------------------------------
        # VALIDATION
        # -----------------------------------

        if not text.strip():

            raise ValueError(
                "Empty TTS input"
            )

        # -----------------------------------
        # CLEAN LARGE INPUT
        # -----------------------------------

        text = text.strip()

        # prevent huge TTS payloads
        text = text[:1800]

        logger.info(
            "Generating new audio"
        )

        logger.info(
            f"TTS Language: {language}"
        )

        logger.info(
            f"TTS Input Length: {len(text)}"
        )

        logger.info(
            f"TTS Script Preview: "
            f"{text[:300]}"
        )

        # -----------------------------------
        # VOICE SELECTION
        # -----------------------------------

        if language == "Hinglish":

            voice = "hi-IN-SwaraNeural"

        else:

            voice = "en-US-AriaNeural"

        logger.info(
            f"Selected Voice: {voice}"
        )

        # -----------------------------------
        # HASH CACHE
        # -----------------------------------

        cache_key = (
            f"{text}_{language}"
        )

        text_hash = hashlib.md5(
            cache_key.encode()
        ).hexdigest()

        output_path = (
            self.output_dir /
            f"{text_hash}.mp3"
        )

        # -----------------------------------
        # CACHE HIT
        # -----------------------------------

        if output_path.exists():

            logger.info(
                "Audio cache hit"
            )

            return output_path

        # -----------------------------------
        # TTS GENERATION
        # -----------------------------------

        try:

            communicate = (
                edge_tts.Communicate(
                    text=text,
                    voice=voice
                )
            )

            await communicate.save(
                str(output_path)
            )

        except Exception as e:

            logger.error(
                f"TTS Generation Failed: "
                f"{str(e)}"
            )

            raise Exception(
                f"TTS Error: {str(e)}"
            )

        # -----------------------------------
        # VALIDATION
        # -----------------------------------

        if (
            not output_path.exists()
            or
            output_path.stat().st_size == 0
        ):

            raise Exception(
                "No audio was received."
            )

        logger.info(
            "Audio generation successful"
        )

        logger.info(
            f"Generated Audio File: "
            f"{output_path.name}"
        )

        # -----------------------------------
        # THROTTLING PROTECTION
        # -----------------------------------

        await asyncio.sleep(1)

        return output_path