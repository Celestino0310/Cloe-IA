import tkinter as tk  # Importa o tkinter para a interface gráfica
from tkinter import filedialog  # Importa o filedialog para selecionar arquivos
from voice_recognition import recognize_speech
from actions import speak
from memory import salvar_pergunta_resposta, buscar_resposta
from ai_interaction import chat_with_ai
from image_recognition import tratar_input_multimodal  # Importa a função para interação multimodal

def main():
    """
    Função principal que executa o loop de interação com o assistente virtual.
    """
    print(f"Olá, eu sou Cloe! Vamos conversar.")  # Mensagem inicial
    speak("Olá, eu sou Cloe, sua assistente. Vamos conversar!")  # Fala inicial

    while True:
        user_input = recognize_speech()  # Captura a fala do usuário
        print(f"Você disse: {user_input}")  # Depuração: Verifica o que o usuário falou
        
        # Se não houver entrada, reinicia o loop
        if user_input is None:
            continue

        # Se o usuário disser "sair", encerra o programa
        if user_input.lower() == "sair":
            print(f"Encerrando a conversa.")
            speak("Encerrando a conversa. Até logo!")
            break

        # Pergunta do usuário sobre imagem
        if "foto" in user_input.lower() or "imagem" in user_input.lower():
            print("Por favor, carregue a imagem.")
            speak("Por favor, carregue a imagem.")
            
            # Usando Tkinter para abrir uma janela de seleção de arquivo
            root = tk.Tk()
            root.withdraw()  # Oculta a janela principal
            file_path = filedialog.askopenfilename()  # Mostra a janela de seleção de arquivo
            
            print(f"Arquivo selecionado: {file_path}")  # Depuração: Verifica o arquivo selecionado

            if file_path:
                resposta = tratar_input_multimodal(file_path, user_input)  # Processa a imagem com a pergunta
                print(f"Cloe: {resposta}")
                speak(resposta)
                continue
        
        # Se não for uma questão de imagem, tenta buscar a resposta da memória ou chama a IA
        response = buscar_resposta(user_input)
        if response == "Desculpe, não sei responder isso.":
            response = chat_with_ai(user_input)
        
        # Exibe e fala a resposta
        print(f"Cloe: {response}")
        speak(response)

        # Salva a interação (pergunta e resposta) na memória
        salvar_pergunta_resposta(user_input, response)

if __name__ == "__main__":
    main()
