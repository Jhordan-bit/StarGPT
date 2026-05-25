# datos/consultas.py
import requests

def consultar_nasa_tecnico(tema):
    url = f"https://images-api.nasa.gov/search?q={tema}&media_type=image"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        items = data.get('collection', {}).get('items', [])
        if items:
            return items[0]['data'][0]['description']
        return "No hay datos adicionales en los archivos de la NASA."
    except:
        return "Error de conexión con los servidores de la NASA."