from openai import OpenAI

# Configura a API para se comunicar com o OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",  # URL base do OpenRouter
    api_key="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"  # Substitua pela sua chave API
)

def chat_with_ai(user_input):
    """
    Envia uma mensagem para a IA e recebe uma resposta.
    """
    try:
        # Cria uma interação com o modelo GPT
        completion = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",  # Modelo utilizado
            messages=[
                {
                    "role": "user",  # Define o papel do emissor da mensagem
                    "content": user_input  # Envia a mensagem do usuário
                }
            ]
        )
        # Retorna a resposta da IA
        return completion.choices[0].message.content
    except Exception as e:
        # Captura e exibe qualquer erro que ocorrer
        print("Erro na interação com a IA:", e)
        return "Desculpe, ocorreu um erro ao processar sua solicitação."
