from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

historico = []

print("🤖 Chatbot IA - Digite 'sair' para encerrar")
print("-" * 40)

while True:
    pergunta = input("Você: ")
    
    if pergunta.lower() == "sair":
        print("Chatbot: Até logo!")
        break
    
    if pergunta.strip() == "":
        continue
    
    historico.append({"role": "user", "content": pergunta})
    
    resposta = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=historico
    )
    
    mensagem = resposta.choices[0].message.content
    historico.append({"role": "assistant", "content": mensagem})
    
    print(f"Chatbot: {mensagem}")
    print("-" * 40)