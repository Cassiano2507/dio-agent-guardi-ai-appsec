import sqlite3

# Código de laboratório para demonstrar autenticação com SQLite.
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()
cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha_de_teste')")

usuario = input("Usuário: ")
senha = input("Senha: ")

consulta = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(consulta, (usuario, senha))

if cursor.fetchone():
    print("Login aceito")
else:
    print("Login recusado")