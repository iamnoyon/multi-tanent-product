from fastapi import APIRouter

# import all the routers from the modules
from app.modules.auth.route import router as auth_router
from app.modules.businesses.route import router as businesses_router
from app.modules.tanent.products.route import router as product_router
from app.modules.tanent.categories.route import router as categories_router

# create a new APIRouter for registration routes
register_router = APIRouter(prefix='/api')

register_router.include_router(auth_router)
register_router.include_router(businesses_router)
register_router.include_router(product_router)
register_router.include_router(categories_router)