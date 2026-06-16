from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

# Corrección de imports: Traemos get_db desde donde lo tenés según tu captura (app/deps/deps)
from app.deps.deps import get_db, require_admin

# Importamos los archivos globales de la raíz
import schemas
import crud

api_router = APIRouter()

# 1. LISTAR: Usamos el esquema correcto desde el módulo schemas
@api_router.get("/", response_model=list[schemas.ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return crud.obtener_productos(db)

# 2. CREAR: Ojo que el prefijo del router en main.py ya es "/api/v1" y este router probablemente se monte en "/productos"
# Cambié response_model a ProductoResponse para que devuelva el ID del producto creado
@api_router.post("/", response_model=schemas.ProductoResponse, dependencies=[Depends(require_admin)])
def agregar_producto(producto: schemas.ProductoCreate, db: Session = Depends(get_db)):
    return crud.crear_producto(db, producto)

# 3. ACTUALIZAR: Corregido el parámetro de la ruta {producto_id} para que coincida con la función
@api_router.put("/{producto_id}", response_model=schemas.ProductoResponse)
def modificar_producto(producto_id: int, datos: schemas.ProductoCreate, db: Session = Depends(get_db)):
    # BUG FIX: No llames a la variable igual que a la función (producto = actualizar_producto) porque se pisa.
    prod_actualizado = crud.actualizar_producto(db, producto_id, datos)
    if not prod_actualizado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return prod_actualizado

# 4. ELIMINAR
@api_router.delete("/{producto_id}")
def borrar_producto(producto_id: int, db: Session = Depends(get_db)):
    # BUG FIX: Cambiado el nombre de la variable para que no pise la función del crud
    prod_eliminado = crud.eliminar_producto(db, producto_id)
    if not prod_eliminado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return {"mensaje": "Producto eliminado"}