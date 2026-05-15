from services.groq_service import (
    GroqService
)

from utils.parser import (
    extract_json
)

from models.video_model import (
    VideoSlidesResponse
)

from core.logger import logger


class VideoChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.1-8b-instant"
        )

        with open(
            "prompts/video_prompt.txt",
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
            ===== VIDEO CHAIN =====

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

        notes = notes[:2200]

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
            f"Video Prompt Length: "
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
            f"Video Response Length: "
            f"{len(response)}"
        )

        logger.info(
            f"""
            ===== VIDEO RAW RESPONSE =====

            {response[:1500]}

            ==============================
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
                Video JSON Parsing Failed

                Error:
                {str(e)}

                Raw Response Preview:
                {response[:1000]}
                """
            )

            raise Exception(
                "Video slide parsing failed."
            )

        # -----------------------------------
        # VALIDATE SLIDES
        # -----------------------------------

        slides = parsed.get(
            "slides",
            []
        )

        if not slides:

            raise Exception(
                "No slides generated."
            )

        cleaned_slides = []

        for idx, slide in enumerate(
            slides
        ):

            try:

                slide.setdefault(
                    "title",
                    f"Slide {idx+1}"
                )

                slide.setdefault(
                    "bullet_points",
                    []
                )

                slide.setdefault(
                    "narration",
                    ""
                )

                slide.setdefault(
                    "visual_type",
                    "bullets"
                )

                slide.setdefault(
                    "image_keywords",
                    []
                )

                # -----------------------------------
                # CLEAN DATA
                # -----------------------------------

                slide["title"] = (
                    str(
                        slide["title"]
                    )[:120]
                )

                slide["narration"] = (
                    str(
                        slide["narration"]
                    )[:400]
                )

                slide["bullet_points"] = [

                    str(point)[:120]

                    for point in slide[
                        "bullet_points"
                    ][:5]

                ]

                cleaned_slides.append(
                    slide
                )

            except Exception as slide_error:

                logger.warning(
                    f"""
                    Slide {idx+1} cleanup failed.

                    Error:
                    {str(slide_error)}
                    """
                )

                continue

        # -----------------------------------
        # FINAL VALIDATION
        # -----------------------------------

        parsed["slides"] = (
            cleaned_slides
        )

        validated = (
            VideoSlidesResponse(
                **parsed
            )
        )

        logger.info(
            f"""
            ===== VIDEO SLIDES GENERATED =====

            Total Slides:
            {len(validated.slides)}

            Language:
            {language}

            ==================================
            """
        )

        return validated