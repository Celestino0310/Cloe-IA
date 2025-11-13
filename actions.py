import pyttsx3

# Inicializa o mecanismo de síntese de voz
engine = pyttsx3.init()

# Define propriedades da voz (velocidade e volume)
engine.setProperty("rate", 150)  # Velocidade da fala
engine.setProperty("volume", 1.0)  # Volume máximo

def speak(text):
    """
    Converte texto em fala e reproduz o áudio.
    """
    engine.say(text)  # Prepara o texto para ser falado
    engine.runAndWait()  # Executa a fala
