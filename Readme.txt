AI Gateway API 

AI Gateway API is a backend service built with FastAPI that provides controlled access to AI text generation using Ollama and a credit-based API key system.

It allows developers to expose LLM capabilities while enforcing authentication and usage limits.

Features

AI text generation endpoint

API key authentication

Credit-based usage system

Automatic credit consumption per request

Local LLM execution via Ollama

RESTful architecture

Technologies Used

Python

FastAPI

Ollama

LLM (Mistral)

python-dotenv

How It Works

Each request must include a valid API key in the headers.

The system:

Validates the API key

Checks available credits

Deducts one credit

Generates the response using the LLM

Project Structure
ai-gateway-api/
│
├── main.py
├── .env
└── README.md

Setup
1. Install dependencies
pip install fastapi uvicorn ollama python-dotenv

2. Install Ollama and pull a model
ollama pull mistral

3. Create .env file
API_KEY=your-secret-api-key

4. Run the server
uvicorn main:app --reload


Server will be available at:

http://127.0.0.1:8000

API Endpoint
Generate AI response
POST /generate
Headers:
x-api-key: your-secret-api-key


Query parameter:

prompt=Explain what FastAPI is

Example Response
{
  "response": "FastAPI is a modern Python framework for building APIs..."
}

Error Handling
Status	Meaning
401	Invalid API key
403	No credits remaining
Use Cases

AI SaaS backend

Internal AI tools

LLM gateways

API monetization

Microservices architecture

Usage-controlled AI services

Future Improvements

Persistent database for users and credits

Rate limiting

Token-based billing

Multiple models

Request logging

Docker deployment

Admin dashboard

Author

Luis Fernando Agamez
Software Engineer

🔗 LinkedIn: https://www.linkedin.com/in/luis-fernando-agamez-44383b267/

🌐 Portfolio: https://darkblade1995.github.io/mi-portafolio/

📺 YouTube: https://www.youtube.com/@ProgramandoconLucho