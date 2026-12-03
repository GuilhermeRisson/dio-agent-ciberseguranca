import sqlite3
from contextlib import closing


def fazerLogin(usuario, senha, banco="banco_de_dados.db"):
    """Autentica contra SQLite usando parâmetros vinculados, não SQL interpolado."""
    with closing(sqlite3.connect(banco)) as conexao:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()

    return "Acesso Permitido!" if resultado is not None else "Acesso Negado."
