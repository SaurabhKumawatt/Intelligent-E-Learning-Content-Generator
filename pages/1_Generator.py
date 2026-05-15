import asyncio
import time

import streamlit as st

from core.config import settings

from orchestrators.generation_pipeline import (
    GenerationPipeline
)

from validators.input_validator import (
    InputValidator
)

from core.logger import logger

from services.tts_service import (
    TTSService
)

from chains.audio_chain import (
    AudioChain
)

from chains.video_chain import (
    VideoChain
)

from services.video_service import (
    VideoService
)

from services.pdf_service import (
    PDFService
)

from services.export_service import (
    ExportService
)

from utils.cleanup import (
    cleanup_temp_files
)

from utils.formatter import (
    clean_tts_text
)

from utils.healthcheck import (
    run_healthcheck
)

from services.history_service import (
    HistoryService
)

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="AI Learning Generator",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------
# LOAD CSS
# -----------------------------------

def load_css():

    with open(
        "assets/styles/custom.css",
        encoding="utf-8"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()

history_service = HistoryService()


# -----------------------------------
# CLEANUP
# -----------------------------------

cleanup_temp_files(
    settings.TEMP_DIR
)


# -----------------------------------
# SESSION STATE
# -----------------------------------

if "generation_history" not in st.session_state:

    st.session_state.generation_history = []


if "audio_path" not in st.session_state:

    st.session_state.audio_path = None


if "video_path" not in st.session_state:

    st.session_state.video_path = None


if "pdf_path" not in st.session_state:

    st.session_state.pdf_path = None


if "zip_path" not in st.session_state:

    st.session_state.zip_path = None

if "history_saved" not in st.session_state:

    st.session_state.history_saved = False


# -----------------------------------
# SIDEBAR
# -----------------------------------

with st.sidebar:

    st.image(
        "https://cdn-icons-png.flaticon.com/512/2103/2103633.png",
        width=100
    )

    st.title(
        "AI Learning Platform"
    )

    st.caption(
        "Enterprise Multimedia AI Engine"
    )

    st.divider()

    st.info(
        """
        Features:
        • Real-time Web Search
        • AI Notes Generation
        • Quiz & Flashcards
        • Audio Narration
        • Cinematic Video Lessons
        • PDF & ZIP Export
        """
    )

    st.divider()

    st.subheader(
        "Generation Stats"
    )

    st.write(
        f"History Count: "
        f"{len(st.session_state.generation_history)}"
    )

    st.divider()

    st.subheader(
        "System Health"
    )

    health = run_healthcheck()

    for service, status in health.items():

        if status:

            st.success(
                f"{service} OK"
            )

        else:

            st.error(
                f"{service} FAILED"
            )

    st.divider()

    if st.button(
        "Reset Cached Outputs"
    ):
        st.session_state.history_saved = False

        st.session_state.audio_path = None

        st.session_state.video_path = None

        st.session_state.pdf_path = None

        st.session_state.zip_path = None


        st.success(
            "Cache cleared successfully"
        )


# -----------------------------------
# HEADER
# -----------------------------------

st.title(
    "🧠 Intelligent E-Learning Content Generator"
)

st.caption(
    "Production-grade AI-powered educational "
    "content generation platform"
)


# -----------------------------------
# INPUTS
# -----------------------------------

topic = st.text_input(
    "Enter Topic",
    placeholder="Example: Operating System"
)

difficulty = st.selectbox(
    "Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

language = st.selectbox(
    "Language",
    [
        "English",
        "Hinglish"
    ]
)


# -----------------------------------
# GENERATE BUTTON
# -----------------------------------

generate_button = st.button(
    "🚀 Generate Content",
    use_container_width=True
)


# -----------------------------------
# GENERATION FLOW
# -----------------------------------

if generate_button:

    start_time = time.time()

    try:

        # -----------------------------------
        # VALIDATION
        # -----------------------------------

        if not topic.strip():

            st.warning(
                "Please enter a topic."
            )

            st.stop()

        logger.info(
            f"Generation request for topic: {topic}"
        )

        validated_topic = (
            InputValidator.validate_topic(
                topic
            )
        )

        # reset cached media
        # when new topic/language selected

        st.session_state.audio_path = None

        st.session_state.video_path = None

        st.session_state.pdf_path = None

        st.session_state.zip_path = None

        # -----------------------------------
        # PIPELINE
        # -----------------------------------

        pipeline = GenerationPipeline()

        with st.status(
            "Generating AI Learning Package...",
            expanded=True
        ) as status:

            st.write(
                "Fetching web context..."
            )

            st.write(
                "Generating notes..."
            )

            st.write(
                "Generating quiz..."
            )

            st.write(
                "Generating flashcards..."
            )

            st.write(
                "Generating ELI5 explanation..."
            )

            st.write(
                "Generating further reading..."
            )

            results = asyncio.run(
                pipeline.generate_all(
                    validated_topic,
                    difficulty,
                    language
                )
            )

            status.update(
                label="Generation Completed",
                state="complete"
            )

        generation_time = round(
            time.time() - start_time,
            2
        )

        metadata = results["metadata"]

        st.session_state.generation_history.append(
            {
                "topic": validated_topic,
                "difficulty": difficulty,
                "time": generation_time
            }
        )

        logger.info(
            f"""
            ===== GENERATION SUMMARY =====

            Topic: {validated_topic}

            Difficulty: {difficulty}

            Total Time:
            {metadata['total_time']}s

            Successful Modules:
            {metadata['successful_modules']}

            Failed Modules:
            {metadata['failed_modules']}

            ==============================
            """
        )

        # -----------------------------------
        # METRICS
        # -----------------------------------

        metric1, metric2, metric3, metric4 = (
            st.columns(4)
        )

        metric1.metric(
            "Generation Time",
            f"{metadata['total_time']}s"
        )

        metric2.metric(
            "Successful Modules",
            metadata["successful_modules"]
        )

        metric3.metric(
            "Failed Modules",
            metadata["failed_modules"]
        )

        metric4.metric(
            "Model",
            settings.MODEL_NAME
        )

        with st.expander(
            "📊 Pipeline Observability"
        ):

            st.json(metadata)

        st.divider()

        # -----------------------------------
        # TABS
        # -----------------------------------

        tabs = st.tabs(
            [
                "📘 Notes",
                "🌐 Web Context",
                "📝 Quiz",
                "🧠 Flashcards",
                "🎯 ELI5",
                "📚 Further Reading",
                "🔊 Audio Summary",
                "🎬 Video Summary",
                "📦 Export"
            ]
        )

        notes_tab = tabs[0]

        web_context_tab = tabs[1]

        quiz_tab = tabs[2]

        flashcard_tab = tabs[3]

        eli5_tab = tabs[4]

        reading_tab = tabs[5]

        audio_tab = tabs[6]

        video_tab = tabs[7]

        export_tab = tabs[8]

        # -----------------------------------
        # NOTES TAB
        # -----------------------------------

        with notes_tab:

            st.markdown(
                results["notes"]
            )

        # -----------------------------------
        # WEB CONTEXT TAB
        # -----------------------------------

        with web_context_tab:

            st.subheader(
                "Retrieved Web Context"
            )

            st.caption(
                "Real-time grounded web content "
                "used for AI generation"
            )

            web_context = results.get(
                "web_context",
                ""
            )

            st.code(
                web_context[:4000]
            )

            if len(web_context) > 4000:

                st.warning(
                    "Web context truncated "
                    "for UI rendering."
                )

            st.download_button(
                label="Download Web Context",
                data=web_context,
                file_name="web_context.txt",
                mime="text/plain"
            )

        # -----------------------------------
        # QUIZ TAB
        # -----------------------------------

        with quiz_tab:

            quiz_data = results["quiz"]

            if isinstance(
                quiz_data,
                Exception
            ):

                logger.error(
                    f"Quiz Error: {quiz_data}"
                )

                st.error(
                    "Quiz generation failed."
                )

            else:

                for idx, question in enumerate(
                    quiz_data.questions
                ):

                    with st.container():

                        st.subheader(
                            f"Q{idx+1}: "
                            f"{question.question}"
                        )

                        for option in (
                            question.options
                        ):

                            st.write(
                                f"• {option}"
                            )

                        with st.expander(
                            "Show Answer"
                        ):

                            st.success(
                                question.correct_answer
                            )

                        st.divider()

        # -----------------------------------
        # FLASHCARDS TAB
        # -----------------------------------

        with flashcard_tab:

            flashcards = (
                results["flashcards"]
            )

            if isinstance(
                flashcards,
                Exception
            ):

                logger.error(
                    f"Flashcard Error: "
                    f"{flashcards}"
                )

                st.error(
                    "Flashcard generation failed."
                )

            else:

                for card in (
                    flashcards.flashcards
                ):

                    with st.expander(
                        f"📌 {card.term}"
                    ):

                        st.write(
                            card.definition
                        )

        # -----------------------------------
        # ELI5 TAB
        # -----------------------------------

        with eli5_tab:

            eli5_data = results["eli5"]

            if isinstance(
                eli5_data,
                Exception
            ):

                st.error(
                    "ELI5 generation failed."
                )

            else:

                st.write(
                    eli5_data
                )

        # -----------------------------------
        # FURTHER READING TAB
        # -----------------------------------

        with reading_tab:

            reading_data = results["reading"]

            if isinstance(
                reading_data,
                Exception
            ):

                st.error(
                    "Further reading failed."
                )

            else:

                for item in reading_data.topics:

                    st.write(f"• {item}")

        # -----------------------------------
        # AUDIO TAB
        # -----------------------------------

        with audio_tab:

            if st.session_state.audio_path is None:

                with st.status(
                    "Generating audio summary...",
                    expanded=True
                ) as audio_status:

                    audio_chain = AudioChain()

                    narration_script = asyncio.run(
                        audio_chain.generate(
                            validated_topic,
                            results["notes"],
                            results.get(
                                "web_context",
                                ""
                            ),
                            language
                        )
                    )

                    logger.info(
                        f"""
                        ===== AUDIO SCRIPT =====

                        {narration_script}

                        ========================
                        """
                    )

                    narration_script = (
                        clean_tts_text(
                            narration_script
                        )
                    )

                    st.text_area(
                        "Narration Script",
                        narration_script,
                        height=300
                    )

                    tts_service = TTSService()

                    audio_path = asyncio.run(
                        tts_service.generate_audio(
                            narration_script,
                            language
                        )
                    )

                    st.session_state.audio_path = (
                        audio_path
                    )

                    audio_status.update(
                        label="Audio Generated",
                        state="complete"
                    )

            audio_path = (
                st.session_state.audio_path
            )

            st.audio(str(audio_path))

            with open(
                audio_path,
                "rb"
            ) as audio_file:

                st.download_button(
                    label="Download MP3",
                    data=audio_file,
                    file_name="summary.mp3",
                    mime="audio/mp3"
                )

        # -----------------------------------
        # VIDEO TAB
        # -----------------------------------

        with video_tab:

            with st.spinner(
                "Generating professional video structure..."
            ):

                video_chain = VideoChain()

                slides_data = asyncio.run(
                    video_chain.generate(
                        validated_topic,
                        results["notes"],
                        results.get(
                            "web_context",
                            ""
                        ),
                        language
                    )
                )

                st.success(
                    f"{len(slides_data.slides)} "
                    f"professional slides generated"
                )

                for idx, slide in enumerate(
                    slides_data.slides
                ):

                    with st.expander(
                        f"Slide {idx+1}: "
                        f"{slide.title}"
                    ):

                        st.write(
                            "### Bullet Points"
                        )

                        for point in (
                            slide.bullet_points
                        ):

                            st.write(
                                f"• {point}"
                            )

                        st.write(
                            "### Narration"
                        )

                        st.write(
                            slide.narration
                        )

                        st.write(
                            "### Visual Type"
                        )

                        st.info(
                            slide.visual_type
                        )

            if st.session_state.video_path is None:

                st.warning(
                    "Video rendering may take "
                    "1–3 minutes depending on "
                    "slide complexity."
                )

                with st.spinner(
                    "Rendering cinematic video..."
                ):

                    video_service = VideoService()

                    video_path = asyncio.run(
                        video_service.create_video(
                            slides_data.slides,
                            language
                        )
                    )

                    st.session_state.video_path = (
                        video_path
                    )

            video_path = (
                st.session_state.video_path
            )

            st.success(
                "Video generation completed"
            )

            st.video(str(video_path))

            with open(
                video_path,
                "rb"
            ) as video_file:

                st.download_button(
                    label="Download MP4",
                    data=video_file,
                    file_name="lesson_video.mp4",
                    mime="video/mp4"
                )

        # -----------------------------------
        # EXPORT TAB
        # -----------------------------------

        with export_tab:

            st.subheader(
                "Export Learning Package"
            )

            if st.session_state.pdf_path is None:

                pdf_service = PDFService()

                pdf_path = (
                    pdf_service.generate_pdf(
                        validated_topic,
                        results["notes"]
                    )
                )

                st.session_state.pdf_path = (
                    pdf_path
                )

            pdf_path = (
                st.session_state.pdf_path
            )

            # -----------------------------------
            # SAVE GENERATION HISTORY
            # -----------------------------------

            if not st.session_state.history_saved:

                history_service.save_generation(

                    topic=validated_topic,

                    difficulty=difficulty,

                    language=language,

                    results=results,

                    audio_path=st.session_state.audio_path,

                    video_path=st.session_state.video_path,

                    pdf_path=pdf_path
                )

                st.session_state.history_saved = True

            export_files = [pdf_path]

            if (
                st.session_state.audio_path
            ):

                export_files.append(
                    st.session_state.audio_path
                )

            if (
                st.session_state.video_path
            ):

                export_files.append(
                    st.session_state.video_path
                )

            if st.session_state.zip_path is None:

                export_service = ExportService()

                zip_path = (
                    export_service.create_zip_package(
                        export_files
                    )
                )

                st.session_state.zip_path = (
                    zip_path
                )

            zip_path = (
                st.session_state.zip_path
            )

            with open(
                pdf_path,
                "rb"
            ) as pdf_file:

                st.download_button(
                    "Download PDF",
                    pdf_file,
                    file_name="notes.pdf",
                    mime="application/pdf"
                )

            with open(
                zip_path,
                "rb"
            ) as zip_file:

                st.download_button(
                    "Download Full Package",
                    zip_file,
                    file_name="learning_package.zip",
                    mime="application/zip"
                )

    except Exception as e:

        logger.error(
            f"Application Error: {str(e)}"
        )

        st.error(
            f"""
            Application Error:

            {str(e)}
            """
        )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    """
    Built with:
    Groq • Tavily • DuckDuckGo •
    Streamlit • MoviePy • Edge-TTS
    """
)