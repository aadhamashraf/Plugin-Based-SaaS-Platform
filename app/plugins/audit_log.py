from app.core.plugin import Plugin
from app.domain.tenant import Tenant
import logging

logger = logging.getLogger(__name__)

class AuditLogPlugin(Plugin):
    @property
    def name(self) -> str:
        return "audit_log"

    def register(self, app):
        logger.info("Audit Log Plugin Registered")

    async def on_tenant_created(self, tenant: Tenant):
        logger.info(f"[AUDIT] Tenant created: {tenant.name} ({tenant.id})")

    async def on_user_registered(self, user):
        logger.info(f"[AUDIT] User registered: {user.email}")
