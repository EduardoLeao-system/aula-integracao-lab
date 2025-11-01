import sqlite3

def criar_tabela():
    conn sqlite3.connect(':memory:')
    conn.execute("CREATE TABLE usuario (nome TEXT, email TEXT)")
    return conn

def salvar_usuario(conn, usuario):
    conn.execute('INSERT INTO usuario VALUES(?,?)', (usuario.nome, usuario.email))
    conn.commit()

def listar_usuarios(conn):
    return conn.execute("SELECT * FROM usuario").fetchall()    