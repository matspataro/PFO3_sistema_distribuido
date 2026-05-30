import socket
import json

HOST = '127.0.0.1'
PORT = 5000

# Función que se encarga de enviar una tarea al servidor maestro y esperar el resultado.
def enviar_tarea(tarea):
    print(f"\n[Cliente] Enviando tarea: '{tarea}'")
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        client_socket.connect((HOST, PORT))
        
        payload = {"tarea": tarea}
        client_socket.send(json.dumps(payload).encode('utf-8'))
        
        print("[Cliente] Esperando procesamiento del cluster...")
        
        response = client_socket.recv(1024).decode('utf-8')
        datos = json.loads(response)
        
        print(f"[Cliente] Resultado recibido: {datos['resultado']}")
        
    except ConnectionRefusedError:
        print("[Error] El servidor maestro no esta disponible.")
    except Exception as e:
        print(f"[Error] Hubo un problema: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    while True:
        print("\n=== Interfaz de envio de trabajos ===")
        nueva_tarea = input("Ingrese una tarea (o 'salir'): ")
        
        if nueva_tarea.lower() == 'salir':
            break
            
        enviar_tarea(nueva_tarea)