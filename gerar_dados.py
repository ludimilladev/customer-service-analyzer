import random
from datetime import datetime, timedelta
import csv
from pathlib import Path
random.seed(42)  # Define a semente para garantir resultados consistentes


def gerar_conversas(conversa_id):

    
    hora = random.choices(list(range(24)), weights=[1, 1, 1, 1, 1, 1, 1, 1, 2, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 3, 2, 2, 1, 1],k=1)[0]

    canal = random.choice(["Whatsapp", "Instagram", "Site", "Email"])
    assunto = random.choice(["Cobrança", "Suporte técnico", "Cancelamento", "Dúvida sobre produto", "Entrega", "Reclamação"])
    atendente = random.choice(["João Guedes", "Maria Silva", "Pedro Saboia", "Ana Vilela", "Lucas Costa"])
    inicio = datetime(2026,12,16) - timedelta(days=random.randint(1, 30))
    minutos,segundos = random.randint(0, 59), random.randint(0, 59)
    inicio = inicio.replace(hour=hora, minute=minutos, second=segundos)
   
    primeira_resposta = inicio + timedelta(minutes=random.randint(1, 30))
    nota = None  # Inicializa a variável nota como None
    status = random.choices(["resolvida", "aberta","abandonada"], weights=[70,15,15],k=1)[0]

    if status == "resolvida":
        fechamento = primeira_resposta + timedelta(minutes=random.randint(5,120))
        fechamento = fechamento.strftime("%Y-%m-%d %H:%M:%S")
        nota = random.randint(1, 5)

    else:
        fechamento = ""

   

    return {
        "id": conversa_id,
        "canal": canal,
        "assunto": assunto,
        "atendente": atendente,
        "inicio": inicio.strftime("%Y-%m-%d %H:%M:%S"),
        "primeira_resposta": primeira_resposta.strftime("%Y-%m-%d %H:%M:%S"),
        "fechamento": fechamento,
        "status": status,
        "nota": nota
    }


def gerar_dados():
    pasta = Path("data")
    pasta.mkdir(parents=True, exist_ok=True)
    arquivo = pasta / "conversas.csv"
    colunas = ["id", "canal", "assunto", "atendente", "inicio", "primeira_resposta", "fechamento", "status", "nota"]
    with open(arquivo, "w", newline="", encoding="utf-8") as f:
        
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
    
        for i in range(1,501):
        
            writer.writerow(gerar_conversas(i))

if __name__ == "__main__":
    gerar_dados()