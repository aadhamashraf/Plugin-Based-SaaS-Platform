from sqlalchemy import Column, String, Text, Boolean
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from app.infrastructure.database import Base
import uuid

class TenantModel(Base):
    __tablename__ = "tenants"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4())) # Using String for SQLite compatibility, in PG use UUID
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text, nullable=True)

class UserModel(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
