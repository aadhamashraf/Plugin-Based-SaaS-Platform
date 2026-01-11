from pydantic import BaseModel, ConfigDict, EmailStr
from uuid import UUID, uuid4

class User(BaseModel):
    id: UUID = uuid4()
    email: EmailStr
    hashed_password: str
    is_active: bool = True
    
    model_config = ConfigDict(from_attributes=True)
