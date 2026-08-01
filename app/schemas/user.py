from pydantic import BaseModel, Field
from typing import List, Optional

class UserCreate(BaseModel):
    model_config = {"from_attributes": True}
    username: str = Field(min_length=1)

class UserUpdate(BaseModel):
    model_config = {"from_attributes": True}
    username: Optional[str] = Field(default=None, min_length=1)

class UserResponse(BaseModel):
    id: int
    username: Optional[str] = None

    class Config:
        from_attributes = True