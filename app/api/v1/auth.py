from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserResponse, TokenResponse
from app.crud.user import crud_user
from app.services.auth_service import AuthService
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["auth"])

class LoginRequest(BaseModel):
    correo: str
    contraseña: str

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = crud_user.get_by_email(db, user.correo)
    if db_user:
        raise HTTPException(status_code=400, detail="Email ya registrado")

    try:
        created = crud_user.create(db, user)
        # generar token
        access_token = AuthService.create_access_token({"sub": str(created.id_usuario)})
        return {"access_token": access_token, "token_type": "bearer", "user": created}
    except Exception as e:
        print(f"ERROR register: {e}")
        raise HTTPException(status_code=500, detail="Error al crear usuario")

@router.post("/login", response_model=TokenResponse)
def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    user = crud_user.get_by_email(db, credentials.correo)
    if not user or not AuthService.verify_password(credentials.contraseña, user.contraseña):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    access_token = AuthService.create_access_token({"sub": str(user.id_usuario)})
    return {"access_token": access_token, "token_type": "bearer", "user": user}
