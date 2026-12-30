from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.core.security import get_current_user
from app.modules.businesses.model import Businesses


def get_active_business(
        db: Session = Depends(get_db),
        current_user = Depends(get_current_user)):
    
    if current_user.get('user_type') == '2x202':
        business_id = current_user.get('business_id')
        
        business = (
        db.query(Businesses)
        .filter(Businesses.schema_id == business_id)
        .first())

        if not business:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business not found"
            )

        if not business.status == 'approved':
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Your business is not approved. Please contact support."
            )
        return business

    return None