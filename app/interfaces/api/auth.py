from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, EmailStr
from app.infrastructure.database import get_db
from app.infrastructure.repositories import SQLAlchemyUserRepository
from app.use_cases.auth_service import AuthService
from app.domain.user import User

router = APIRouter()

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

def get_auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    repo = SQLAlchemyUserRepository(db)
    return AuthService(repo)

@router.post("/register", response_model=User)
async def register(
    user_in: UserCreate,
    service: AuthService = Depends(get_auth_service)
):
    try:
        return await service.register_user(email=user_in.email, password=user_in.password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=Token)
async def login(
    user_in: UserLogin,
    service: AuthService = Depends(get_auth_service)
):
    user = await service.authenticate_user(email=user_in.email, password=user_in.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = service.create_token(user)
    return {"access_token": access_token, "token_type": "bearer"}
