from services.groq_service import (
    GroqService
)

from utils.parser import (
    extract_json
)

from models.quiz_model import (
    QuizResponse
)

from validators.output_validator import (
    OutputValidator
)

from core.logger import logger


class QuizChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.1-8b-instant"
        )

        with open(
            "prompts/quiz_prompt.txt",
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
            ===== QUIZ CHAIN =====

            Topic:
            {topic}

            Difficulty:
            {difficulty}

            Language:
            {language}

            Web Context Length:
            {len(web_context)}

            ======================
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
            f"Quiz Prompt Length: "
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
            f"Quiz Response Length: "
            f"{len(response)}"
        )

        # -----------------------------------
        # JSON EXTRACTION
        # -----------------------------------

        try:

            parsed = extract_json(
                response
            )

        except Exception as e:

            logger.warning(
                f"""
                Initial JSON parsing failed.

                Error:
                {str(e)}

                Attempting fallback repair.
                """
            )

            try:

                fixed_response = (
                    "{"
                    + response
                    + "}"
                )

                parsed = extract_json(
                    fixed_response
                )

            except Exception as repair_error:

                logger.error(
                    f"""
                    Quiz JSON Repair Failed

                    Error:
                    {str(repair_error)}

                    Raw Response Preview:
                    {response[:500]}
                    """
                )

                raise Exception(
                    "Quiz parsing failed."
                )

        logger.info(
            "Quiz JSON extracted"
        )

        # -----------------------------------
        # VALIDATE RESPONSE
        # -----------------------------------

        validated = QuizResponse(
            **parsed
        )

        validated = (
            OutputValidator.validate_quiz(
                validated
            )
        )

        logger.info(
            f"""
            ===== QUIZ GENERATED =====

            Total Questions:
            {len(validated.questions)}

            Language:
            {language}

            ==========================
            """
        )

        return validated