from pydantic import BaseModel, Field
from typing import Optional


class CreateAccountInput(BaseModel):
    name: str
    email: str
    password: str = Field(min_length=8, max_length=20)
    phone: str
    gender: str


class LoginInput(BaseModel):
    email: str
    password: str = Field(min_length=8, max_length=20)


class FindEmailInput(BaseModel):
    name: str
    phone: str


class ResetPasswordVerifyInput(BaseModel):
    name: str
    email: str


class UpdateAccountInput(BaseModel):
    phone: Optional[str] = None
    gender: Optional[str] = None
    isstaff: Optional[bool] = None
    isadmin: Optional[bool] = None


class AccountRead(BaseModel):
    id: int
    name: str
    email: str
    phone: str | None
    gender: str | None
    isstaff: bool
    isadmin: bool
    created: int
    modified: int

    model_config = {"from_attributes": True}
