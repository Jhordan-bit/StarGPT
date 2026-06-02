StarGPT es una IA hecha para brindar informacion y responder preguntas sobre astronomia y el espacio.

Esta establecida sobre Flask como base y archivo principal de funcionamiento,junto a HTML,CSS y JS para los procedimientos.
Cuenta con una API integrada a la pagina de la NASA para brindar datos en tiempo real y utiliza el formato JSON para el manejo de datos.

Aun se encuentra en fase de desarrollo,no cuenta con una base de datos para almacenar los chats y tampoco cuenta con la funcion de brindar imagenes
en caso de que el usuario las solicite,sin embargo,cuenta completamente con la funcion de asesorar al usuario en las dudas que el tenga sobre el
espacio o cualquier tema relacionado a ello.

Arbol:
├─────STARGPT
├───datos
│   └───__pycache__
├───static
│   ├───css
│   └───js
└───templates

Instalación y Ejecución
Sigue estos pasos para clonar el proyecto y ejecutarlo en tu entorno local:

Requisitos Previos
Tener instalado Python 3.10 o superior.

Contar con una clave de acceso (API Key) de la NASA.

Pasos para Configurar el Proyecto
Clonar el repositorio:

Bash
git clone https://github.com/tu-usuario/STARGPT.git
cd STARGPT
Crear el entorno virtual (Recomendado):
En Windows:

Bash
python -m venv venv
.\venv\Scripts\activate
En macOS / Linux:

Bash
python3 -m venv venv
source venv/bin/activate
Instalar las dependencias necesarias:

Bash
pip install flask requests python-dotenv
(Nota: Si ya generaste tu archivo de dependencias, puedes usar en su lugar: pip install -r requirements.txt)

Configurar las credenciales (Variables de Entorno):
Crea un archivo llamado .env en la raíz del proyecto y añade tu llave de la NASA:

Code snippet
FLASK_APP=app.py
FLASK_ENV=development
NASA_API_KEY=tu_api_key_aqui
Iniciar el servidor local:

Bash
flask run

Una vez ejecutado, abre tu navegador e ingresa a: http://127.0.0.1:5000
