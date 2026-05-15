from pydantic import BaseModel, Field
from typing import List, Optional


class Slide(BaseModel):

    title: str

    bullet_points: List[str] = Field(
        default_factory=list
    )

    narration: str = ""

    visual_type: str = "bullets"

    image_keywords: Optional[
        List[str]
    ] = Field(default_factory=list)

    chart_data: Optional[
        dict
    ] = None


class VideoSlidesResponse(BaseModel):

    slides: List[Slide]