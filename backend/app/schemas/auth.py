from pydantic import BaseModel, SecretStr, EmailStr

class Login(BaseModel):
    email: EmailStr
    password: SecretStr
    
class Token(BaseModel):
    access_token: str
    token_type: str = "Bearer"
    
    model_config = {"from_attributes": True}