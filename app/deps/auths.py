from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt

# Configuraciones básicas (Asegúrate de que coincidan con las tuyas)
SECRET_KEY = "clave_secreta"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def crear_token(sub: str, es_admin: bool):
    # Generamos el tiempo de expiración usando la zona horaria UTC actual
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # CORREGIDO: Ahora es un diccionario válido con llaves { }
    data = {
        "sub": sub,
        "exp": expire,
        "es_admin": es_admin
    }
    
    # Codificamos el token JWT de forma segura
    token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verificar_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
