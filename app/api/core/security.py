from jose import JWTError, jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext

# Importamos las constantes desde tu archivo auths.py real de la raíz
from auths import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def crear_token(sub: str, es_admin: bool):
    # Removido 'settings.' para usar la constante directa importada arriba
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data = {
        "sub": sub,
        "exp": expire,
        "es_admin": es_admin
    }
    
    token = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    return token


def verifcar_token(token: str):
    try:
        # Removido 'settings.' para usar la constante directa importada arriba
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)