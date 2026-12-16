import os
import sys
import requests

def main():
    nombre = os.getenv("USERNAME", "Estudiante")
    version_python = sys.version.split()[0]
    respuesta = requests.get("https://api.github.com")

    mensaje = (
        f"¡Hola, {nombre} desde GitHub Actions!\n"
        f"Versión de Python ejecutada: {version_python}\n"
        f"Estado API GitHub: {respuesta.status_code}\n"
    )
    print(mensaje)

    with open("reporte_ejecucion.txt", "w", encoding="utf-8") as archivo:
        archivo.write(mensaje)

if __name__ == "__main__":
    main()