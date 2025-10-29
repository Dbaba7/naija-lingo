from pydantic import BaseModel, Field
from typing import List, Optional

class Lingo(BaseModel):
    term: str = Field(..., example="Sapa")
    meaning: str = Field(..., example="A state of extreme brokenness or poverty, often sudden.")
    usage: str = Field(..., example="Omo, sapa don hold me this month.")
    related_terms: Optional[List[str]] = Field([], example=["Broke", "Shege"])
    region: Optional[str] = Field(None, example="General (Urban)")
