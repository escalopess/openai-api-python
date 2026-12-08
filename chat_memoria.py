from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()


envio = [
    {"role": "system", "content": "Eres un asistente de inteligencia artificial que responde preguntas de manera concisa y clara."}
]

pregunta = input("Escribe tu pregunta: ")

while pregunta != "salir":

    envio.append(
        {"role": "user", "content": pregunta}
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=envio,
        temperature=1
    )
    print(response.choices[0].message.content)
    print(response.usage.total_tokens)

    envio.append(
        {"role": "assistant", "content": response.choices[0].message.content}
    )

    pregunta = input("Escribe tu pregunta: ")