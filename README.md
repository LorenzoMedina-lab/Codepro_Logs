# 📡 Distributed Logging Service - Penguin Academy

> "Los sistemas caen. Los logs sobreviven." — Proverbio DevOps.

Este proyecto implementa un **Sistema de Logging Distribuido** diseñado para centralizar los registros de múltiples servicios independientes. Permite la trazabilidad de errores, auditoría de eventos y monitoreo de salud del sistema a través de una arquitectura Cliente-Servidor robusta.

## 🧠 Arquitectura del Sistema

El sistema se basa en un flujo de comunicación asíncrona mediante HTTP:
1.  **Servicios (Clientes):** Generan eventos, los serializan en formato **JSON** y los envían al servidor central.
2.  **Servidor Central (Backend):** Valida la identidad del servicio mediante **Tokens**, procesa el payload y persiste la información.
3.  **Base de Datos (PostgreSQL):** Almacena de forma relacional cada log para consultas históricas.

## 🛠️ Stack Tecnológico
* **Lenguaje:** Python 3.11+
* **Framework Web:** Flask (Backend eficiente y ligero)
* **Base de Datos:** PostgreSQL (Persistencia relacional)
* **Librerías:** * `psycopg2-binary`: Conexión robusta a la DB.
    * `requests`: Gestión de peticiones HTTP en los clientes.

## 🚀 Instalación y Configuración

### 1. Preparar el entorno
```powershell
# Crear entorno virtual
python -m venv .venv

# Activar (Windows)
.\\.venv\\Scripts\\activate

# Instalar dependencias
pip install flask psycopg2-binary requests
2. Base de Datos
Asegúrate de tener PostgreSQL corriendo y crea la base de datos:

SQL
CREATE DATABASE logging_db;
Nota: Configura tus credenciales (usuario y password) en el archivo Servidor.py.

📡 Documentación de la API
[POST] /logs
Recibe un log o una lista de logs para su almacenamiento.

Autenticación: Requiere Header Authorization: Token TU_TOKEN.

Payload esperado:

JSON
{
  "timestamp": "ISO-8601-STRING",
  "service": "NombreDelServicio",
  "severity": "INFO | ERROR | CRITICAL",
  "message": "Descripción del evento"
}
[GET] /logs
Consulta el historial de logs con filtrado dinámico.

Filtros opcionales: timestamp_start, timestamp_end.

Ejemplo: http://localhost:5000/logs?timestamp_start=2026-05-10T00:00:00

🔐 Seguridad
El acceso está restringido mediante una lista blanca de tokens. Cualquier petición sin un token válido recibirá una respuesta 401 Unauthorized con el mensaje: {"error": "Quién sos, bro?"}.

Desarrollado por: Lorenzo Medina
Técnico en PC y CCTV | Estudiante de Programación en Penguin Academy