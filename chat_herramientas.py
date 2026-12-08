from dotenv import load_dotenv
from openai import OpenAI
from datetime import datetime
load_dotenv()
client = OpenAI()


from datetime import datetime

def obtener_hora():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

herramientas = [
    {
        "type": "function",
        "function": {
            "name": "obtener_hora",
            "description": "Devuelve la fecha y hora actual",
            "parameters": {"type": "object", "properties": {}}
        }
    }
]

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
        temperature=1,
        tools=herramientas
    )

    if response.choices[0].message.tool_calls:
        envio.append(response.choices[0].message)

        resultado = obtener_hora()

        envio.append(
            {"role": "tool", "tool_call_id": response.choices[0].message.tool_calls[0].id, "content": resultado}
        )

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=envio,
            temperature=1,
            tools=herramientas
        )

    print(response.choices[0].message.content)
    print("Llamadas a herramientas: ", response.choices[0].message.tool_calls)
    print("Tokens utilizados: ", response.usage.total_tokens)

    envio.append(
        {"role": "assistant", "content": response.choices[0].message.content}
    )

    pregunta = input("Escribe tu pregunta: ")