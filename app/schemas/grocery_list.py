from pydantic import BaseModel, Field
from typing import List, Optional

class GroceryListCreate(BaseModel):
    model_config = {"from_attributes": True}
    title: str = Field(min_length=1)

class GroceryListUpdate(BaseModel):
    model_config = {"from_attributes": True}
    title: Optional[str] = Field(default=None, min_length=1)

class GroceryListResponse(BaseModel):
    id: int
    title: Optional[str] = None
    items: Optional[List[str]] = Field(default_factory=list)

    class Config:
        from_attributes = True