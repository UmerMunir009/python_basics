from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from middlewares.validationSchemas.user_schema import UserCreate,UserLogin, RegisterResponse,LoginResponse
from services.user import create_user,login_user
from config.db import SessionLocal
from pydantic import ValidationError

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register", response_model=RegisterResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        return create_user(user, db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)
    

@router.post("/login", response_model=LoginResponse)
def login_the_user(user: UserLogin, db: Session = Depends(get_db)):
    try:
        return login_user(user, db)
    except ValidationError as e:
        errors = [err['msg'] for err in e.errors()]
        raise HTTPException(status_code=400, detail=errors)



