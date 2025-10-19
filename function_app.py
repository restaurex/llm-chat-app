"""
Azure Function para processar mensagens de chat com Azure OpenAI Service

Esta função recebe uma mensagem do usuário e a envia para o Azure OpenAI Service,
retornando a resposta gerada pelo modelo de linguagem.
"""

import azure.functions as func
import json
import os
import logging
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential

# Configuração de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Inicializa a aplicação Azure Functions
app = func.FunctionApp()

# Configurações do Azure OpenAI Service
# Estas variáveis devem ser configuradas no Azure Key Vault ou como variáveis de ambiente
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-35-turbo")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2023-05-15")

# Inicializa o cliente do Azure OpenAI
def get_openai_client():
    """
    Cria e retorna uma instância do cliente Azure OpenAI.
    Utiliza a chave de API configurada nas variáveis de ambiente.
    """
    if not AZURE_OPENAI_ENDPOINT or not AZURE_OPENAI_API_KEY:
        raise ValueError(
            "AZURE_OPENAI_ENDPOINT e AZURE_OPENAI_API_KEY devem ser configurados"
        )
    
    return AzureOpenAI(
        api_key=AZURE_OPENAI_API_KEY,
        api_version=AZURE_OPENAI_API_VERSION,
        azure_endpoint=AZURE_OPENAI_ENDPOINT
    )


@app.function_name(name="chat")
@app.route(route="chat", methods=["POST"])
def chat_handler(req: func.HttpRequest) -> func.HttpResponse:
    """
    Manipulador HTTP para processar mensagens de chat.
    
    Esperado:
        JSON com a seguinte estrutura:
        {
            "message": "Sua pergunta aqui"
        }
    
    Retorna:
        JSON com a resposta do modelo de linguagem:
        {
            "response": "Resposta gerada pelo modelo"
        }
    """
    
    try:
        # Extrai a mensagem do corpo da requisição
        req_body = req.get_json()
        user_message = req_body.get("message", "").strip()

        # Validação da mensagem
        if not user_message:
            return func.HttpResponse(
                json.dumps({"error": "Mensagem vazia"}),
                status_code=400,
                mimetype="application/json"
            )

        # Limita o tamanho da mensagem para evitar abuso
        if len(user_message) > 2000:
            return func.HttpResponse(
                json.dumps({"error": "Mensagem muito longa (máximo 2000 caracteres)"}),
                status_code=400,
                mimetype="application/json"
            )

        logger.info(f"Mensagem recebida: {user_message[:100]}...")

        # Obtém o cliente do Azure OpenAI
        client = get_openai_client()

        # Cria a requisição para o Azure OpenAI Service
        # O sistema prompt define o comportamento do assistente
        response = client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Você é um assistente de IA útil e amigável. "
                        "Responda perguntas sobre conhecimentos gerais de forma clara e concisa. "
                        "Se não souber a resposta, seja honesto e sugira fontes de informação."
                    )
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            max_tokens=1000,
            temperature=0.7
        )

        # Extrai a resposta do modelo
        assistant_response = response.choices[0].message.content

        logger.info("Resposta gerada com sucesso")

        # Retorna a resposta
        return func.HttpResponse(
            json.dumps({"response": assistant_response}),
            status_code=200,
            mimetype="application/json"
        )

    except ValueError as ve:
        logger.error(f"Erro de configuração: {str(ve)}")
        return func.HttpResponse(
            json.dumps({"error": "Erro de configuração do servidor"}),
            status_code=500,
            mimetype="application/json"
        )
    except json.JSONDecodeError:
        logger.error("Erro ao decodificar JSON da requisição")
        return func.HttpResponse(
            json.dumps({"error": "Formato de requisição inválido"}),
            status_code=400,
            mimetype="application/json"
        )
    except Exception as e:
        logger.error(f"Erro ao processar mensagem: {str(e)}")
        return func.HttpResponse(
            json.dumps({"error": f"Erro ao processar mensagem: {str(e)}"}),
            status_code=500,
            mimetype="application/json"
        )

