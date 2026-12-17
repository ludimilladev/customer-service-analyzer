# Analisador de Atendimento

Pipeline em Python e SQL que gera, armazena e analisa conversas de
atendimento ao cliente para responder perguntas de negócio.

## O problema

Empresas que atendem clientes por vários canais (WhatsApp, Instagram,
e-mail, site) acumulam milhares de conversas, mas muitas vezes não sabem
onde está o gargalo: em que horários o atendimento sobrecarrega, quanto
tempo o cliente espera pela primeira resposta e quais assuntos geram
mais demanda. Este projeto simula esse cenário e transforma os dados
brutos em respostas.

> Os dados são **fictícios**, gerados por script.

## Como funciona

1. `gerar_dados.py` cria 500 conversas fictícias em `data/conversas.csv`.
2. `carregar_dados.py` carrega o CSV em um banco SQLite.
3. Consultas SQL respondem às perguntas de negócio.
4. Um relatório mostra os resultados.

## Tecnologias

Python 3, SQLite, SQL.

## Como rodar

```bash
git clone https://github.com/ludimilladev/customer-service-analyzer.git
cd customer-service-analyzer
python3 gerar_dados.py
python3 carregar_dados.py
python3 relatorio.py
```

## Perguntas que o projeto responde

- [X] Quais são os horários de pico?
- [X] Qual o tempo médio da primeira resposta por canal?
- [X] Quais assuntos mais geram conversas?
- [X] Qual a taxa de resolução por atendente?
- [X] Qual a nota média de satisfação por assunto?

## Decisões do projeto

- **Horário de pico:** os horários de início são sorteados com pesos
  (`random.choices`), concentrando as conversas no horário comercial.
- **Reprodutibilidade:** uso de `random.seed` e data-base fixa para que o
  CSV seja sempre o mesmo.

## Status

- [x] Gerador de dados
- [X] Carga no banco
- [X] Consultas SQL
- [X] Relatório