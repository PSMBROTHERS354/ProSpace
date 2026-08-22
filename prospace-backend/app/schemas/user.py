from pydantic import BaseModel, EmailStr


class CurrentUserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    display_name: str | None = None
    role_id: int
    is_verified: bool
    is_active: bool