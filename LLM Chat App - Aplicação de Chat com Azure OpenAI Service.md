# LLM Chat App - Aplicação de Chat com Azure OpenAI Service

Uma aplicação web simples e escalável de chat com Large Language Models (LLMs), construída com arquitetura serverless no Microsoft Azure. Esta aplicação demonstra como integrar o Azure OpenAI Service com um frontend estático e um backend serverless, mantendo baixos custos e alta segurança.

## 🎯 Características

*   **Interface de Chat Simples**: Frontend responsivo e intuitivo em HTML, CSS e JavaScript.
*   **Backend Serverless**: Azure Functions em Python para processar requisições e comunicar com o Azure OpenAI Service.
*   **Integração com LLM**: Utiliza o Azure OpenAI Service para processar perguntas e gerar respostas.
*   **Arquitetura Escalável**: Serverless, paga conforme o uso, ideal para aplicações com tráfego variável.
*   **Segurança Integrada**: Chaves de API armazenadas com segurança, CORS configurado, validação de entrada.
*   **Deployment Automatizado**: Integração com GitHub para CI/CD automático.

## 📋 Pré-requisitos

*   Conta ativa do Azure com assinatura válida.
*   Acesso ao Azure OpenAI Service.
*   Git instalado e conhecimento básico de Git/GitHub.
*   Azure CLI e Azure Functions Core Tools instalados.
*   Python 3.8+ para desenvolvimento local.

## 🚀 Início Rápido

### 1. Clone ou Baixe o Repositório

```bash
git clone https://github.com/seu-usuario/llm-chat-app.git
cd llm-chat-app
```

### 2. Configure o Ambiente Local

Consulte o [Guia de Documentação](docs/DOCUMENTATION.md) para instruções detalhadas sobre como configurar o ambiente local e testar a aplicação.

### 3. Configure o Azure

Siga o [Guia Completo de Deployment no Azure](docs/DEPLOYMENT_GUIDE.md) para:
*   Criar e configurar o Azure OpenAI Service.
*   Implantar a Azure Function.
*   Criar e configurar o Azure Static Web App.

### 4. Implante sua Aplicação

Após seguir o guia de deployment, sua aplicação estará acessível através da URL do Azure Static Web App.

## 📚 Documentação

*   **[DOCUMENTATION.md](docs/DOCUMENTATION.md)**: Guia completo sobre a arquitetura, configuração local e considerações de segurança.
*   **[GIT_GITHUB_GUIDE.md](docs/GIT_GITHUB_GUIDE.md)**: Guia passo a passo para usar Git e GitHub.
*   **[DEPLOYMENT_GUIDE.md](docs/DEPLOYMENT_GUIDE.md)**: Guia detalhado para deployment no Azure.

## 🏗️ Estrutura do Projeto

```
llm-chat-app/
├── frontend/
│   ├── index.html          # Interface HTML da aplicação
│   ├── styles.css          # Estilos CSS
│   └── script.js           # Lógica do frontend em JavaScript
├── backend/
│   ├── function_app.py     # Código da Azure Function
│   ├── requirements.txt     # Dependências Python
│   ├── local.settings.json  # Configurações locais (não versionado)
│   └── .env.example        # Exemplo de variáveis de ambiente
├── docs/
│   ├── DOCUMENTATION.md    # Documentação principal
│   ├── GIT_GITHUB_GUIDE.md # Guia de Git e GitHub
│   └── DEPLOYMENT_GUIDE.md # Guia de deployment
├── .gitignore             # Arquivos ignorados pelo Git
├── package.json           # Metadados do projeto
└── README.md             # Este arquivo
```

## 🔒 Segurança

Esta aplicação implementa várias práticas de segurança:

*   **Chaves de API Protegidas**: Armazenadas como variáveis de ambiente no Azure, não expostas no frontend.
*   **Validação de Entrada**: O backend valida e sanitiza todas as entradas do usuário.
*   **CORS Configurado**: Apenas o domínio do frontend pode fazer requisições ao backend.
*   **HTTPS Obrigatório**: Todas as comunicações são criptografadas.
*   **Mitigação de Injeção de Prompt**: Prompts de sistema robustos e validação de saída.

Para mais detalhes, consulte a seção de Considerações de Segurança no [DOCUMENTATION.md](docs/DOCUMENTATION.md).

## 💰 Custos

*   **Azure Static Web App**: Gratuito (tier Free).
*   **Azure Functions**: Gratuito (250.000 execuções/mês no tier Consumption).
*   **Azure OpenAI Service**: Pagamento conforme o uso (baseado em tokens processados).

Para uma aplicação de teste/hobby com uso moderado, os custos podem ser mínimos ou inexistentes.

## 🛠️ Desenvolvimento Local

Para desenvolver localmente:

```bash
# Terminal 1: Inicie o backend
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
func start

# Terminal 2: Inicie o frontend
cd frontend
python3 -m http.server 8000
```

Acesse `http://localhost:8000` no seu navegador.

## 📝 Contribuindo

Este é um projeto educacional. Sinta-se livre para fazer fork, modificar e usar como base para seus próprios projetos.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 📞 Suporte

Para dúvidas ou problemas, consulte a documentação nos arquivos `docs/` ou abra uma issue no GitHub.

---

**Desenvolvido com ❤️ para profissionais de segurança cibernética que desejam entender aplicações de IA na nuvem.**

