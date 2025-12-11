import socket
import os
import time

# Configuración del cliente
host = '192.168.1.10'  # IP de la VM Kali Linux
port = 4444

def send_file(file_path, client_socket):
    """Envía un archivo al servidor"""
    if not os.path.exists(file_path):
        print(f"Error: El archivo {file_path} no existe.")
        return False
    
    # Obtener solo el nombre del archivo (sin la ruta completa)
    filename = os.path.basename(file_path)
    file_size = os.path.getsize(file_path)
    
    print(f"Enviando archivo: {filename} ({file_size} bytes)")
    
    # Enviar información del archivo (nombre y tamaño)
    file_info = f"{filename}|{file_size}"
    client_socket.send(file_info.encode('utf-8'))
    
    # Esperar confirmación del servidor
    confirmation = client_socket.recv(1024).decode('utf-8')
    if confirmation != "READY":
        print("Error: El servidor no está listo para recibir el archivo")
        return False
    
    # Enviar el contenido del archivo
    bytes_sent = 0
    with open(file_path, 'rb') as file:
        while True:
            file_data = file.read(1024)
            if not file_data:
                break
            client_socket.send(file_data)
            bytes_sent += len(file_data)
            
            # Mostrar progreso
            progress = (bytes_sent / file_size) * 100
            print(f"Progreso: {progress:.1f}% ({bytes_sent}/{file_size} bytes)", end='\r')
    
    print(f"\nArchivo {filename} enviado correctamente ({bytes_sent} bytes)")
    return True

def test_connectivity():
    """Verifica la conectividad usando ping conceptual"""
    print(f"Probando conectividad con {host}:{port}...")
    
    # Primero, hacer ping real al host
    import subprocess
    import platform
    
    try:
        # Comando ping según el sistema operativo
        ping_cmd = ["ping", "-n", "1", host] if platform.system().lower() == "windows" else ["ping", "-c", "1", host]
        result = subprocess.run(ping_cmd, capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print(f"✓ Ping a {host} - OK")
        else:
            print(f"✗ Ping a {host} - FALLO")
            print("Verifica que:")
            print("  - La VM Kali esté encendida")
            print("  - La configuración de red sea correcta")
            print("  - No hay firewall bloqueando")
            return False
            
    except Exception as e:
        print(f"✗ Error en ping: {e}")
    
    # Luego probar conexión TCP
    try:
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.settimeout(5)  # Timeout de 5 segundos
        result = test_socket.connect_ex((host, port))
        test_socket.close()
        
        if result == 0:
            print(f"✓ Conexión TCP a {host}:{port} - OK")
            return True
        else:
            print(f"✗ No se puede conectar a {host}:{port}")
            print("Verifica que:")
            print("  - El servidor esté ejecutándose en Kali")
            print("  - El puerto 4444 esté abierto")
            print("  - El firewall permita conexiones")
            return False
    except Exception as e:
        print(f"✗ Error de conectividad TCP: {e}")
        return False

def main():
    print("=== Cliente de Transferencia de Archivos ===")
    print(f"Servidor objetivo: {host}:{port}")
    
    # Verificar conectividad antes de proceder
    print("\n1. Verificando conectividad...")
    if not test_connectivity():
        print("No se puede establecer conexión con el servidor.")
        return
    
    # Configurar IPs manualmente (simulación)
    print(f"\n2. Configuración de IP:")
    print(f"   - IP del cliente: {host} (localhost)")
    print(f"   - Puerto del servidor: {port}")
    
    client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"\n3. Conectando al servidor...")
        client_sock.connect((host, port))
        print(f"✓ Conectado exitosamente a {host}:{port}")
        
        while True:
            print(f"\n4. Transferencia de archivos:")
            file_path = input("Ingresa la ruta del archivo a enviar (o 'exit' para salir): ")
            
            if file_path.lower() == 'exit':
                break
            
            if send_file(file_path, client_sock):
                # Recibir respuesta del servidor
                response = client_sock.recv(1024).decode('utf-8')
                print(f"Respuesta del servidor: {response}")
            
            continue_transfer = input("\n¿Enviar otro archivo? (s/n): ")
            if continue_transfer.lower() != 's':
                break

    except ConnectionRefusedError:
        print("Error: Conexión rechazada. Asegúrate de que el servidor esté ejecutándose.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_sock.close()
        print("Conexión cerrada")

if __name__ == "__main__":
    main()