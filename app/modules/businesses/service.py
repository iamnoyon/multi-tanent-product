import random
import logging
from app.core.db import TenantBase
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.modules.businesses.model import Businesses, BusinessType, BusinessStatus
from app.modules.user.model import MasterUser
from fastapi import HTTPException, status
from app.core.security import hash_password
from math import ceil


# import all the tenant tables
from app.modules.tanent.products.model import Products
from app.modules.tanent.categories.model import Categories

logger = logging.getLogger("Businesses.Service")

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

        logger.info(f"Created new User: {new_user.email}")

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

        logger.info(f"Created new Business: {business.name}")

        # Generate schema name
        schema_name = f"business_{gen_schema_id}"

        # Create PostgreSQL schema
        db.execute(
            text(f'CREATE SCHEMA "{schema_name}"')
        )
        logger.info(f"Created new Business schema: {schema_name}")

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




# get all business
def get_business_list(
    db: Session,
    page: int = 1,
    limit: int = 10,
    search: str | None = None
):
    query = db.query(Businesses)

    if search:
        query = query.filter(
            Businesses.name.ilike(f"%{search.strip()}%")
        )

    total = query.count()

    business_list = (
        query
        .order_by(Businesses.id.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    total_pages = ceil(total / limit)

    logger.info(f"Get all Business list.")

    return {
        "success": True,
        "status_code": status.HTTP_200_OK,
        "message": "Business list retrieved successfully!",
        "data": business_list,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_previous": page > 1
        }
    }



# approved the business
def business_approve_service(id, db: Session):
    business = db.query(Businesses).filter(Businesses.id == id).first()

    if not business:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business not found!"
        )

    if business.status == BusinessStatus.APPROVED:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Business is already approved."
        )

    business.status = BusinessStatus.APPROVED


    db.commit()
    db.refresh(business)

    return {
        "success": True,
        "status_code": status.HTTP_200_OK,
        "message": "Business approved successfully.",
        "data": business
    }



# Rejected the business
def business_rejected_service(id, db: Session):
    business = db.query(Businesses).filter(Businesses.id == id).first()

    if not business:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business not found!"
        )

    if business.status == BusinessStatus.REJECTED:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Business is already rejected."
        )

    business.status = BusinessStatus.REJECTED


    db.commit()
    db.refresh(business)

    return {
        "success": True,
        "status_code": status.HTTP_200_OK,
        "message": "Business Rejected successfully.",
        "data": business
    }

    