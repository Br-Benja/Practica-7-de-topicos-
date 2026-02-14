# services/auth_service.py
from dataclasses import dataclass

@dataclass(frozen=True)
class AuthResult:
    ok: bool
    message: str = ""
    role: str = ""

class AuthService:

    def __init__(self):
        # Diccionario de usuarios
        self.users = {
            "admin":   {"password": "1234", "role": "admin"},
            "student": {"password": "461", "role": "student"},
            "teacher": {"password": "5555", "role": "teacher"}
        }

    def login(self, username, password):

        if username == "" or password == "":
            return AuthResult(False, "Campos vacíos", "")

        if username in self.users:
            user_data = self.users[username]

            if password == user_data["password"]:
                return AuthResult(True, "Login correcto", user_data["role"])

        return AuthResult(False, "Usuario o contraseña incorrectos", "")
