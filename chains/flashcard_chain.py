from services.groq_service import (
    GroqService
)

from utils.parser import (
    extract_json
)

from models.flashcard_model import (
    FlashcardResponse
)

from validators.output_validator import (
    OutputValidator
)

from core.logger import logger


class FlashcardChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.1-8b-instant"
        )

        with open(
            "prompts/flashcard_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            self.prompt_template = (
                file.read()
            )

    async def generate(
        self,
        topic: str,
        difficulty: str,
        web_context: str,
        language: str
    ):

        logger.info(
            f"""
            ===== FLASHCARD CHAIN =====

            Topic:
            {topic}

            Difficulty:
            {difficulty}

            Language:
            {language}

            Web Context Length:
            {len(web_context)}

            ===========================
            """
        )

        # -----------------------------------
        # OPTIMIZATION
        # -----------------------------------

        web_context = web_context[:1200]

        # -----------------------------------
        # PROMPT
        # -----------------------------------

        prompt = self.prompt_template.format(
            topic=topic,
            difficulty=difficulty,
            web_context=web_context,
            language=language
        )

        logger.info(
            f"Flashcard Prompt Length: "
            f"{len(prompt)}"
        )

        # -----------------------------------
        # GENERATE RESPONSE
        # -----------------------------------

        response = (
            await self.groq_service.generate(
                prompt
            )
        )

        logger.info(
            f"Flashcard Response Length: "
            f"{len(response)}"
        )

        # -----------------------------------
        # PARSE JSON
        # -----------------------------------

        parsed = extract_json(
            response
        )

        logger.info(
            "Flashcard JSON extracted"
        )

        # -----------------------------------
        # VALIDATE RESPONSE
        # -----------------------------------

        validated = FlashcardResponse(
            **parsed
        )

        validated = (
            OutputValidator.validate_flashcards(
                validated
            )
        )

        logger.info(
            f"""
            ===== FLASHCARDS GENERATED =====

            Total Flashcards:
            {len(validated.flashcards)}

            Language:
            {language}

            =================================
            """
        )

        return validated