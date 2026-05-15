class ValidationError(Exception):
    pass


class LLMGenerationError(Exception):
    pass


class AudioGenerationError(Exception):
    pass


class VideoGenerationError(Exception):
    pass


class ParsingError(Exception):
    pass