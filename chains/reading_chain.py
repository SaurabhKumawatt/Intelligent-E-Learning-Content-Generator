from services.groq_service import (
    GroqService
)

from utils.parser import (
    extract_json
)

from models.reading_model import (
    FurtherReadingResponse
)

from core.logger import logger


class ReadingChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.1-8b-instant"
        )

        with open(
            "prompts/reading_prompt.txt",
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
            ===== READING CHAIN =====

            Topic:
            {topic}

            Difficulty:
            {difficulty}

            Language:
            {language}

            Web Context Length:
            {len(web_context)}

            =========================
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
            f"Reading Prompt Length: "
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
            f"Reading Response Length: "
            f"{len(response)}"
        )

        logger.info(
            f"""
            ===== READING RAW RESPONSE =====

            {response[:1000]}

            ================================
            """
        )

        # -----------------------------------
        # PARSE JSON
        # -----------------------------------

        try:

            parsed = extract_json(
                response
            )

        except Exception as e:

            logger.error(
                f"""
                Reading JSON Parsing Failed

                Error:
                {str(e)}

                Raw Response Preview:
                {response[:500]}
                """
            )

            raise Exception(
                "Further reading parsing failed."
            )

        # -----------------------------------
        # VALIDATE STRUCTURE
        # -----------------------------------

        parsed.setdefault(
            "topics",
            []
        )

        cleaned_topics = []

        for item in parsed.get(
            "topics",
            []
        )[:10]:

            try:

                cleaned_topics.append(
                    str(item)[:150]
                )

            except Exception:

                continue

        parsed["topics"] = (
            cleaned_topics
        )

        validated = (
            FurtherReadingResponse(
                **parsed
            )
        )

        logger.info(
            f"""
            ===== FURTHER READING GENERATED =====

            Total Topics:
            {len(validated.topics)}

            Language:
            {language}

            =====================================
            """
        )

        return validated