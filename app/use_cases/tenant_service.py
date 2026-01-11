from typing import List, Optional
from uuid import UUID
from app.domain.interfaces import TenantRepository
from app.domain.tenant import Tenant
from app.core.plugin import plugin_manager

class TenantService:
    def __init__(self, repository: TenantRepository):
        self.repository = repository

    async def create_tenant(self, name: str, slug: str, description: Optional[str] = None) -> Tenant:
        # Business logic: Check if slug exists?
        existing = await self.repository.get_by_slug(slug)
        if existing:
            raise ValueError(f"Tenant with slug '{slug}' already exists.")
            
        tenant = Tenant(name=name, slug=slug, description=description)
        created_tenant = await self.repository.create(tenant)
        await plugin_manager.run_hook("on_tenant_created", created_tenant)
        return created_tenant

    async def get_tenant(self, tenant_id: UUID) -> Optional[Tenant]:
        return await self.repository.get_by_id(tenant_id)
        
    async def list_tenants(self, skip: int = 0, limit: int = 100) -> List[Tenant]:
        return await self.repository.get_all(skip, limit)
