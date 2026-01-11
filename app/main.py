from fastapi import FastAPI
from app.core.config import settings
from app.interfaces.api.tenant import router as tenant_router
from app.interfaces.api.auth import router as auth_router
from app.infrastructure.database import engine, Base

# Import models to ensure they are registered with Base
from app.infrastructure.models import TenantModel, UserModel
from app.core.plugin import plugin_manager

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Include Routers
app.include_router(tenant_router, prefix="/tenants", tags=["tenants"])
app.include_router(auth_router, prefix="/auth", tags=["auth"])

@app.on_event("startup")
async def startup():
    # Load Plugins dynamically
    plugin_manager.load_plugins()
    plugin_manager.setup_plugins(app)

    # Create tables for demo purposes
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/")
async def root():
    return {"message": "Welcome to the Plugin-Based SaaS Platform"}
