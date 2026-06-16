from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

# Importas tus módulos locales (ajusta las rutas si tus archivos están en otra carpeta)
import crud
import schemas
from app.db.database import get_db  # O de donde extraigas tu sesión de base de datos
from auths import crear_token, verificar_token  # Tus funciones de JWT
from utils import verify_password

router = APIRouter()

@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # 1. Buscar al usuario por email/username
    usuario = crud.obtener_usuario_por_email(db, email=form_data.username)
    
    # 2. Validar si existe y si la contraseña coincide
    if not usuario or not verify_password(form_data.password, usuario.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # 3. Generar el token si todo está bien
    access_token = crear_token(sub=usuario.email, es_admin=usuario.es_admin)
    
    # 4. Retornar el esquema esperado (¡Ojo a la indentación de 4 espacios aquí!)
    return {"access_token": access_token, "token_type": "bearer"}
categorias.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db

# Importamos el archivo completo de schemas y crud de la raíz
import schemas
import crud

router = APIRouter()

@router.get("/", response_model=list[schemas.CategoriaResponse])
def listar_categorias(db: Session = Depends(get_db)):
    # En tu crud.py pusiste "obtener_categoria" (en singular)
    return crud.obtener_categoria(db)

@router.post("/", response_model=schemas.CategoriaResponse)
def guardar_categoria(categoria: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    # En tu crud.py pusiste "crear_categoria" (en singular)
    return crud.crear_categoria(db, categoria)
