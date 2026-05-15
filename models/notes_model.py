from pydantic import BaseModel
from typing import List


class NotesSection(BaseModel):
    heading: str
    content: List[str]


class NotesResponse(BaseModel):
    title: str
    sections: List[NotesSection]