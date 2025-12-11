import subprocess

# Obtener la lista de perfiles Wi-Fi
data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles']).decode('utf-8').split('\n')
profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]

# Imprimir encabezado
print("\n{:<30} {:<}".format("Wi-Fi Name", "Password"))
print("-----------------------------------------------")

# Iterar sobre los perfiles para obtener las claves
for i in profiles:
    results = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', i, 'key=clear']).decode('utf-8').split('\n')
    key_content = [b.split(":")[1][1:-1] for b in results if "Key Content" in b]
    try:
        print("{:<30} {:<}".format(i, key_content[0]))
    except IndexError:
        print("{:<30} {:<}".format(i, "No Password"))
