from typing import Annotated, Self
from pydantic import BaseModel, EmailStr, StringConstraints, SecretStr, Field, model_validator

UsernameStr = Annotated[str, StringConstraints(
    strip_whitespace=True,
    min_length=3,
    max_length=100,
    to_lower=True
)]

PasswordStr = Annotated[SecretStr, Field(min_length=8, max_length=64)]

class UserCreate(BaseModel):
    username: UsernameStr
    email: EmailStr
    password: PasswordStr
    retype_password: SecretStr
    
    @model_validator(mode="after")
    def check_passwords_match(self) -> Self:
        if self.password != self.retype_password:
            raise ValueError("Passwords do not match")
        return self
    
class UserResponse(BaseModel):
    id: int
    username: UsernameStr
    email: EmailStr
    
    model_config = {"from_attributes": True}