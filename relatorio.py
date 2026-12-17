import sqlite3


def atendimentos_hora(cursor):
    cursor.execute(""" SELECT CAST(STRFTIME('%H',inicio) AS INTEGER) AS Hora,COUNT(*) AS Quantidade
                       FROM conversas
                       GROUP BY CAST(STRFTIME('%H',inicio) AS INTEGER)
                       ORDER BY Hora DESC""")


    print("Conversas por hora\n")
    print(f"{'Hora':<10}  {'Quantidade':<15}")
    for hora,quantidade in cursor.fetchall():
        print(f"{hora:<10}  {quantidade:>5}")

    print()

def tempo_medio_resposta(cursor):
    cursor.execute(""" SELECT canal, ROUND(AVG((JULIANDAY(primeira_resposta) - JULIANDAY(inicio)) *1440),2) AS TempoMedio
                       FROM conversas
                       GROUP BY canal """)



    print("Tempo médio da primeira resposta por canal (minutos)\n")
    print(f"{'Canal':<15}  {'Tempo Medio':<10}")
    for canal,tempo_medio in cursor.fetchall():
        print(f"{canal:<15}  {tempo_medio:<10}")

    print()

def quantidade_conversas_por_assuntos(cursor):
    cursor.execute(""" SELECT assunto, COUNT(*) AS Quantidade
                       FROM conversas
                       GROUP BY assunto
                       ORDER BY Quantidade DESC """)

    print("Quantidade de conversas por assunto\n")
    print(f"{'Assunto':<25}  {'Quantidade':>15}")
    for assunto,quantidade in cursor.fetchall():
        print(f"{assunto:<25}  {quantidade:>10}")

    print()
def taxa_resolucao_atendente(cursor):
    cursor.execute(""" SELECT atendente, COUNT(*) AS TotalConversas,
                              SUM(
                                   CASE
                                       WHEN status = 'resolvida' THEN 1
                                       ELSE 0
                                   END
                              ) AS TotalResolvidas,
                               ROUND(AVG(
                                   CASE
                                       WHEN status = 'resolvida' THEN 1
                                       ELSE 0
                                   END
                                   ) * 100.0 ,2) AS TaxaResolucao
                       FROM conversas
                       GROUP BY atendente """)



    print("Taxa de resolução por atendente\n")
    print(f"{'Atendente':<20} {'Conversas totais':<25} {'Conversas resolvidas':<25} {'Taxa de resolucao':<10}")
    for atendente, total_conversas, total_resolvidas, taxa_resolucao in cursor.fetchall():
        print(f"{atendente:<20}  {total_conversas:>5} {total_resolvidas:>30} {taxa_resolucao:>25}")
    print()

def satisfacao_media(cursor):
    cursor.execute(""" SELECT assunto, ROUND(AVG(nota),2) AS MediaSatisfacao
                       FROM conversas
                       GROUP BY assunto
                       ORDER BY AVG(nota) DESC """)



    print("Média de satisfação\n")

    print(f"{'Assunto':<10} {'Satisfação média':>35}")
    for assunto, media_satisfacao in cursor.fetchall():
        print(f"{assunto:<25}  {media_satisfacao:>10}")

    print()

def main():
    conexao = sqlite3.connect("atendimentos.db")
    cursor = conexao.cursor()

    print(f"{'=' * 30}")
    print("RELATÓRIO DE ATENDIMENTO")
    print(f"{'=' * 30}\n")
    atendimentos_hora(cursor)
    tempo_medio_resposta(cursor)
    quantidade_conversas_por_assuntos(cursor)
    taxa_resolucao_atendente(cursor)
    satisfacao_media(cursor)
    conexao.close()



if __name__ == "__main__":
    main()