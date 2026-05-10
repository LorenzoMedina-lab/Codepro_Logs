from flask import Flask, request, jsonify
import psycopg2
from psycopg2.extras import RealDictCursor 
from datetime import datetime

app = Flask(__name__)

TOKENS_VALIDOS = {
    "TOKEN_123": "ServicioA", 
    "TOKEN_456": "ServicioB"
}

# 1. Configuración de la conexión a PostgreSQL
def get_db_connection():
    conn = psycopg2.connect(
        host="localhost",
        database="logging_db", # El nombre de la BD que creaste
        user="postgres",       # Tu usuario de Postgres
        password="123456", # Cambia esto por tu contraseña real
        port="5432"
    )
    return conn 

# 2. Inicializar la tabla con sintaxis de Postgres
def inicializar_bd():
    conn = get_db_connection()
    # Usamos un cursor para ejecutar comandos
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id SERIAL PRIMARY KEY, -- En Postgres se usa SERIAL en lugar de AUTOINCREMENT
            timestamp TIMESTAMP,
            service VARCHAR(100),
            severity VARCHAR(20),
            message TEXT,
            received_at TIMESTAMP
        )
    ''')
    conn.commit()
    cursor.close()
    conn.close()

def verificar_token(auth_header):
    if not auth_header:
        return False
    partes = auth_header.split(" ")
    if len(partes) == 2 and partes[0] == "Token":
        token = partes[1]
        return token in TOKENS_VALIDOS # Si el token está en el diccionario de tokens válidos, se acepta
    return False

@app.route('/logs', methods=['POST'])
def recibir_logs():
    auth_header = request.headers.get('Authorization')
    if not verificar_token(auth_header):
        return jsonify({"error": "Quién sos, bro?"}), 401

    datos = request.get_json()
    if not datos:
        return jsonify({"error": "No enviaste datos JSON"}), 400

    if isinstance(datos, dict):
        datos = [datos]

    conn = get_db_connection()
    cursor = conn.cursor()
    fecha_recepcion = datetime.now()

    # 3. Inserción con parámetros de Postgres (%s en lugar de ?)
    for log in datos:
        cursor.execute(
            'INSERT INTO logs (timestamp, service, severity, message, received_at) VALUES (%s, %s, %s, %s, %s)',
            (log.get('timestamp'), log.get('service'), log.get('severity'), log.get('message'), fecha_recepcion)
        )
    
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"mensaje": f"{len(datos)} logs guardados con éxito"}), 201

@app.route('/logs', methods=['GET'])
def consultar_logs():
    timestamp_start = request.args.get('timestamp_start')
    timestamp_end = request.args.get('timestamp_end')
    
    query = 'SELECT * FROM logs WHERE 1=1'
    parametros = []

    if timestamp_start:
        query += ' AND timestamp >= %s'
        parametros.append(timestamp_start)
    if timestamp_end:
        query += ' AND timestamp <= %s'
        parametros.append(timestamp_end)

    query += ' ORDER BY id DESC'

    conn = get_db_connection()
    # Usamos RealDictCursor para que los resultados vengan como diccionarios, igual que en SQLite
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    cursor.execute(query, tuple(parametros))
    logs_db = cursor.fetchall()
    
    cursor.close()
    conn.close()

    return jsonify(logs_db), 200 

if __name__ == '__main__':
    inicializar_bd()
    app.run(debug=True, port=5000)