import re


def clean_tts_text(text: str):

    # remove markdown symbols
    text = re.sub(
        r"[#*_>`\-]",
        " ",
        text
    )

    # remove URLs
    text = re.sub(
        r"http\S+",
        "",
        text
    )

    # remove brackets
    text = re.sub(
        r"[\[\]\(\)\{\}]",
        "",
        text
    )

    # normalize whitespace
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    # pronunciation improvements
    replacements = {

        "AI": "Artificial Intelligence",

        "ML": "Machine Learning",

        "OS": "Operating System",

        "DBMS": (
            "Database Management System"
        ),

        "CPU": (
            "Central Processing Unit"
        ),

        "RAM": (
            "Random Access Memory"
        )
    }

    for key, value in replacements.items():

        text = text.replace(key, value)

    return text.strip()