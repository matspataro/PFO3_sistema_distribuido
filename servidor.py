import socket
import json
import threading
from concurrent.futures import ThreadPoolExecutor
import time

HOST = '127.0.0.1'
PORT = 5000
MAX_WORKERS = 4

# Servidor Master que recibe las tareas de los clientes y las delega a los "Workers".
def procesar_tarea_worker(tarea, cliente_addr):
    nombre_worker = threading.current_thread().name

    print(f"[{nombre_worker}] Procesando tarea de {cliente_addr}: '{tarea}'...")
    time.sleep(5)  # Simulación de una tarea pesada
    print(f"[{nombre_worker}] Tarea de {cliente_addr} finalizada.")
    
    return {
        "status": "completado",
        "worker_asignado": nombre_worker,
        "tarea_original": tarea,
        "resultado": f"Ejecucion exitosa de '{tarea}'"
    }

# Función que maneja la conexión con cada cliente, recibe la tarea, la delega al pool de workers y devuelve el resultado.
def manejar_cliente(client_socket, addr, pool):
    try:
        data = client_socket.recv(1024).decode('utf-8')
        if not data: return
        
        request = json.loads(data)
        tarea = request.get("tarea", "Desconocida")
        
        futuro = pool.submit(procesar_tarea_worker, tarea, addr)
        
        resultado = futuro.result()
        
        client_socket.send(json.dumps(resultado).encode('utf-8'))
    except Exception as e:
        error = {"status": "error", "mensaje": str(e)}
        client_socket.send(json.dumps(error).encode('utf-8'))
    finally:
        client_socket.close()

# Función principal que inicia el servidor, acepta conexiones y delega tareas a los workers.
def iniciar_servidor():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    
    server_socket.settimeout(1.0) 
    pool = ThreadPoolExecutor(max_workers=MAX_WORKERS)
    
    print(f"=== Servidor Master escuchando en {HOST}:{PORT} ===")
    print(f"Pool de Workers iniciado con {MAX_WORKERS} hilos disponibles.")
    
    try:
        while True:
            try:
                client_socket, addr = server_socket.accept()
                threading.Thread(target=manejar_cliente, args=(client_socket, addr, pool)).start()
            except socket.timeout:
                pass
                
    except (KeyboardInterrupt, SystemExit):
        print("\n[Master] Detectado Ctrl + C. Apagando infraestructura...")
    finally:
        server_socket.close()
        pool.shutdown(wait=False)
        print("[Master] Servidor apagado.")

if __name__ == "__main__":
    iniciar_servidor()