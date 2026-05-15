from core.security import sanitize_input


class InputValidator:

    @staticmethod
    def validate_topic(topic: str):

        return sanitize_input(topic)