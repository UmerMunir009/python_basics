from fastapi import APIRouter
from controllers import user ,product 

router = APIRouter()

router.include_router(user.router)
router.include_router(product.router)
