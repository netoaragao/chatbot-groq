# 🤖 Chatbot IA com Groq

Chatbot de terminal desenvolvido em Python utilizando a API da Groq
com o modelo LLaMA 3.3 70B. O chatbot mantém histórico da conversa
durante a sessão.

## 🚀 Tecnologias utilizadas

- Python 3.12
- [Groq API](https://console.groq.com)
- LLaMA 3.3 70B
- python-dotenv

## ⚙️ Como rodar o projeto

### 1. Clone o repositório
git clone https://github.com/netoaragao/chatbot-groq.git
cd chatbot-groq

### 2. Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate

### 3. Instale as dependências
pip install groq python-dotenv

### 4. Configure sua chave API
Crie um arquivo .env na raiz do projeto:
GROQ_API_KEY=sua_chave_aqui

### 5. Rode o chatbot
python chatbot.py

## 💡 Funcionalidades

- Conversa em linguagem natural
- Histórico de mensagens durante a sessão
- Chave API protegida via variável de ambiente

## 👨‍💻 Autor

Manoel Neto — [LinkedIn](https://linkedin.com/in/manoel-gomes-aragão-neto-028476287)