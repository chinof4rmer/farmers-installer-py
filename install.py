#Farmers Installer by ChinoF4rmer
import os
OpcionSelecionada=0

# Degradado estilo GTA VI: lila → rosa → naranja (un número por fila)
COLORES = [140, 176, 212, 215, 214]

LINEAS = [
    "█████  ███  ████  █   █ █████ ████   ████    █  ████   ███  █████  ████",
    "█     █   █ █   █ ██ ██ █     █   █ █       ██  █   █ █   █   █   █    ",
    "████  █████ ████  █ █ █ ████  ████   ███   █ █  █   █ █   █   █    ███ ",
    "█     █   █ █  █  █   █ █     █  █      █ █████ █   █ █   █   █       █",
    "█     █   █ █   █ █   █ █████ █   █ ████     █  ████   ███    █   ████ ",
]


def banner():
    os.system("clear")
    print()
    for linea, color in zip(LINEAS, COLORES):
        print(f"  \033[38;5;{color}m{linea}\033[0m")
    print("\n  \033[2m· CachyOS / Arch · Niri\033[0m\n")


if __name__ == "__main__":
    banner()

def PantallaInicial():
    banner()
    print("\033[33m1. Configuración de la instalación\033[0m")
    print("\033[33m2. Instalación completa\033[0m")
    print("\033[33m3. Instalación parcial\033[0m")
    print("\033[31m4. Salir\033[0m")
    OpcionSeleccionada = input("Elige la opción que desee: ")
    return OpcionSeleccionada          # saca el valor de la función


def ConfigInstall():
    banner()
    print("\033[33mConfiguración")


opcion = PantallaInicial()             # guarda lo que devuelve

if opcion == "1":
    ConfigInstall()