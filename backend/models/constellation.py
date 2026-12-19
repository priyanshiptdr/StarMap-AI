from pydantic import BaseModel
from typing import Optional

class ConstellationBase(BaseModel):
    name: str
    latin_name: str
    abbreviation: str
    family: str
    brightest_star: str
    main_stars_count: int
    description: str
    history_lore: str
    best_viewing_month: str

class ConstellationResponse(ConstellationBase):
    id: int

    class Config:
        from_attributes = True
