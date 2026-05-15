from pydantic import BaseModel
from typing import List


class Flashcard(BaseModel):
    term: str
    definition: str


class FlashcardResponse(BaseModel):
    flashcards: List[Flashcard]