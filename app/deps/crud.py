from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import Producto, Categoria, Usuario  # Los modelos se importan correctamente
from schemas import ProductoCreate, CategoriaCreate, UsuarioCreate
from utils import hash_password

# ====================================================================
# CRUD: PRODUCTOS
# ====================================================================

def crear_producto(db: Session, producto: ProductoCreate):
    db_producto = Producto(**producto.dict())
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto


def obtener_productos(db: Session):
    return db.query(Producto).all()


def obtener_producto(db: Session, producto_id: int):
    return db.query(Producto).filter(Producto.id == producto_id).first()


def actualizar_producto(db: Session, producto_id: int, datos: ProductoCreate):
    producto = obtener_producto(db, producto_id)
    if producto:
        for key, value in datos.dict().items():
            setattr(producto, key, value)
        db.commit()
        db.refresh(producto)
    return producto


def eliminar_producto(db: Session, producto_id: int):
    producto = obtener_producto(db, producto_id)
    if producto:
        db.delete(producto)
        db.commit()
    return producto


# ====================================================================
# CRUD: CATEGORÍAS
# ====================================================================

def crear_categoria(db: Session, categoria: CategoriaCreate):
    db_categoria = Categoria(nombre=categoria.nombre)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria


# CORREGIDO: Se mantiene el nombre en singular para que coincida exactamente con tu main.py
def obtener_categoria(db: Session):
    return db.query(Categoria).all()


# ====================================================================
# CRUD: USUARIOS
# ====================================================================

def obtener_usuario_por_email(db: Session, email: str) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.email == email).first()


def obtener_usuario_por_id(db: Session, usuario_id: int) -> Usuario | None:
    return db.query(Usuario).filter(Usuario.id == usuario_id).first()


def crear_usuario(db: Session, usuario: UsuarioCreate) -> Usuario:
    # 1. Validamos de forma segura si el email o nombre ya están en uso
    existe = db.query(Usuario).filter(
        or_(Usuario.email == usuario.email, Usuario.nombre == usuario.nombre)
    ).first()
    
    if existe:
        raise ValueError("Ya existe un usuario con ese email o nombre")
        
    # 2. Encriptamos la contraseña de forma directa para evitar el error de bytes de bcrypt
    password_segura = hash_password(usuario.password)
    
    # 3. Creamos el objeto mapeando las propiedades limpias
    db_usuario = Usuario(
        nombre=usuario.nombre,
        email=usuario.email,
        hashed_password=password_segura,
        es_admin=usuario.es_admin
    )
    
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario