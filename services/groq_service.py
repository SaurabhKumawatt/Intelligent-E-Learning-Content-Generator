import time

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)

from core.logger import logger
from core.exceptions import (
    LLMGenerationError
)

from core.llm_factory import LLMFactory


class GroqService:

    def __init__(
        self,
        model_name=None
    ):

        self.llm = LLMFactory.get_llm(
            model_name
        )

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(
            multiplier=2,
            min=4,
            max=20
        ),
        retry=retry_if_exception_type(
            LLMGenerationError
        ),
        reraise=True
    )
    async def generate(
        self,
        prompt: str
    ):

        start_time = time.time()

        try:

            logger.info(
                "Starting AI generation"
            )

            response = await self.llm.ainvoke(
                prompt
            )

            if not response:
                raise LLMGenerationError(
                    "Empty response object"
                )

            content = response.content.strip()

            if not content:
                raise LLMGenerationError(
                    "Empty AI content"
                )

            generation_time = round(
                time.time() - start_time,
                2
            )

            logger.info(
                f"AI generation completed "
                f"in {generation_time}s"
            )

            logger.info(
                f"Response length: "
                f"{len(content)} chars"
            )

            return content

        except Exception as e:

            logger.error(
                f"LLM generation failed: {str(e)}"
            )

            raise LLMGenerationError(
                str(e)
            )