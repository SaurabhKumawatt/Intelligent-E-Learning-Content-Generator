import json
import streamlit as st

from services.history_service import (
    HistoryService
)

history_service = HistoryService()

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Generation History",
    page_icon="📚",
    layout="wide"
)

# -----------------------------------
# HEADER
# -----------------------------------

st.title(
    "📚 Past Generations"
)

st.caption(
    "View previously generated learning packages"
)

# -----------------------------------
# LOAD HISTORY
# -----------------------------------

history = (
    history_service.get_all_history()
)

# -----------------------------------
# EMPTY STATE
# -----------------------------------

if not history:

    st.info(
        "No generation history found."
    )

# -----------------------------------
# HISTORY ITEMS
# -----------------------------------

else:

    st.success(
        f"{len(history)} generation(s) found"
    )

    st.divider()

    # -----------------------------------
    # CLEAR ALL BUTTON
    # -----------------------------------

    if st.button(
        "🗑️ Clear All History",
        type="primary"
    ):

        history_service.clear_all_history()

        st.rerun()

    st.divider()

    # -----------------------------------
    # LOOP ITEMS
    # -----------------------------------

    for item in history:

        (
            history_id,
            topic,
            difficulty,
            language,
            created_at,
            notes,
            quiz,
            flashcards,
            eli5,
            reading,
            web_context,
            audio_path,
            video_path,
            pdf_path
        ) = item

        with st.expander(
            f"📘 {topic} ({created_at})",
            expanded=False
        ):

            # -----------------------------------
            # METADATA
            # -----------------------------------

            col1, col2, col3 = (
                st.columns(3)
            )

            col1.metric(
                "Difficulty",
                difficulty
            )

            col2.metric(
                "Language",
                language
            )

            col3.metric(
                "Created At",
                created_at
            )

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
                    "🔊 Audio",
                    "🎬 Video",
                    "📦 Export"
                ]
            )

            # -----------------------------------
            # NOTES TAB
            # -----------------------------------

            with tabs[0]:

                try:

                    notes_data = json.loads(
                        notes
                    )

                    st.markdown(
                        notes_data
                    )

                except:

                    st.write(notes)

            # -----------------------------------
            # WEB CONTEXT TAB
            # -----------------------------------

            with tabs[1]:

                try:

                    web_data = json.loads(
                        web_context
                    )

                    st.code(
                        web_data[:4000]
                    )

                    if len(web_data) > 4000:

                        st.warning(
                            "Web context truncated "
                            "for rendering."
                        )

                except:

                    st.write(web_context)

            # -----------------------------------
            # QUIZ TAB
            # -----------------------------------

            with tabs[2]:

                try:

                    quiz_data = json.loads(
                        quiz
                    )

                    st.json(
                        quiz_data
                    )

                except:

                    st.write(quiz)

            # -----------------------------------
            # FLASHCARDS TAB
            # -----------------------------------

            with tabs[3]:

                try:

                    flashcard_data = (
                        json.loads(
                            flashcards
                        )
                    )

                    st.json(
                        flashcard_data
                    )

                except:

                    st.write(flashcards)

            # -----------------------------------
            # ELI5 TAB
            # -----------------------------------

            with tabs[4]:

                try:

                    eli5_data = json.loads(
                        eli5
                    )

                    st.write(
                        eli5_data
                    )

                except:

                    st.write(eli5)

            # -----------------------------------
            # FURTHER READING TAB
            # -----------------------------------

            with tabs[5]:

                try:

                    reading_data = (
                        json.loads(
                            reading
                        )
                    )

                    st.json(
                        reading_data
                    )

                except:

                    st.write(reading)

            # -----------------------------------
            # AUDIO TAB
            # -----------------------------------

            with tabs[6]:

                if (
                    audio_path
                    and
                    audio_path != "None"
                ):

                    try:

                        st.audio(
                            audio_path
                        )

                    except:

                        st.warning(
                            "Audio file missing"
                        )

                else:

                    st.info(
                        "No audio found"
                    )

            # -----------------------------------
            # VIDEO TAB
            # -----------------------------------

            with tabs[7]:

                if (
                    video_path
                    and
                    video_path != "None"
                ):

                    try:

                        st.video(
                            video_path
                        )

                    except:

                        st.warning(
                            "Video file missing"
                        )

                else:

                    st.info(
                        "No video found"
                    )

            # -----------------------------------
            # EXPORT TAB
            # -----------------------------------

            with tabs[8]:

                if (
                    pdf_path
                    and
                    pdf_path != "None"
                ):

                    try:

                        with open(
                            pdf_path,
                            "rb"
                        ) as pdf_file:

                            st.download_button(
                                "Download PDF",
                                pdf_file,
                                file_name=(
                                    f"{topic}.pdf"
                                ),
                                mime=(
                                    "application/pdf"
                                ),
                                key=(
                                    f"pdf_{history_id}"
                                )
                            )

                    except:

                        st.warning(
                            "PDF file missing"
                        )

                else:

                    st.info(
                        "No export available"
                    )

            st.divider()

            # -----------------------------------
            # DELETE BUTTON
            # -----------------------------------

            if st.button(
                "❌ Delete History",
                key=f"delete_{history_id}"
            ):

                history_service.delete_history(
                    history_id
                )

                st.success(
                    "History deleted"
                )

                st.rerun()