from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import crud
import schemas
from app.db.database import get_db
from deps import require_admin, get_current_user
from auths import crear_token, verify_password

api_router = APIRouter()

# ==========================================
# RUTAS DE PRODUCTOS
# ==========================================

@api_router.get("/productos", response_model=list[schemas.ProductoResponse], tags=["productos"])
def listar_productos(db: Session = Depends(get_db)):
    return crud.obtener_productos(db)

@api_router.post("/productos", response_model=schemas.ProductoResponse, dependencies=[Depends(require_admin)], tags=["productos"])
def agregar_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.crear_producto(db, producto)

@api_router.put("/productos/{id}", response_model=schemas.ProductoResponse, tags=["productos"])
def actualizar_producto(id: int, datos: schemas.ProductoCreate, db: Session = Depends(get_db)):
    producto = crud.actualizar_producto(db, id, datos)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto

@api_router.delete("/productos/{id}", tags=["productos"])
def eliminar_producto(id: int, db: Session = Depends(get_db)):
    producto = crud.eliminar_producto(db, id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}

# ==========================================
# RUTAS DE CATEGORÍAS
# ==========================================

@api_router.post("/categorias", response_model=schemas.CategoriaResponse, tags=["categorias"])
def crear_categoria(categoria: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    return crud.crear_categoria(db, categoria)

@api_router.get("/categorias", response_model=list[schemas.CategoriaResponse], tags=["categorias"])
def listar_categoria(db: Session = Depends(get_db)):
    return crud.obtener_categoria(db)

# ==========================================
# RUTAS DE AUTENTICACIÓN Y USUARIOS
# ==========================================

@api_router.post("/usuarios", response_model=schemas.UsuarioResponse, status_code=status.HTTP_201_CREATED, tags=["auth"])
def registrar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return crud.crear_usuario(db, usuario)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@api_router.post("/login", response_model=schemas.Token, tags=["auth"])
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.obtener_usuario_por_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales invalidas")
    token = crear_token(sub=user.email, es_admin=user.es_admin)
    return {"access_token": token, "token_type": "bearer"}

@api_router.get("/usuarios/me", response_model=schemas.UsuarioResponse, tags=["auth"])
def leer_perfil(current_user = Depends(get_current_user)):
    return current_user

@api_router.get("/admin/ping", tags=["auth"])
def admin_ping(_admin = Depends(require_admin)):
    return {"ok": True, "role": "admin"}