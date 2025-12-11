import socket
import os
import time

# Configuración del cliente
host = '192.168.1.99'  #  IP de Kali Linux
port = 4444

def send_file(file_path, client_socket):
    if not os.path.exists(file_path):
        print("Error: El archivo no existe.")
        return
    
    file_name = os.path.basename(file_path).encode('utf-8')  # Asegura formato seguro de nombre
    client_socket.send(file_name)  # Envía el nombre antes del contenido

    with open(file_path, 'rb') as file:
        while True:
            file_data = file.read(1024)
            if not file_data:
                break
            client_socket.send(file_data)

    client_socket.send(b"EOF")  # Marca de fin de archivo
    time.sleep(1)  # Previene desconexión abrupta

    try:
        response = client_socket.recv(1024).decode()
        print(f"✅ Respuesta del servidor: {response}")
    except Exception:
        print("⚠️ No se recibió respuesta del servidor.")

def main():
    client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_sock.connect((host, port))
    print(f"🚀 Conectado al servidor en {host}:{port}")

    file_path = input("📂 Ingresa la ruta del archivo a enviar: ").strip()
    send_file(file_path, client_sock)

    client_sock.close()
    print("🔒 Conexión cerrada.")

if __name__ == "__main__":
    main()
