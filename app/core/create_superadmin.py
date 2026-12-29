import logging
from app.core.config import settings
from app.core.security import hash_password
from app.modules.user.model import MasterUser
from app.core.db import SessionLocal

logger = logging.getLogger("SuperAdmin")

def create_super_admin(flag):
    db = SessionLocal()

    if flag:
        admin_email = settings.SUPER_ADMIN_EMAIL
        admin_pass = settings.SUPER_ADMIN_PASS

        existing_super_admin = db.query(MasterUser).filter(MasterUser.email == admin_email).first()

        if not existing_super_admin:
            new_admin = MasterUser(
                name = 'Super Admin',
                email = admin_email,
                phone = '018xxxxxxx',
                password = hash_password(admin_pass),
                user_type = '1x101',
                auth_provider = "email",
                is_email_verified=False,
                is_active=True
            )

            db.add(new_admin)
            db.commit()
            db.refresh(new_admin)

            logger.info(f"Super Admin is Created: {admin_email}")

        else:
            pass

    else:
        pass    