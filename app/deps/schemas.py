from pydantic import BaseModel, EmailStr

class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    categoria_id: int

class ProductoResponse(ProductoCreate):
    id: int
    
    class Config:
        from_attributes = True  # Actualizado para Pydantic V2


class CategoriaBase(BaseModel):
    nombre: str

# !!! AGREGAMOS ESTA CLASE QUE FALTA !!!
class CategoriaCreate(CategoriaBase):
    pass 

class CategoriaResponse(CategoriaBase):
    id: int

    class Config:
        from_attributes = True  # Actualizado para Pydantic V2


#Usuario


class UsuarioBase(BaseModel):
    nombre: str
    email: EmailStr

class UsuarioCreate(UsuarioBase):
    password: str
    es_admin: bool = False

class UsuarioResponse(UsuarioBase):
    id: int
    es_admin: bool

    class Config:
        orm_mode = True
        
class Token(BaseModel):
    access_token: str  # <-- Asegúrate de que tenga doble "s"
    token_type: str
