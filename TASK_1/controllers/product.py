from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from config.db import SessionLocal
from models.product import Product
from typing import List
from middlewares.validationSchemas.product_schema import ProductCreate,ProductData
from services.product import add_product,get_products,get_product,delete_product
from pydantic import ValidationError
from middlewares.auth_check import auth_check, get_db
from uuid import UUID



router = APIRouter(prefix="/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", )
def products( db: Session = Depends(get_db), auth = Depends(auth_check) ):
    try:
        return get_products( db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)

@router.get("/{product_id}")
def product(product_id: str, db: Session = Depends(get_db), auth = Depends(auth_check) ):
    try:
        return get_product(product_id, db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)


@router.post("/", response_model=ProductData)
def create(product: ProductCreate, db: Session = Depends(get_db), auth = Depends(auth_check) ):
    try:
        return add_product(product,auth, db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)
    


@router.delete("/{product_id}")
def delete(product_id: str, db: Session = Depends(get_db),auth = Depends(auth_check)):
    try:
        return delete_product(product_id,auth, db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)
