from core.exceptions import ValidationError


class OutputValidator:

    @staticmethod
    def validate_quiz(data):

        if not data.questions:
            raise ValidationError(
                "Quiz questions missing"
            )

        return data

    @staticmethod
    def validate_flashcards(data):

        if not data.flashcards:
            raise ValidationError(
                "Flashcards missing"
            )

        return data