from fastapi import APIRouter, HTTPException
from app.schemas.user_schema import UserRegister, UserLogin

router = APIRouter()

# Base temporal simulada (en producción usarías BD real)
fake_users_db = {}


# ✅ Registrar usuario
@router.post("/register")
def register_user(user: UserRegister):
    if user.email in fake_users_db:
        raise HTTPException(status_code=400, detail="El usuario ya existe")
    fake_users_db[user.email] = user.dict()
    return {"message": "Usuario registrado con éxito"}


# ✅ Iniciar sesión
@router.post("/login")
def login_user(user: UserLogin):
    db_user = fake_users_db.get(user.email)
    if not db_user or db_user["password"] != user.password:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    return {"message": "Inicio de sesión exitoso", "user": user.email}


# ✅ Obtener todos los usuarios
@router.get("/")
def get_all_users():
    if not fake_users_db:
        raise HTTPException(status_code=404, detail="No hay usuarios registrados")
    return list(fake_users_db.values())


# ✅ Obtener un usuario por email
@router.get("/{email}")
def get_user_by_email(email: str):
    user = fake_users_db.get(email)
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return user


# ✅ Eliminar un usuario por email
@router.delete("/{email}")
def delete_user(email: str):
    if email not in fake_users_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    del fake_users_db[email]
    return {"message": f"Usuario {email} eliminado correctamente"}
