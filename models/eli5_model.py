from pydantic import BaseModel


class Eli5Response(BaseModel):
    explanation: str