import socket

# Configuración del cliente
host = '127.0.0.1'
port = 4444

def send_file(file_path, client_socket):
    print(f"Enviando nombre del archivo: {file_path}")
    client_socket.send(file_path.encode('utf-8'))

# creat un socket TCP/IP
client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

# conectar con el servidor
client_socket.connect((host,port))

# Obtener el archivo enviado
file_path = input("Ingrese la rurta del archivo a enviar")
try:
    #Enviar el nombre del archivo al servidor
    client_socket.sendall(file_path.encode('utf-8'))
    #Enviar archivo
    send_file(file_path,client_socket)
    print(f"Archivo de nombre: {file_path} Fue enviado correctamente")
except Exception as e:
    print("El error fue ", e)

#cerrar la conexion
client_socket.close()    

    



