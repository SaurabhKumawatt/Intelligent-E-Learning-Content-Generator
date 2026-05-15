import uuid
import time
import asyncio
import textwrap

from PIL import (
    Image,
    ImageDraw,
    ImageFont
)

from moviepy import (
    ImageClip,
    concatenate_videoclips,
    AudioFileClip
)

from core.config import settings
from core.logger import logger

from services.tts_service import (
    TTSService
)


class VideoService:

    def __init__(self):

        self.width = 1280
        self.height = 720

        self.background_color = (
            15,
            23,
            42
        )

        self.title_color = (
            255,
            255,
            255
        )

        self.body_color = (
            220,
            220,
            220
        )

        self.accent_color = (
            0,
            180,
            255
        )

    # -----------------------------------
    # CREATE SLIDE IMAGE
    # -----------------------------------

    def create_slide_image(
        self,
        slide,
        index
    ):

        image = Image.new(
            "RGB",
            (self.width, self.height),
            color=self.background_color
        )

        draw = ImageDraw.Draw(image)

        # -----------------------------------
        # LOAD FONTS
        # -----------------------------------

        try:

            title_font = ImageFont.truetype(
                "arial.ttf",
                42
            )

            body_font = ImageFont.truetype(
                "arial.ttf",
                28
            )

            footer_font = ImageFont.truetype(
                "arial.ttf",
                20
            )

        except Exception:

            title_font = (
                ImageFont.load_default()
            )

            body_font = (
                ImageFont.load_default()
            )

            footer_font = (
                ImageFont.load_default()
            )

        # -----------------------------------
        # HEADER BAR
        # -----------------------------------

        draw.rectangle(
            [(0, 0), (1280, 110)],
            fill=(20, 30, 50)
        )

        # -----------------------------------
        # TITLE
        # -----------------------------------

        wrapped_title = "\n".join(
            textwrap.wrap(
                slide.title,
                width=35
            )
        )

        draw.text(
            (60, 30),
            wrapped_title,
            fill=self.title_color,
            font=title_font
        )

        # -----------------------------------
        # ACCENT LINE
        # -----------------------------------

        draw.line(
            [(60, 120), (1220, 120)],
            fill=self.accent_color,
            width=5
        )

        # -----------------------------------
        # VISUAL TYPE CARD
        # -----------------------------------

        visual_type = getattr(
            slide,
            "visual_type",
            "concept"
        )

        draw.rounded_rectangle(
            [(980, 30), (1210, 85)],
            radius=12,
            fill=(35, 45, 70)
        )

        draw.text(
            (1010, 45),
            visual_type.upper(),
            fill=(255, 255, 255),
            font=footer_font
        )

        # -----------------------------------
        # BULLET POINTS
        # -----------------------------------

        bullet_points = getattr(
            slide,
            "bullet_points",
            []
        )

        y_position = 180

        for point in bullet_points[:5]:

            wrapped_lines = textwrap.wrap(
                point,
                width=55
            )

            for idx2, line in enumerate(
                wrapped_lines
            ):

                prefix = (
                    "• "
                    if idx2 == 0
                    else "  "
                )

                draw.text(
                    (100, y_position),
                    f"{prefix}{line}",
                    fill=self.body_color,
                    font=body_font
                )

                y_position += 40

            y_position += 25

        # -----------------------------------
        # RIGHT PANEL
        # -----------------------------------

        draw.rounded_rectangle(
            [(1080, 180), (1210, 520)],
            radius=20,
            fill=(25, 35, 55)
        )

        draw.text(
            (1110, 220),
            "AI",
            fill=self.accent_color,
            font=title_font
        )

        draw.text(
            (1090, 320),
            "LEARN",
            fill=(255, 255, 255),
            font=body_font
        )

        # -----------------------------------
        # FOOTER
        # -----------------------------------

        draw.rectangle(
            [(0, 660), (1280, 720)],
            fill=(20, 30, 50)
        )

        draw.text(
            (60, 680),
            "AI Learning Platform",
            fill=(180, 180, 180),
            font=footer_font
        )

        draw.text(
            (1120, 680),
            f"Slide {index + 1}",
            fill=(180, 180, 180),
            font=footer_font
        )

        # -----------------------------------
        # UNIQUE SLIDE PATH
        # -----------------------------------

        slide_path = (
            settings.TEMP_DIR /
            f"slide_{uuid.uuid4()}.png"
        )

        image.save(slide_path)

        return slide_path

    # -----------------------------------
    # GENERATE AUDIO
    # -----------------------------------

    async def generate_slide_audio(
        self,
        narration,
        language
    ):

        if not narration.strip():

            narration = (
                "Educational explanation slide."
            )

        tts_service = TTSService()

        audio_path = (
            await tts_service.generate_audio(
                narration,
                language
            )
        )

        # prevent Edge-TTS throttling
        await asyncio.sleep(1)

        return audio_path

    # -----------------------------------
    # CREATE VIDEO
    # -----------------------------------

    async def create_video(
        self,
        slides,
        language
    ):

        start_time = time.time()

        clips = []

        temp_assets = []

        logger.info(
            f"Starting video rendering "
            f"for {len(slides)} slides"
        )

        for idx, slide in enumerate(
            slides
        ):

            logger.info(
                f"Rendering slide {idx+1}"
            )

            try:

                # -----------------------------------
                # CREATE SLIDE IMAGE
                # -----------------------------------

                slide_path = (
                    self.create_slide_image(
                        slide,
                        idx
                    )
                )

                temp_assets.append(
                    slide_path
                )

                # -----------------------------------
                # GENERATE AUDIO
                # -----------------------------------

                audio_path = (
                    await self.generate_slide_audio(
                        slide.narration,
                        language
                    )
                )

                temp_assets.append(
                    audio_path
                )

                # -----------------------------------
                # LOAD AUDIO
                # -----------------------------------

                audio_clip = AudioFileClip(
                    str(audio_path)
                )

                duration = max(
                    audio_clip.duration,
                    4
                )

                logger.info(
                    f"Slide {idx+1} "
                    f"duration: {duration}s"
                )

                # -----------------------------------
                # CREATE IMAGE CLIP
                # -----------------------------------

                image_clip = (
                    ImageClip(str(slide_path))
                    .with_duration(duration)
                    .with_audio(audio_clip)
                )

                clips.append(
                    image_clip
                )

            except Exception as e:

                logger.error(
                    f"Slide {idx+1} failed: "
                    f"{str(e)}"
                )

                continue

        # -----------------------------------
        # VALIDATION
        # -----------------------------------

        if not clips:

            raise Exception(
                "No valid video clips generated."
            )

        # -----------------------------------
        # COMBINE CLIPS
        # -----------------------------------

        logger.info(
            "Combining video clips"
        )

        final_video = (
            concatenate_videoclips(
                clips,
                method="compose"
            )
        )

        # -----------------------------------
        # OUTPUT PATH
        # -----------------------------------

        output_path = (
            settings.OUTPUT_DIR /
            f"{uuid.uuid4()}.mp4"
        )

        logger.info(
            "Rendering final MP4"
        )

        # -----------------------------------
        # EXPORT VIDEO
        # -----------------------------------

        final_video.write_videofile(
            str(output_path),
            fps=settings.VIDEO_FPS,
            codec="libx264",
            audio_codec="aac",
            threads=4,
            preset="medium"
        )

        # -----------------------------------
        # CLEANUP
        # -----------------------------------

        final_video.close()

        for clip in clips:

            clip.close()

        # -----------------------------------
        # VIDEO METRICS
        # -----------------------------------

        render_time = round(
            time.time() - start_time,
            2
        )

        video_size_mb = round(
            output_path.stat().st_size /
            (1024 * 1024),
            2
        )

        logger.info(
            f"""
            ===== VIDEO METRICS =====

            Render Time:
            {render_time}s

            Video Size:
            {video_size_mb} MB

            Total Slides:
            {len(clips)}

            Resolution:
            {self.width}x{self.height}

            Language:
            {language}

            =========================
            """
        )

        return output_path