from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client = OpenAI()

envio = [
    {"role": "system", "content": "Respondes solo con el nombre, sin explicaciones."},
    {"role": "user", "content": "Inventa un nombre para un cafeteria"}
]

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=envio,
    temperature=1
)
print(response)