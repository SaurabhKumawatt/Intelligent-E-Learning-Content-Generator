from pydantic import BaseModel
from typing import List


class FurtherReadingResponse(BaseModel):
    topics: List[str]