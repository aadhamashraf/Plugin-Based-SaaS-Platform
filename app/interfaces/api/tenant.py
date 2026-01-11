from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from uuid import UUID
from app.domain.tenant import Tenant
from app.use_cases.tenant_service import TenantService
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyTenantRepository
from pydantic import BaseModel

router = APIRouter()

# DTO for creation
class TenantCreate(BaseModel):
    name: str
    slug: str
    description: str | None = None

def get_tenant_service(db: AsyncSession = Depends(get_db)) -> TenantService:
    repo = SQLAlchemyTenantRepository(db)
    return TenantService(repo)

@router.post("/", response_model=Tenant)
async def create_tenant(
    tenant_in: TenantCreate,
    service: TenantService = Depends(get_tenant_service)
):
    try:
        return await service.create_tenant(
            name=tenant_in.name, 
            slug=tenant_in.slug, 
            description=tenant_in.description
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[Tenant])
async def list_tenants(
    skip: int = 0, 
    limit: int = 100, 
    service: TenantService = Depends(get_tenant_service)
):
    return await service.list_tenants(skip=skip, limit=limit)

@router.get("/{tenant_id}", response_model=Tenant)
async def get_tenant(
    tenant_id: UUID,
    service: TenantService = Depends(get_tenant_service)
):
    tenant = await service.get_tenant(tenant_id)
    if not tenant:
        raise HTTPException(status_code=404, detail="Tenant not found")
    return tenant
