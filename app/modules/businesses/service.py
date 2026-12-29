import random
from app.core.db import TenantBase
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.modules.businesses.model import Businesses
from app.modules.user.model import MasterUser
from fastapi import HTTPException, status
from app.core.security import hash_password

# import all the tenant tables
from app.modules.tanent.products.model import Products



def create_business(req, db: Session):
    try:
        # Generate unique schema ID
        while True:
            gen_schema_id = random.randint(100000, 999999)

            existing_business = (
                db.query(Businesses)
                .filter(
                    Businesses.schema_id == gen_schema_id
                )
                .first()
            )

            if not existing_business:
                break

        # Create new business owner user
        existing_user = db.query(MasterUser).filter(MasterUser.email == req.owner_email).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f'User already exist with this email: {req.owner_email}'
            )

        new_user = MasterUser(
            name = req.owner_name,
            email = req.owner_email,
            phone = req.owner_phone,
            password = hash_password(req.owner_password),
            user_type = '2x202', #business owner type
            auth_provider = 'email',
        )
        db.add(new_user)
        db.flush()

        user_id = db.query(MasterUser.id).filter(MasterUser.email == req.owner_email).scalar()

        # Create business in public schema
        business = Businesses(
            name=req.business_name,
            business_type=req.business_type,
            shop_location=req.shop_location,
            schema_id=gen_schema_id,
            owner_id = user_id,
        )

        db.add(business)
        db.flush()

        # Generate schema name
        schema_name = f"business_{gen_schema_id}"

        # Create PostgreSQL schema
        db.execute(
            text(f'CREATE SCHEMA "{schema_name}"')
        )

        # Map placeholder schema to actual schema
        connection = db.connection().execution_options(
            schema_translate_map={
                "tenant": schema_name
            }
        )

        # Create tenant-specific tables
        TenantBase.metadata.create_all(
            bind=connection
        )

        db.commit()
        db.refresh(business)

        return {
            "success": True,
            "status_code": status.HTTP_200_OK,
            "message": "Business registered successfully. Awaiting administrator approval.",
            "data": business
        }

    except Exception:
        db.rollback()
        raise





def get_business_list(db: Session):
    business_list = db.query(Businesses).all()

    return {
        "success": True,
        "status_code": status.HTTP_200_OK,
        "message": "Business list retrived successfully!",
        "data": business_list
    }