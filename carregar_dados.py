import csv
from pathlib import Path
import sqlite3



def criar_tabela(cursor):
     
   

    cursor.execute(""" DROP TABLE IF EXISTS conversas""")

    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS conversas (
            id INTEGER PRIMARY KEY,
            canal TEXT,
            assunto TEXT,
            atendente TEXT,
            inicio TEXT,
            primeira_resposta TEXT,
            fechamento TEXT DEFAULT NULL,
            status TEXT,
            nota INTEGER DEFAULT NULL


        ) 

    """)


def ler_csv(caminho_arquivo):
    arquivo = Path(caminho_arquivo)
    if not arquivo.exists():
        print("É preciso gerar os dados primeiro. Execute o script gerar_dados.py para criar o arquivo CSV.")
        return
    
    with open(arquivo, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        colunas = ["id", "canal", "assunto", "atendente", "inicio", "primeira_resposta", "fechamento", "status", "nota"]
        conversas_clientes = [row for row in reader]

    for conversa in conversas_clientes:
            conversa["id"] = int(conversa["id"])
            conversa["nota"] = int(conversa["nota"]) if conversa["nota"] else None
            conversa["fechamento"] = conversa["fechamento"] if conversa["fechamento"] != "" else None
            

    conversas = [tuple(c[col] for col in colunas) for c in conversas_clientes]
    return conversas


    
def carregar():
    conexao = sqlite3.connect("atendimentos.db")
    cursor = conexao.cursor()
    caminho = Path("data/conversas.csv")

    criar_tabela(cursor)
    conversas = ler_csv(caminho)
    cursor.executemany("""
        INSERT INTO conversas (id, canal, assunto, atendente, inicio, primeira_resposta, fechamento, status, nota)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, conversas)

    conexao.commit()
    conexao.close()

carregar()
    
