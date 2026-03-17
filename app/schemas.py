
from pydantic import BaseModel
from typing import List, Optional

class Phone(BaseModel):
    number: str
    class Config:
        from_attributes = True

class Building(BaseModel):
    id: int
    address: str
    latitude: float
    longitude: float
    class Config:
        from_attributes = True

class Activity(BaseModel):
    id: int
    name: str
    parent_id: Optional[int]
    class Config:
        from_attributes = True

class Organization(BaseModel):
    id: int
    name: str
    building: Building
    phones: List[Phone]
    class Config:
        from_attributes = True
