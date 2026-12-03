# Código de LABORATÓRIO, propositalmente inseguro.
# Usado para testar a skill vulnerability-analysis. Não use em produção.
import sqlite3

BANCO = "banco_de_dados.db"


def preparar_banco():
    conexao = sqlite3.connect(BANCO)
    conexao.execute(
        "CREATE TABLE IF NOT EXISTS usuarios (username TEXT, password TEXT)"
    )
    if conexao.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0] == 0:
        conexao.execute("INSERT INTO usuarios VALUES ('admin', 'senha123')")
        conexao.commit()
    conexao.close()


def fazer_login(usuario, senha):
    conexao = sqlite3.connect(BANCO)
    consulta = (
        "SELECT * FROM usuarios WHERE username = '"
        + usuario
        + "' AND password = '"
        + senha
        + "'"
    )
    resultado = conexao.execute(consulta).fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    preparar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print(fazer_login(usuario, senha))
