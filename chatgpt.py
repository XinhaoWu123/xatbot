from openai import OpenAI
import os

API_KEY = os.getenv("OPENAI_API_KEY") 
MODEL = "gpt-3.5-turbo"
ROL_SISTEMA = "Eres un asistente útil y conciso."
TEMPERATURA = 0.7
client = OpenAI(api_key=API_KEY)

mensajes = [{"role": "system", "content": ROL_SISTEMA}]

print(" Asistente iniciado. Escribe 'salir' para terminar.")
while True:
    try:
        user_input = input("\033[94mTú:\033[0m ")
        if user_input.lower() in ["salir", "exit", "quit"]:
            print("\033[93mSesión finalizada.\033[0m")
            break
        mensajes.append({"role": "user", "content": user_input})
        respuesta = client.chat.completions.create(
            model=MODEL,
            messages=mensajes,
            temperature=TEMPERATURA
        )
        respuesta_texto = respuesta.choices[0].message.content.strip()
        print(f"\033[92mAsistente:\033[0m {respuesta_texto}\n")
        mensajes.append({"role": "assistant", "content": respuesta_texto})
    except Exception as e:
        print(f"\033[91mError:\033[0m {e}")
