from typing import List, Optional
from uuid import UUID
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.domain.interfaces import TenantRepository
from app.domain.tenant import Tenant
from app.infrastructure.models import TenantModel, UserModel
from app.domain.user import User
from app.domain.interfaces import TenantRepository, UserRepository

class SQLAlchemyTenantRepository(TenantRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, tenant: Tenant) -> Tenant:
        db_tenant = TenantModel(
            id=str(tenant.id),
            name=tenant.name,
            slug=tenant.slug,
            description=tenant.description
        )
        self.session.add(db_tenant)
        await self.session.commit()
        await self.session.refresh(db_tenant)
        return Tenant.model_validate(db_tenant)

    async def get_by_id(self, tenant_id: UUID) -> Optional[Tenant]:
        result = await self.session.execute(select(TenantModel).where(TenantModel.id == str(tenant_id)))
        db_tenant = result.scalar_one_or_none()
        if db_tenant:
            return Tenant.model_validate(db_tenant)
        return None

    async def get_all(self, skip: int = 0, limit: int = 100) -> List[Tenant]:
        result = await self.session.execute(select(TenantModel).offset(skip).limit(limit))
        db_tenants = result.scalars().all()
        return [Tenant.model_validate(t) for t in db_tenants]
    
    async def get_by_slug(self, slug: str) -> Optional[Tenant]:
        result = await self.session.execute(select(TenantModel).where(TenantModel.slug == slug))
        db_tenant = result.scalar_one_or_none()
        if db_tenant:
            return Tenant.model_validate(db_tenant)
        return None

class SQLAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user: User) -> User:
        db_user = UserModel(
            id=str(user.id),
            email=user.email,
            hashed_password=user.hashed_password,
            is_active=user.is_active
        )
        self.session.add(db_user)
        await self.session.commit()
        await self.session.refresh(db_user)
        return User.model_validate(db_user)

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.session.execute(select(UserModel).where(UserModel.email == email))
        db_user = result.scalar_one_or_none()
        if db_user:
            return User.model_validate(db_user)
        return None

    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        result = await self.session.execute(select(UserModel).where(UserModel.id == str(user_id)))
        db_user = result.scalar_one_or_none()
        if db_user:
            return User.model_validate(db_user)
        return None
