import urllib.request
import json
from datetime import datetime

def obtener_clima():
    # Usaremos una API pública y gratuita de clima (Open-Meteo para CDMX por defecto)
    # Latitud y Longitud de Ciudad de México
    lat = 19.71
    lon = -99.22
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"

    print("Consultando datos meteorológicos en la web...")

    try:
        # Hacemos la petición HTTP a la web
        with urllib.request.urlopen(url) as respuesta:
            data = json.loads(respuesta.read().decode())
            
        clima_actual = data["current_weather"]
        temperatura = clima_actual["temperature"]
        viento = clima_actual["windspeed"]
        hora = clima_actual["time"]

        resultado = f"[{hora}] Clima en Tepozotlan -> Temperatura: {temperatura}°C | Viento: {viento} km/h\n"
        
        print(resultado)

        # Guardamos el resultado en un archivo de log
        with open("clima_log.txt", "a", encoding="utf-8") as f:
            f.write(resultado)
            
        print("Datos guardados exitosamente en 'clima_log.txt'.")

    except Exception as e:
        print(f"Error al obtener los datos de la web: {e}")

if __name__ == "__main__":
    obtener_clima()