import os
import sys
import requests

def main():
    nombre = os.getenv("USERNAME", "Estudiante")
    version_python = sys.version.split()[0]
    respuesta = requests.get("https://api.github.com")

    mensaje = (
        f"xxxxxxxxxxxx xxxxxxxxxxx xxxxxxxxxxxxx\n"
    )
    print(mensaje)

    with open("reporte_ejecucion.txt", "w", encoding="utf-8") as archivo:
        archivo.write(mensaje)

if __name__ == "__main__":
    main()