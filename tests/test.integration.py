from src.repository import criar_tabela, listar_usuarios
from src.services import cadastrar_usuario

def test_fluxo_inteiro_usuario():
    conn = criar_tabela()
    cadastrar_usuario(conn, "Nicolas_gay", "nicolas@gay.com")
    usuarios = listar_usuarios(conn)
    assert len(usuarios) == 1
    assert usuarios[0][0] == "Nicolas_gay"