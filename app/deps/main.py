from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
import crud, schemas
from database import get_db, engine  # <--- IMPORTAMOS 'engine' AQUÍ
import models  # <--- IMPORTAMOS 'models' AQUÍ
from fastapi.security import OAuth2PasswordRequestForm
from utils import verify_password
from auth import crear_token
from deps import get_current_user, require_admin

# ====================================================================
# ESTA LÍNEA CREA LAS TABLAS EN TU BASE DE DATOS AUTOMÁTICAMENTE
# ====================================================================
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

api_router=APIRouter()
# ====================================================================
# ENDPOINTS DE PRODUCTOS
# ====================================================================

@api_router.post("/usuarios", response_model=schemas.UsuarioResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario: schemas.UsuarioCreate, db:Sessions=Depends(get_db)):
    try: 
        return crud.crear_usuario(db, usuario)
    except ValueError as e:
        raise HTTPExceptions(status_code=400, detail=str(e))

@api_router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm =Depends(), db:Sessions=Depends(get_db)):
    user=crud.obtener_usuario_por_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales invalidas")
    token = crear_token(sub=user.email, es_admin=user.es_admin)
    return {"access_token": token, "token_type": "bearer"}

@api_router.get("/usuarios/me", response_model=schemas.UsuarioResponse)
def admin_ping(_admin=Depends(require_admin)):
    return{"ok": True, "role": "admin"}

@app.get("/productos", response_model=list[schemas.ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return crud.obtener_productos(db)


# CORREGIDO: response_model ahora espera un solo objeto ProductoResponse
@app.post("/productos", response_model=schemas.ProductoResponse, dependecies=[Depends(require_admin)])
def agregar_productos(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.crear_producto(db, producto)


# CORREGIDO: Cambiado 'producto_id' por 'id' para que coincida con la URL, y estatus a 404
@app.put("/productos/{id}", response_model=schemas.ProductoResponse)
def actualizar_productos(id: int, datos: schemas.ProductoCreate, db: Session = Depends(get_db)):
    producto_actualizado = crud.actualizar_producto(db, id, datos)
    if not producto_actualizado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto_actualizado


# CORREGIDO: Cambiado 'producto_id' por 'id' para que coincida con la URL
@app.delete("/productos/{id}")
def eliminar_productos(id: int, db: Session = Depends(get_db)):
    producto_eliminado = crud.eliminar_producto(db, id)
    if not producto_eliminado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}


# ====================================================================
# ENDPOINTS DE CATEGORÍAS
# ====================================================================

@app.post("/categorias", response_model=schemas.CategoriaResponse)
def crear_categoria(categoria: schemas.CategoriaCreate, db: Session = Depends(get_db)):
    return crud.crear_categoria(db, categoria)


@app.get("/categorias", response_model=list[schemas.CategoriaResponse])
def listar_categoria(db: Session = Depends(get_db)):
    return crud.obtener_categoria(db)


# ====================================================================
# ENDPOINTS DE USUARIOS y AUTH
# ====================================================================

@app.post("/usuarios", response_model=schemas.UsuarioResponse, status_code=status.HTTP_201_CREATED)
def registrar_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    try:
        return crud.crear_usuario(db, usuario)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.obtener_usuario_por_email(db, form_data.username)
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    
    # En la versión 2 de tu auth.py (según el PDF del profesor), 
    # la función espera sub y es_admin por separado, no como un diccionario 'data':
    token = crear_token(sub=user.email, es_admin=user.es_admin)
    return {"access_token": token, "token_type": "bearer"}


@app.get("/usuarios/me", response_model=schemas.UsuarioResponse)
def leer_perfil(current_user = Depends(get_current_user)):
    return current_user


@app.get("/admin/ping")
def admin_ping(_admin = Depends(require_admin)):
    return {"ok": True, "role": "admin"}