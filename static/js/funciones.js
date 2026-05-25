// Función para el efecto de escritura (Typewriter)
function typeWriter(elemento, texto, velocidad = 15) {
    let i = 0;
    elemento.textContent = ""; // Limpiamos el texto inicial
    
    function escribir() {
        if (i < texto.length) {
            elemento.textContent += texto.charAt(i);
            i++;
            // Scroll automático mientras escribe para que no se pierda el texto
            const chatBox = document.getElementById('chat-box');
            chatBox.scrollTop = chatBox.scrollHeight;
            setTimeout(escribir, velocidad);
        }
    }
    escribir();
}

async function sendMessage() {
    const input = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const container = document.getElementById('main-container'); // ¡Asegúrate de que tu div tenga este ID!
    const texto = input.value.trim();

    if (texto !== "") {
        if (!container.classList.contains('chat-started')) {
            container.classList.add('chat-started');
            document.getElementById('welcome-message').style.display = 'none'; // Ocultas el saludo inicial
        }
        // 1. Mostrar mensaje del usuario
        const userDiv = document.createElement('div');
        userDiv.className = 'message user-message';
        userDiv.textContent = texto;
        chatBox.appendChild(userDiv);
        
        input.value = ""; 
        chatBox.scrollTop = chatBox.scrollHeight;

        // 2. Mostrar mensaje temporal de "pensando"
        const botDiv = document.createElement('div');
        botDiv.className = 'message bot-message';
        botDiv.textContent = "Sincronizando con satélites de la NASA...";
        chatBox.appendChild(botDiv);

        // 3. Llamada Real a Flask
        try {
            const response = await fetch('/preguntar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ pregunta: texto })
            });

            const data = await response.json();
            //Procesamos el Markdown a HTML
            const htmlRespuesta = marked.parse(data.respuesta);

            //Quitamos temporalmente el texto de "Analizando..."
            botDiv.innerHTML = "";
            //Aplicamos el efecto de escritura al texto LIMPIO (sin etiquetas)
            const textoLimpio = data.respuesta;
            
            // 4. Aplicamos el efecto de escritura a la respuesta
            botDiv.innerHTML = htmlRespuesta;
            
        } catch (error) {
            botDiv.textContent = "Error de comunicación con la base espacial.";
            console.error("Error:", error);
        }
    }
}

// Eventos para disparar la función
document.getElementById('send-btn').addEventListener('click', sendMessage);

document.getElementById('user-input').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});