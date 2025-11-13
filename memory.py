import sqlite3

# Conexão com o banco de dados
conn = sqlite3.connect('memory.db')  # Cria o arquivo 'memory.db'
cursor = conn.cursor()

# Cria a tabela para armazenar perguntas e respostas
cursor.execute('''
    CREATE TABLE IF NOT EXISTS memoria (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pergunta TEXT NOT NULL,
        resposta TEXT NOT NULL
    )
''')
conn.commit()

# Função para salvar uma pergunta e resposta no banco
def salvar_pergunta_resposta(pergunta, resposta):
    cursor.execute("INSERT INTO memoria (pergunta, resposta) VALUES (?, ?)", (pergunta, resposta))
    conn.commit()

# Função para buscar a resposta de uma pergunta
def buscar_resposta(pergunta):
    # Pesquisa por perguntas que contenham o texto fornecido (busca parcial)
    cursor.execute("SELECT resposta FROM memoria WHERE pergunta LIKE ?", ('%' + pergunta + '%',))
    resultado = cursor.fetchone()
    return resultado[0] if resultado else "Desculpe, não sei responder isso."

# # Teste: Salvando e buscando informações
# # Salvando uma pergunta e resposta
# salvar_pergunta_resposta("Qual é o seu nome?", "Meu nome é Cloe.")
# salvar_pergunta_resposta("Como você está?", "Estou bem, obrigada por perguntar!")
# salvar_pergunta_resposta("Quem é seu criador?", "É o meu Mestre Mister e o Mestre Celsos!")


# # Buscando respostas
# print(buscar_resposta("Qual é o seu nome?"))  # Saída: Meu nome é Cloe.
# print(buscar_resposta("Como você está?"))  # Saída: Estou bem, obrigada por perguntar!
# print(buscar_resposta("Onde você mora?"))  # Saída: Desculpe, não sei responder isso.
# print(buscar_resposta("Quem é seu criador?")) #Saida : É o meu Mestre Mister e o Mestre Celsos!
