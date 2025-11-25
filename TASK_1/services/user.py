from sqlalchemy.orm import Session
from fastapi import HTTPException
from passlib.context import CryptContext
from models.user import User
from utils.jwt import create_access_token 
from middlewares.validationSchemas.user_schema import UserCreate, RegisterResponse,UserData,LoginResponse

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_user(user: UserCreate, db: Session) -> RegisterResponse:
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # ToDo:
    # hashed_password = pwd_context.hash(user.password[:72])

    new_user = User(
        name=user.name.strip(),
        email=user.email,
        password= user.password               # hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return RegisterResponse(
        status=200,
        message="User registered successfully",
        data=UserData(
            id=new_user.id,
            name=new_user.name,
            email=new_user.email,
            created=new_user.created,
            updated=new_user.updated
        )
    )




def login_user(user: UserCreate, db: Session)-> LoginResponse:
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    if not user.password== db_user.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token_data = {"user_id": str(db_user.id), "email": db_user.email,"is_admin":db_user.is_admin}
    token = create_access_token(token_data)

    return LoginResponse(
        status=200,
        message="Login successfull",
        data=UserData(
            id=db_user.id,
            name=db_user.name,
            email=db_user.email,
            created=db_user.created,
            updated=db_user.updated
        ),
        access_token=token
        
    )



def admin_login(user: UserCreate, db: Session) -> RegisterResponse:
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    if not db_user.is_admin:
        raise HTTPException(status_code=403, detail="Access denied: not an admin")

    if not user.password== db_user.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token_data = {"user_id": str(db_user.id), "email": db_user.email,"is_admin":db_user.is_admin}
    token = create_access_token(token_data)

    return LoginResponse(
        status=200,
        message="Login successfull",
        data=UserData(
            id=db_user.id,
            name=db_user.name,
            email=db_user.email,
            created=db_user.created,
            updated=db_user.updated
        ),
        access_token=token
        
    )