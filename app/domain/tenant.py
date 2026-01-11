from pydantic import BaseModel, ConfigDict
from typing import Optional
from uuid import UUID, uuid4

class Tenant(BaseModel):
    id: UUID = uuid4()
    name: str
    slug: str
    description: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)
