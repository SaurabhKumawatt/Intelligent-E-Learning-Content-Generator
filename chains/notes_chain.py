from services.groq_service import GroqService


class NotesChain:

    def __init__(self):

        self.groq_service = GroqService(
            model_name="llama-3.3-70b-versatile"
        )

        with open(
            "prompts/notes_prompt.txt",
            "r",
            encoding="utf-8"
        ) as file:

            self.prompt_template = file.read()

    async def generate(
        self,
        topic: str,
        difficulty: str,
        web_context: str,
        language: str
    ):

        prompt = self.prompt_template.format(
            topic=topic,
            difficulty=difficulty,
            web_context=web_context,
            language=language
        )

        return await self.groq_service.generate(prompt)