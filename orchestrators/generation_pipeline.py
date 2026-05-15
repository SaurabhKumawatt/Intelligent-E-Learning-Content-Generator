import asyncio
import time

from chains.notes_chain import NotesChain
from chains.quiz_chain import QuizChain

from chains.flashcard_chain import (
    FlashcardChain
)

from chains.eli5_chain import (
    Eli5Chain
)

from chains.reading_chain import (
    ReadingChain
)

from services.web_search_service import (
    WebSearchService
)

from core.logger import logger


class GenerationPipeline:

    def __init__(self):

        # ---------------- WEB SEARCH ----------------

        self.web_search_service = (
            WebSearchService()
        )

        # ---------------- CHAINS ----------------

        self.notes_chain = NotesChain()

        self.quiz_chain = QuizChain()

        self.flashcard_chain = (
            FlashcardChain()
        )

        self.eli5_chain = Eli5Chain()

        self.reading_chain = (
            ReadingChain()
        )

        # ---------------- CONCURRENCY ----------------

        self.semaphore = asyncio.Semaphore(2)

    async def run_with_limit(
        self,
        coroutine,
        task_name
    ):

        async with self.semaphore:

            logger.info(
                f"Starting task: "
                f"{task_name}"
            )

            start_time = time.time()

            try:

                result = await coroutine

                execution_time = round(
                    time.time() - start_time,
                    2
                )

                logger.info(
                    f"{task_name} completed "
                    f"in {execution_time}s"
                )

                return result

            except Exception as e:

                logger.error(
                    f"{task_name} failed: "
                    f"{str(e)}"
                )

                return e

    async def generate_all(
        self,
        topic: str,
        difficulty: str,
        language: str
    ):

        pipeline_start = time.time()

        logger.info(
            "Starting generation pipeline"
        )

        # -----------------------------------
        # FETCH WEB CONTEXT
        # -----------------------------------

        logger.info(
            "Fetching web context"
        )

        web_context = (
            await self.web_search_service.get_context(
                topic
            )
        )

        logger.info(
            f"Web context length: "
            f"{len(web_context)}"
        )

        # -----------------------------------
        # TASKS
        # -----------------------------------

        tasks = [

            self.run_with_limit(

                self.notes_chain.generate(
                    topic,
                    difficulty,
                    web_context,
                    language
                ),

                "Notes Generation"
            ),

            self.run_with_limit(

                self.quiz_chain.generate(
                    topic,
                    difficulty,
                    web_context,
                    language
                ),

                "Quiz Generation"
            ),

            self.run_with_limit(

                self.flashcard_chain.generate(
                    topic,
                    difficulty,
                    web_context,
                    language
                ),

                "Flashcard Generation"
            ),

            self.run_with_limit(

                self.eli5_chain.generate(
                    topic,
                    difficulty,
                    web_context,
                    language
                ),

                "ELI5 Generation"
            ),

            self.run_with_limit(

                self.reading_chain.generate(
                    topic,
                    difficulty,
                    web_context,
                    language
                ),

                "Further Reading Generation"
            )
        ]

        logger.info(
            "Starting parallel generation"
        )

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True
        )

        total_time = round(
            time.time() - pipeline_start,
            2
        )

        # -----------------------------------
        # OBSERVABILITY
        # -----------------------------------

        logger.info(
            f"All pipelines completed "
            f"in {total_time}s"
        )

        logger.info(
            f"Notes Result Type: "
            f"{type(results[0])}"
        )

        logger.info(
            f"Quiz Result Type: "
            f"{type(results[1])}"
        )

        logger.info(
            f"Flashcard Result Type: "
            f"{type(results[2])}"
        )

        logger.info(
            f"ELI5 Result Type: "
            f"{type(results[3])}"
        )

        logger.info(
            f"Further Reading Result Type: "
            f"{type(results[4])}"
        )

        success_count = sum(
            not isinstance(r, Exception)
            for r in results
        )

        logger.info(
            f"Successful Modules: "
            f"{success_count}/5"
        )

        logger.info(
            f"""
            ===== PIPELINE SUMMARY =====

            Topic: {topic}

            Difficulty: {difficulty}

            Web Context Length:
            {len(web_context)}

            Total Execution Time:
            {total_time}s

            Successful Modules:
            {success_count}/5

            ============================
            """
        )

        # -----------------------------------
        # RESPONSE
        # -----------------------------------

        return {

            "notes": results[0],

            "quiz": results[1],

            "flashcards": results[2],

            "eli5": results[3],

            "reading": results[4],

            "web_context": web_context,

            "metadata": {

                "total_time": total_time,

                "successful_modules": (
                    success_count
                ),

                "failed_modules": (
                    5 - success_count
                )
            }
        }