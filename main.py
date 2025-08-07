from flask import Flask, render_template, request
from openai import OpenAI
from dotenv import load_dotenv
import os

# Cargar variables de entorno desde .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Crear cliente de OpenAI
client = OpenAI(api_key=api_key)

# Iniciar Flask
app = Flask(__name__)

# Ruta principal ("/") para mostrar y procesar el formulario
@app.route("/", methods=["GET", "POST"])
def index():
    respuesta = ""  # variable para guardar la respuesta
    if request.method == "POST":
        pregunta = request.form["pregunta"]  # capturar lo que el usuario escribió
        chat = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Eres un asistente útil que genera multiples enlaces teniendo en cuenta reseñas, calidad y precio,vdonde realizar compras de un producto ."},
                {"role": "user", "content": pregunta}
            ]
        )
        # Guardar la respuesta generada
        respuesta = chat.choices[0].message.content
    return render_template("index.html", respuesta=respuesta)

# Ejecutar la app
if __name__ == "__main__":
    app.run(debug=True)
