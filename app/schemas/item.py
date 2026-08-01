from typing import Optional
from pydantic import BaseModel, Field

class ItemCreate(BaseModel):
    model_config = {"from_attributes": True}
    name: str = Field(min_length=1)
    quantity: int
    grocery_list_id: int

class ItemUpdate(BaseModel):
    model_config = {"from_attributes": True}
    name: Optional[str] = Field(None, min_length=1)
    quantity: Optional[int] = None

class ItemResponse(BaseModel):
    id: int
    name: Optional[str] = None
    quantity: Optional[int] = None
    grocery_list_id: Optional[int] = None

    class Config:
        from_attributes = True