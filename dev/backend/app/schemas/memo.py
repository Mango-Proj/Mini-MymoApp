from pydantic import BaseModel
from typing import Optional


class CreateMemoInput(BaseModel):
    memotype: str
    subject: str
    content: str
    year: int
    month: int
    day: int


class UpdateMemoInput(BaseModel):
    subject: Optional[str] = None
    content: Optional[str] = None


class MemoRead(BaseModel):
    id: int
    subject: str
    content: str | None
    type: str
    year: int
    month: int
    day: int
    user_id: int

    model_config = {"from_attributes": True}
