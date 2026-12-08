from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()


pregunta = input("Escribe tu pregunta: ")
while pregunta != "salir":
    envio = [
        {"role": "system", "content": "Eres un asistente de inteligencia artificial que responde preguntas de manera concisa y clara."},
        {"role": "user", "content": pregunta}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=envio,
        temperature=1
    )
    print(response.choices[0].message.content)
    print(response.usage.total_tokens)
    print(response.choices[0].finish_reason)
    pregunta = input("Escribe tu pregunta: ")