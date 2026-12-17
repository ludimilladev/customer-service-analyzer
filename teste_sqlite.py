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
print(f"{'id':>4} | {'titulo':<15} | {'paginas':<15}")
for id,titulo,paginas in cursor.fetchall():
    print(f"{id:>4} | {titulo:<25} | {paginas:<25}")

conexao.close() #fecha a conexão com o banco de dados