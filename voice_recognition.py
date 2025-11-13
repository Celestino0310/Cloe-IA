import speech_recognition as sr

def recognize_speech():
    """
    Captura o áudio do microfone e converte para texto usando a biblioteca SpeechRecognition.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Ouvindo...")  # Indica que o assistente está ouvindo
        try:
            # Captura o áudio com limite de 5 segundos
            audio = recognizer.listen(source, timeout=5)
            # Converte o áudio para texto usando o Google Speech-to-Text
            text = recognizer.recognize_google(audio, language="pt-BR")
            print(f"Você disse: {text}")  # Mostra o texto reconhecido
            return text
        except sr.UnknownValueError:
            # Caso o áudio não seja entendido
            print("Não entendi o que você disse.")
            return None
        except sr.RequestError:
            # Caso ocorra um erro no serviço de reconhecimento de fala
            print("Erro no serviço de reconhecimento de fala.")
            return None
