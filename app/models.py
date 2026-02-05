from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class PositionIn(BaseModel):
    name: str
    mmsi: int
    latitude: float
    longitude: float
    speed: Optional[float] = None
    timestamp: datetime
    ship_type: Optional[str] = None
    destination: Optional[str] = None
    eta: Optional[datetime] = None


class PositionOut(PositionIn):
    id: Optional[str] = Field(default=None, alias="_id")
