import sqlite3
import json
from datetime import datetime

from core.logger import logger


class HistoryService:

    def __init__(self):

        self.db_path = (
            "database/history.db"
        )

        self.initialize_database()

    def initialize_database(self):

        conn = sqlite3.connect(
            self.db_path
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                topic TEXT,

                difficulty TEXT,

                language TEXT,

                created_at TEXT,

                notes TEXT,

                quiz TEXT,

                flashcards TEXT,

                eli5 TEXT,

                reading TEXT,

                web_context TEXT,

                audio_path TEXT,

                video_path TEXT,

                pdf_path TEXT
            )
            """
        )

        conn.commit()

        conn.close()

        logger.info(
            "History database initialized"
        )

    def save_generation(
        self,
        topic,
        difficulty,
        language,
        results,
        audio_path=None,
        video_path=None,
        pdf_path=None
    ):

        conn = sqlite3.connect(
            self.db_path
        )

        cursor = conn.cursor()

        # -----------------------------------
        # NOTES
        # -----------------------------------

        notes_data = json.dumps(
            results.get(
                "notes",
                ""
            )
        )

        # -----------------------------------
        # QUIZ
        # -----------------------------------

        quiz_obj = results.get(
            "quiz",
            {}
        )

        if hasattr(
            quiz_obj,
            "model_dump"
        ):

            quiz_obj = (
                quiz_obj.model_dump()
            )

        quiz_data = json.dumps(
            quiz_obj
        )

        # -----------------------------------
        # FLASHCARDS
        # -----------------------------------

        flashcard_obj = results.get(
            "flashcards",
            {}
        )

        if hasattr(
            flashcard_obj,
            "model_dump"
        ):

            flashcard_obj = (
                flashcard_obj.model_dump()
            )

        flashcard_data = json.dumps(
            flashcard_obj
        )

        # -----------------------------------
        # ELI5
        # -----------------------------------

        eli5_data = json.dumps(
            results.get(
                "eli5",
                ""
            )
        )

        # -----------------------------------
        # FURTHER READING
        # -----------------------------------

        reading_obj = results.get(
            "reading",
            {}
        )

        if hasattr(
            reading_obj,
            "model_dump"
        ):

            reading_obj = (
                reading_obj.model_dump()
            )

        reading_data = json.dumps(
            reading_obj
        )

        # -----------------------------------
        # WEB CONTEXT
        # -----------------------------------

        web_context_data = json.dumps(
            results.get(
                "web_context",
                ""
            )
        )

        # -----------------------------------
        # INSERT INTO DATABASE
        # -----------------------------------

        cursor.execute(
            """
            INSERT INTO history (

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

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,

            (

                topic,

                difficulty,

                language,

                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                notes_data,

                quiz_data,

                flashcard_data,

                eli5_data,

                reading_data,

                web_context_data,

                str(audio_path),

                str(video_path),

                str(pdf_path)
            )
        )

        conn.commit()

        conn.close()

        logger.info(
            f"""
            ===== HISTORY SAVED =====

            Topic:
            {topic}

            Difficulty:
            {difficulty}

            Language:
            {language}

            =========================
            """
        )

    def get_all_history(self):

        conn = sqlite3.connect(
            self.db_path
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM history
            ORDER BY id DESC
            """
        )

        rows = cursor.fetchall()

        conn.close()

        logger.info(
            f"Loaded {len(rows)} history items"
        )

        return rows

    def delete_history(
        self,
        history_id
    ):

        conn = sqlite3.connect(
            self.db_path
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM history
            WHERE id = ?
            """,
            (history_id,)
        )

        conn.commit()

        conn.close()

        logger.info(
            f"Deleted history ID: "
            f"{history_id}"
        )

    def clear_all_history(self):

        conn = sqlite3.connect(
            self.db_path
        )

        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM history
            """
        )

        conn.commit()

        conn.close()

        logger.warning(
            "All history deleted"
        )