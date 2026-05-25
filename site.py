from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv
# Importamos la función desde tu módulo en la carpeta 'datos'
from datos.nasa import consultar_nasa_tecnico

# Carga las variables del archivo .env
load_dotenv()  

# Configuración de seguridad para la API Key
GENAI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GENAI_API_KEY)

app = Flask(__name__)

# Configuramos el modelo de Gemini
# Usa el nombre exacto de la IA
model = genai.GenerativeModel('models/gemini-3.1-flash-lite')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/preguntar', methods=['POST'])
def preguntar():
    datos = request.json
    pregunta_usuario = datos.get("pregunta", "")

    if not pregunta_usuario:
        return jsonify({"respuesta": "Por favor, escribe algo, explorador."})

    # 1. Obtenemos datos "reales" de la NASA usando la función importada
    contexto_nasa = consultar_nasa_tecnico(pregunta_usuario)

    # 2. Creamos el PROMPT estructurado
    prompt = f"""
    Eres StarGPT, un Sistema de Navegación Estelar avanzado y épico.
    Tu objetivo es ayudar a exploradores espaciales con información profunda y científica.
    
    DATOS TÉCNICOS DE LA NASA (Usa esto si es relevante):
    {contexto_nasa}
    
    PREGUNTA DEL EXPLORADOR:
    {pregunta_usuario}
    
    INSTRUCCIONES:
    - Responde en español de forma inspiradora y profesional.
    - Si la información de la NASA está en inglés, tradúcela y mézclala con tus conocimientos.
    - No des respuestas cortas; sé detallado pero no aburrido.
    """

    try:
        # 3. Generamos la respuesta con la IA
        resultado = model.generate_content(prompt)
        respuesta_final = resultado.text
    except Exception as e:
        print(f"Error con Gemini: {e}")
        respuesta_final = "Hubo un error en mi núcleo de IA. Intenta reiniciar los motores."

    return jsonify({"respuesta": respuesta_final})

if __name__ == '__main__':
    app.run(debug=True)