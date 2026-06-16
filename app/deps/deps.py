from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, status
from jose import JWTError
from sqlalchemy.orm import Session
from app.db.database import get_db
from auths import verificar_token
import crud

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    cred_exc = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No autenticado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = verificar_token(token)
        email: str | None = payload.get("sub") if payload else None
        if email is None:
            raise cred_exc
    except JWTError:
        raise cred_exc
        
    user = crud.obtener_usuario_por_email(db, email)
    if user is None:
        raise cred_exc
    return user