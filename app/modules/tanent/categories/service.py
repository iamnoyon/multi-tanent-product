from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.modules.tanent.categories.model import Categories
from math import ceil


def create_category(req, user, db: Session):
    existing = db.query(Categories).filter(Categories.name == req.name).first()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='Category already exist with this name'
        )

    category = Categories(
        name = req.name,
        description = req.description,
        img_url = req.img_url,
        created_by = user.get('id')
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return {
        "success": True,
        "status_code": status.HTTP_201_CREATED,
        "message": "New category is created!",
        "data": category
    }



def category_list_service(
    db: Session,
    page: int = 1,
    limit: int = 10,
    search: str | None = None
):
    query = db.query(Categories)

    if search and search.strip():
        query = query.filter(
            Categories.name.ilike(f"%{search.strip()}%")
        )

    total = query.count()

    categories = (
        query
        .order_by(Categories.id.desc())
        .offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    total_pages = ceil(total / limit)

    return {
        "success": True,
        "status_code": status.HTTP_200_OK,
        "message": "Category list retrieved successfully!",
        "data": categories,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_previous": page > 1
        }
    }