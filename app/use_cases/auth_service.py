from typing import Optional
from uuid import UUID
from app.domain.interfaces import UserRepository
from app.domain.user import User
from app.core.security import get_password_hash, verify_password, create_access_token

class AuthService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    async def register_user(self, email: str, password: str) -> User:
        existing = await self.repository.get_by_email(email)
        if existing:
            raise ValueError("User with this email already exists")
        
        hashed_password = get_password_hash(password)
        user = User(email=email, hashed_password=hashed_password)
        return await self.repository.create(user)

    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        user = await self.repository.get_by_email(email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def create_token(self, user: User) -> str:
        return create_access_token(subject=user.id)
