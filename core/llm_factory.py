from langchain_groq import ChatGroq

from core.config import settings


class LLMFactory:

    @staticmethod
    def get_llm(
        model_name=None
    ):

        return ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=model_name or settings.MODEL_NAME,
            temperature=0.3,
            max_tokens=2000,
            timeout=settings.REQUEST_TIMEOUT
        )