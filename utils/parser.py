import json
import re

from core.exceptions import ParsingError


def extract_json(text: str):

    try:

        text = text.strip()

        # remove markdown fences
        text = re.sub(
            r"```json|```",
            "",
            text
        ).strip()

        # find JSON object
        start = text.find("{")
        end = text.rfind("}")

        if start == -1 or end == -1:

            raise ParsingError(
                "JSON boundaries not found"
            )

        json_text = text[start:end+1]

        return json.loads(json_text)

    except Exception as e:

        raise ParsingError(
            f"JSON Parsing Failed: {str(e)}"
        )