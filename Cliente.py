import requests
import random
from datetime import datetime

URL_SERVIDOR = "http://localhost:5000/logs"
TOKEN = "TOKEN_123" # Token válido para el ServicioA, según lo definido en el servidor

SERVICIOS = ["CarritoCompras", "Autenticacion", "PasarelaPagos"]
NIVELES = ["INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL"]
MENSAJES = [
    "Usuario logueado exitosamente",
    "Fallo al conectar con la base de datos",
    "El meme no se pudo renderizar",
    "Se acabo la memoria RAM",
    "Transacción completada"
]
# Random elegirá un servicio, nivel de severidad y mensaje para cada log generado.
def generar_log_falso(): 
    return {
        "timestamp": datetime.now().isoformat(), # El formato ISO es común para timestamps en APIs
        "service": random.choice(SERVICIOS), 
        "severity": random.choice(NIVELES),
        "message": random.choice(MENSAJES)
    }

def enviar_logs(cantidad=1):
    # Preparamos el Header con la autorización
    headers = {  # Aquí es donde se incluye el token de autenticación en el header de la petición
        "Authorization": f"Token {TOKEN}", # Incluimos el token en el header de autorización
        "Content-Type": "application/json" # Se indica que el cuerpo de la petición es JSON
    }

    # Generamos una lista de logs
    logs_a_enviar = [generar_log_falso() for _ in range(cantidad)]

    print(f"Enviando {cantidad} logs al servidor...")
    
    try:
        # Hacemos la petición POST
        respuesta = requests.post(URL_SERVIDOR, json=logs_a_enviar, headers=headers)
        
        # Imprimimos la respuesta del servidor (sea éxito o el error "Quién sos, bro?")
        print(f"Status Code: {respuesta.status_code}")
        print(f"Respuesta: {respuesta.json()}")
    except Exception as e:
        print(f"El servidor está caído o explotó: {e}")

if __name__ == "__main__": # Si ejecutamos este script directamente, enviará logs al servidor.
    # Enviamos 3 logs de una vez
    enviar_logs(3)