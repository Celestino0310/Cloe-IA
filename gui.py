import tkinter as tk  # Importa a biblioteca Tkinter para a criação da interface gráfica
from actions import speak  # Importa a função 'speak' para que a IA fale a resposta
from ai_interaction import chat_with_ai  # Importa a função 'chat_with_ai' para interagir com a IA

# Função que envia a mensagem do usuário e recebe a resposta da IA
def send_message():
    user_input = entry.get()  # Obtém o texto digitado pelo usuário no campo de entrada
    if user_input:  # Verifica se o usuário digitou algo
        chat_output.insert(tk.END, f"Você: {user_input}\n")  # Exibe a mensagem do usuário na área de chat
        response = chat_with_ai(user_input)  # Envia a mensagem para a IA e recebe a resposta
        chat_output.insert(tk.END, f"Cloe: {response}\n\n")  # Exibe a resposta da IA no chat
        speak(response)  # A IA fala a resposta utilizando a função 'speak'
        entry.delete(0, tk.END)  # Limpa o campo de entrada após o envio da mensagem

# Criação da interface gráfica
root = tk.Tk()  # Cria uma instância da janela principal
root.title("Assistente Cloe")  # Define o título da janela
root.geometry("400x500")  # Define o tamanho da janela (largura x altura)

# Área de exibição do chat (onde as mensagens do usuário e da IA serão mostradas)
chat_output = tk.Text(root, wrap=tk.WORD)  # Cria um widget de texto para o chat
chat_output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)  # Adiciona o widget à janela com um preenchimento ao redor

# Campo de entrada de texto onde o usuário digita a mensagem
entry = tk.Entry(root)  # Cria o campo de entrada
entry.pack(padx=10, pady=5, fill=tk.X)  # Adiciona o campo de entrada à janela

# Botão para enviar a mensagem
send_button = tk.Button(root, text="Enviar", command=send_message)  # Cria o botão 'Enviar', que chama a função 'send_message' quando pressionado
send_button.pack(pady=5)  # Adiciona o botão à janela com um pequeno espaço vertical

# Inicia o loop principal da interface gráfica, aguardando interações do usuário
root.mainloop()




#função mais inutil até agora mais é bonitinho então vou deixar mais tarde eu tiro 