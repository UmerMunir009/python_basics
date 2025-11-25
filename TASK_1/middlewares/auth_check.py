from fastapi import Depends, HTTPException, Header, Request
from sqlalchemy.orm import Session
from config.db import SessionLocal
from models.user import User
from utils.jwt import SECRET_KEY, ALGORITHM
from jose import jwt, JWTError
from types import SimpleNamespace

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

async def auth_check(request: Request, authorization: str = Header(...), db: Session = Depends(get_db)):
  
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    
    token = authorization.split(" ")[1]

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token payload")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    # Store user in request.state.auth for handler access
    request.state.auth = SimpleNamespace(user=user)
    return request.state.auth
