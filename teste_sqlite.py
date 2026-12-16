import sqlite3


conexao = sqlite3.connect("treino.db")
cursor = conexao.cursor()

cursor.execute (""" 
    CREATE TABLE IF NOT EXISTS livros (

        id INTEGER PRIMARY KEY,
        titulo TEXT,
        paginas INTEGER
    )
""")


cursor.execute("SELECT * FROM livros WHERE paginas > ?", (200,))
for linha in cursor.fetchall():
    print(linha)

conexao.close() #fecha a conexão com o banco de dados