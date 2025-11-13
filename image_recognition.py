# project_folder/image_recognition/image_processing.py
import cv2
import pytesseract
from actions import speak
from ai_interaction import chat_with_ai

# Função para capturar e analisar a imagem
def reconhecer_imagem(imagem_path):
    # Carrega a imagem usando o OpenCV
    img = cv2.imread(imagem_path)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Usando pytesseract para fazer OCR (Reconhecimento de Texto) na imagem
    texto_extraido = pytesseract.image_to_string(img_rgb)

    return texto_extraido  # Retorna o texto ou descrição extraída da imagem

# Função para tratar o input multimodal (imagem + pergunta)
def tratar_input_multimodal(imagem_path, pergunta):
    # Primeiro, tentar identificar objetos ou texto na imagem
    descricao_imagem = reconhecer_imagem(imagem_path)
    
    # Se algum texto for identificado na imagem, combine com a pergunta
    if descricao_imagem:
        resposta_imagem = f"A imagem contém: {descricao_imagem}"
        speak(resposta_imagem)
        return resposta_imagem
    else:
        # Caso não tenha sido possível identificar algo na imagem, use a IA
        response = chat_with_ai(pergunta)
        speak(response)
        return response
