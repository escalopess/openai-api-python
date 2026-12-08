# OpenAI API en Python

Mis primeros pasos con la API de OpenAI, siguiendo el proyecto de [roadmap.sh](https://roadmap.sh/projects/openai-api-python).

## Archivos

- `first_call.py` → primera llamada a la API
- `chat.py` → chat en bucle (sin memoria)
- `compare_temperature.py` → misma pregunta con temperature 0, 1 y 2
- `chat_memoria.py` → chat que recuerda la conversación
- `chat_herramientas.py` → chat con memoria que puede usar una herramienta (consultar la hora)

## Cómo usarlo

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openai python-dotenv
```

Crea un `.env` con `OPENAI_API_KEY=tu_clave` y ejecuta cualquier archivo, por ejemplo `python chat_memoria.py`. Escribe `salir` para terminar.
