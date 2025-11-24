from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class SocialAccountBase(BaseModel):
    provider: str

class SocialAccount(SocialAccountBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    social_accounts: List[SocialAccount] = []

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class ContentGenerationRequest(BaseModel):
    topic: str
    platform: str # 'x', 'linkedin'
    tone: str # 'professional', 'witty', 'casual'

class ContentGenerationResponse(BaseModel):
    content: str
    platform: str
    topic: str
