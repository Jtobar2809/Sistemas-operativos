# pip install geocoder
import geocoder # type: ignore

def obtener_ubicacion():
    ubicacion = geocoder.ip('me')
    if ubicacion.latlng:  # Verifica si latlng no está vacío
        print('ubicacion actual')
        print("latitud: ", ubicacion.latlng[0])
        print("longitud: ", ubicacion.latlng[1])
    else:
        print("No se pudo obtener la latitud y longitud.")

    if ubicacion.address:  # Verifica si address no está vacío
        print("direccion: ", ubicacion.address)
    else:
        print("No se pudo obtener la dirección.")

obtener_ubicacion()
