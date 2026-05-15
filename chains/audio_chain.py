from services.groq_service import (
    GroqService
)

from core.logger import logger


class AudioChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.1-8b-instant"
        )

        with open(
            "prompts/audio_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            self.prompt_template = (
                file.read()
            )

    async def generate(
        self,
        topic: str,
        notes: str,
        web_context: str,
        language: str
    ):

        logger.info(
            f"""
            ===== AUDIO CHAIN =====

            Topic:
            {topic}

            Language:
            {language}

            Notes Length:
            {len(notes)}

            Web Context Length:
            {len(web_context)}

            =======================
            """
        )

        # -----------------------------------
        # OPTIMIZATION
        # -----------------------------------

        notes = notes[:2500]

        web_context = web_context[:1200]

        # -----------------------------------
        # PROMPT
        # -----------------------------------

        prompt = self.prompt_template.format(
            topic=topic,
            notes=notes,
            web_context=web_context,
            language=language
        )

        logger.info(
            f"Audio Prompt Length: "
            f"{len(prompt)}"
        )

        # -----------------------------------
        # GENERATE
        # -----------------------------------

        response = (
            await self.groq_service.generate(
                prompt
            )
        )

        # -----------------------------------
        # CLEAN RESPONSE
        # -----------------------------------

        cleaned_response = (
            response
            .replace("*", "")
            .replace("#", "")
            .replace("•", "")
            .strip()
        )

        logger.info(
            f"""
            ===== AUDIO SCRIPT GENERATED =====

            Script Length:
            {len(cleaned_response)}

            Preview:
            {cleaned_response[:300]}

            ==================================
            """
        )

        return cleaned_response