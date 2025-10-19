// Configuração da API
// Em produção, esta URL será substituída pela URL da Azure Function
const API_ENDPOINT = process.env.REACT_APP_API_URL || 'http://localhost:7071/api/chat';

// Elementos do DOM
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatForm = document.getElementById('chatForm');
const loadingIndicator = document.getElementById('loadingIndicator');

// Event listeners
chatForm.addEventListener('submit', sendMessage);

/**
 * Envia uma mensagem para o backend e exibe a resposta
 * @param {Event} event - Evento do formulário
 */
async function sendMessage(event) {
    event.preventDefault();

    const message = messageInput.value.trim();

    // Validação
    if (!message) {
        return;
    }

    // Desabilita o input e o botão
    messageInput.disabled = true;
    sendButton.disabled = true;
    loadingIndicator.style.display = 'flex';

    try {
        // Adiciona a mensagem do usuário ao chat
        addMessageToChat(message, 'user');

        // Limpa o input
        messageInput.value = '';

        // Envia a mensagem para o backend
        const response = await fetch(API_ENDPOINT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
            }),
        });

        // Verifica se a resposta foi bem-sucedida
        if (!response.ok) {
            throw new Error(`Erro na API: ${response.status} ${response.statusText}`);
        }

        // Processa a resposta
        const data = await response.json();

        // Adiciona a resposta do assistente ao chat
        if (data.response) {
            addMessageToChat(data.response, 'assistant');
        } else {
            addMessageToChat('Desculpe, não consegui processar sua pergunta. Tente novamente.', 'assistant');
        }
    } catch (error) {
        console.error('Erro ao enviar mensagem:', error);
        addMessageToChat(
            `Erro ao conectar com o servidor: ${error.message}. Certifique-se de que o backend está rodando.`,
            'assistant'
        );
    } finally {
        // Reabilita o input e o botão
        messageInput.disabled = false;
        sendButton.disabled = false;
        loadingIndicator.style.display = 'none';
        messageInput.focus();
    }
}

/**
 * Adiciona uma mensagem ao chat
 * @param {string} message - Conteúdo da mensagem
 * @param {string} sender - Tipo de remetente ('user' ou 'assistant')
 */
function addMessageToChat(message, sender) {
    const messageElement = document.createElement('div');
    messageElement.className = `message ${sender}-message`;

    const paragraphElement = document.createElement('p');
    paragraphElement.textContent = message;

    messageElement.appendChild(paragraphElement);
    chatMessages.appendChild(messageElement);

    // Scroll para a última mensagem
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Focus no input ao carregar a página
window.addEventListener('load', () => {
    messageInput.focus();
});

