from src.models import Usuario
from src.repository import salvar_usuario, listar_usuarios

def cadastrar_usuario(conn, nome, email):
    if "@" not in email:
        raise ValueError("Email invalido")
    usuario = Usuario(nome, email)
    salvar_usuario(conn, usuario)