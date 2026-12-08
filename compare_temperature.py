from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()

temperaturas = [0, 1, 2]

pregunta = input("Necesitas unos nombres para... Escribe: ")
while pregunta != "salir":
    envio = [
        {"role": "system", "content": "Tu objetivo es responder con un nombre para lo que se solicita, sin explicaciones."},
        {"role": "user", "content": pregunta}
    ]
    for temp in temperaturas:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=envio,
            temperature=temp
        )
        print(temp, response.choices[0].message.content)
    pregunta = input("Necesitas unos nombres para... Escribe: ")