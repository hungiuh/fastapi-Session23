from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from database import get_db
from schemals.auth_schema import UserRegister, UserLogin, TokenResponse, UserResponse, ReadTokenRequest
from services import auth_service

auth_router = APIRouter(prefix="/auth", tags=["Auth"])
security = HTTPBearer()

@auth_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: UserRegister, db: Session = Depends(get_db)):
    return auth_service.register_user(db, user_data)

@auth_router.post("/login", response_model=TokenResponse)
def login(user_data: UserLogin, db: Session = Depends(get_db)):
    return auth_service.login_user(db, user_data)

@auth_router.get("/me")
def get_current_user_from_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = auth_service.decode_access_token(token)
    return payload

@auth_router.post("/read-token")
def read_token(request: ReadTokenRequest):
    return auth_service.decode_access_token(request.token)
