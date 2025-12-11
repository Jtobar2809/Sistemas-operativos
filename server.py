import socket
import os


host = '127.0.0.1'
port = 4444
save_folder = "/home/kali/ProfePython/"  # Ruta de la carpeta deseada en kali linux
# C:/Users/jbart/OneDrive/Escritorio/VsServer1 ruta
# Crear la carpeta si no existe
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.bind((host, port))
server_sock.listen(1)
print(f"Servidor escuchando en {host}:{port}")

client_socket, client_address = server_sock.accept()
print(f"Conexión establecida con: {client_address}")

try:
    while True:
        # Recibe el nombre del archivo
        filename = client_socket.recv(1024).decode('utf-8').strip()
        if not filename:
            print("Error: nombre de archivo vacío recibido.")
            break

        print(f"Cliente solicita enviar archivo: {filename}")
        
        # Ruta completa del archivo
        filepath = os.path.join(save_folder, os.path.basename(filename))
        print(f"Ruta completa del archivo: {filepath}")
        
        # Abre el archivo para escribir
        with open(filepath, 'wb') as file:
            while True:
                # Recibe datos del archivo
                data = client_socket.recv(1024)
                if data.endswith(b"EOF"):  # Marca de fin de archivo
                    file.write(data[:-3])  # Escribe los datos sin el EOF
                    break
                if not data:
                    break
                file.write(data)
        
        print(f"Archivo {filename} recibido correctamente en {save_folder}")
        
        # Envía respuesta al cliente
        message = input("Servidor: ")
        client_socket.send(message.encode())
        
        if message.lower() == "exit":
            break

except Exception as e:
    print(f"Error: {e}")

finally:
    client_socket.close()
    server_sock.close()
    print("Conexión cerrada")
