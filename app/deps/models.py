from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base  # Asegúrate de usar tu importación correcta de Base

# --- FALTA ESTA CLASE EN TU ARCHIVO ---
class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)

    # Esta relación conecta de vuelta con Producto
    productos = relationship("Producto", back_populates="categoria")


# --- TU CLASE PRODUCTO DEBE QUEDAR ASÍ ---
class Producto(Base):
    __tablename__ = "productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    precio = Column(Float)
    en_stock = Column(Boolean, default=True)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))
    
    # Recuerda dejarlo en singular como lo arreglamos antes
    categoria = relationship("Categoria", back_populates="productos")


# --- TU CLASE USUARIO ---
class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    es_admin = Column(Boolean, default=False)
