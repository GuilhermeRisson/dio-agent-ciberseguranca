# Versão corrigida do lab/app.py: consulta parametrizada.
# Observação para estudo: a senha ainda é comparada em texto puro.
# Em um sistema real, guarde apenas o hash da senha (bcrypt, argon2).
import sqlite3
from contextlib import closing

BANCO = "banco_de_dados.db"


def preparar_banco():
    with closing(sqlite3.connect(BANCO)) as conexao:
        conexao.execute(
            "CREATE TABLE IF NOT EXISTS usuarios (username TEXT, password TEXT)"
        )
        if conexao.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0] == 0:
            conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha123')")
            conexao.commit()


def fazer_login(usuario, senha):
    with closing(sqlite3.connect(BANCO)) as conexao:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()

    return "Acesso Permitido!" if resultado is not None else "Acesso Negado."


if __name__ == "__main__":
    preparar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print(fazer_login(usuario, senha))
