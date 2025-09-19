#!/usr/bin/env python3
# Analisis.py – Herramienta CODEMS por terminal con antena y menú completo
# Usa librerías locales desde carpeta lib/

import sys
import os
import socket
import shutil
import subprocess

# ----- Configurar carpeta lib/ -----
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "lib"))

# ----- Importar librerías opcionales -----
try:
    import phonenumbers
    from phonenumbers import geocoder as pn_geocoder
    PHONENUMBERS_AVAILABLE = True
except ImportError:
    PHONENUMBERS_AVAILABLE = False

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

# ----- Colores ANSI -----
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
CYAN = "\033[1;36m"
RED = "\033[1;31m"
RESET = "\033[0m"

# ----- Funciones básicas -----
def clear_screen():
    subprocess.run(["clear"])

def pause():
    input("\nPresiona Enter para volver al menú...")

# ----- Título CODEMS -----
def print_title():
    title = r"""
  ____ ___  ____  _____ __  __ _____ 
 / ___/ _ \|  _ \| ____|  \/  | ____|
| |  | | | | | | |  _| | |\/| |  _|  
| |__| |_| | |_| | |___| |  | | |___ 
 \____\___/|____/|_____|_|  |_|_____|
    """
    print(GREEN + title + RESET)

# ----- Antena ASCII -----
def print_antenna():
    antenna = r"""
               .-.
              /   \
             /_____\
               | |
               | |       .-.
              /   \     /   \
             /_____\   /_____\
               | |       | |
               | |       | |
               | |       | |
              /   \     /   \
             /_____\   /_____\
            /       \ /       \
       ~~~~/         V         \~~~~
    """
    print(CYAN + antenna + RESET)

# ----- Funciones principales -----
def lookup_phone_number():
    print("\n" + YELLOW + "OPCIÓN 1 — Origen de número telefónico" + RESET)
    numero = input("Ingresa el número (ej. +1809xxxxxxx): ").strip()
    if not numero:
        print(RED + "No ingresaste número." + RESET)
        return

    if not PHONENUMBERS_AVAILABLE:
        print(RED + "La librería 'phonenumbers' no está en lib/." + RESET)
        print("Instala con: pip install phonenumbers --target=./lib")
        return

    try:
        num = phonenumbers.parse(numero, None)
        desc = pn_geocoder.description_for_number(num, "es")
        posible = phonenumbers.is_possible_number(num)
        valido = phonenumbers.is_valid_number(num)
        tipo = phonenumbers.number_type(num)
        print("\n" + CYAN + "Resultado:" + RESET)
        print(f"Descripción / Región: {desc or '—'}")
        print(f"Posible: {posible}   Válido: {valido}   Tipo: {tipo}")
    except Exception as e:
        print(RED + "Error analizando el número:" + RESET, str(e))

def lookup_domain_ip():
    print("\n" + YELLOW + "OPCIÓN 2 — Resolver dominio a IP" + RESET)
    dominio = input("Ingresa el dominio (ej. ejemplo.com): ").strip()
    if not dominio:
        print(RED + "No ingresaste dominio." + RESET)
        return
    try:
        ip = socket.gethostbyname(dominio)
        print("\n" + CYAN + f"Dominio: {dominio} -> IP: {ip}" + RESET)
    except Exception as e:
        print(RED + "No se pudo resolver el dominio:" + RESET, str(e))

def lookup_ip_location():
    print("\n" + YELLOW + "OPCIÓN 3 — Geolocalizar IP (ipapi.co)" + RESET)
    ip = input("Ingresa la IP (ej. 8.8.8.8): ").strip()
    if not ip:
        print(RED + "No ingresaste IP." + RESET)
        return

    if not REQUESTS_AVAILABLE:
        print(RED + "La librería 'requests' no está en lib/." + RESET)
        print("Instala con: pip install requests --target=./lib")
        return

    try:
        url = f"https://ipapi.co/{ip}/json/"
        resp = requests.get(url, timeout=8)
        if resp.status_code != 200:
            print(RED + f"Servicio respondió status {resp.status_code}." + RESET)
            print("Respuesta:", resp.text)
            return
        data = resp.json()
        print("\n" + CYAN + "Resultado:" + RESET)
        keys = ["ip", "city", "region", "country_name", "postal", "org", "latitude", "longitude"]
        for k in keys:
            print(f"{k}: {data.get(k, '—')}")
    except Exception as e:
        print(RED + "Error consultando servicio:" + RESET, str(e))

def do_ping():
    print("\n" + YELLOW + "OPCIÓN 4 — Ping" + RESET)
    destino = input("Ingresa IP o dominio: ").strip()
    if not destino:
        print(RED + "No ingresaste destino." + RESET)
        return

    ping_cmd = shutil.which("ping")
    if not ping_cmd:
        print(RED + "Comando 'ping' no encontrado." + RESET)
        return

    cmd = [ping_cmd, "-c", "4", destino]
    try:
        subprocess.run(cmd)
    except Exception as e:
        print(RED + "Error ejecutando ping:" + RESET, str(e))

def do_traceroute():
    print("\n" + YELLOW + "OPCIÓN 5 — Traceroute / tracepath" + RESET)
    destino = input("Ingresa IP o dominio: ").strip()
    if not destino:
        print(RED + "No ingresaste destino." + RESET)
        return

    tracer = shutil.which("traceroute") or shutil.which("tracepath")
    if not tracer:
        print(RED + "No se encontró 'traceroute' ni 'tracepath'. Instala uno." + RESET)
        if shutil.which("apt"):
            print("En Debian/Ubuntu: sudo apt install traceroute -y")
        return

    cmd = [tracer, destino]
    try:
        subprocess.run(cmd)
    except Exception as e:
        print(RED + "Error ejecutando traceroute/tracepath:" + RESET, str(e))

def show_requirements():
    print("\n" + CYAN + "Dependencias detectadas:" + RESET)
    print(" phonenumbers:", "OK" if PHONENUMBERS_AVAILABLE else "Falta (pip install phonenumbers --target=./lib)")
    print(" requests:    ", "OK" if REQUESTS_AVAILABLE else "Falta (pip install requests --target=./lib)")
    print(" ping:        ", "OK" if shutil.which("ping") else "Falta")
    print(" traceroute/tracepath:", "OK" if (shutil.which("traceroute") or shutil.which("tracepath")) else "Falta")
    pause()

# ----- Menú principal -----
def menu_loop():
    while True:
        clear_screen()
        print_title()
        print_antenna()
        print(GREEN + "="*60 + RESET)
        print(GREEN + "            Menú de opciones CODEMS            " + RESET)
        print(GREEN + "="*60 + RESET)
        print()
        print(GREEN + " 1) " + RESET + "Saber de dónde proviene ese número y de qué ciudad")
        print(GREEN + " 2) " + RESET + "Saber la IP de ese dominio (DNS)")
        print(GREEN + " 3) " + RESET + "Ingresar la IP — saber el lugar (geolocalización)")
        print(GREEN + " 4) " + RESET + "Ping (4 paquetes)")
        print(GREEN + " 5) " + RESET + "Traceroute / Tracepath")
        print(GREEN + " 6) " + RESET + "Ver dependencias / requerimientos")
        print(GREEN + " 0) " + RESET + "Salir")
        print()
        opcion = input(YELLOW + "Selecciona una opción: " + RESET).strip()

        if opcion == "1":
            lookup_phone_number()
            pause()
        elif opcion == "2":
            lookup_domain_ip()
            pause()
        elif opcion == "3":
            lookup_ip_location()
            pause()
        elif opcion == "4":
            do_ping()
            pause()
        elif opcion == "5":
            do_traceroute()
            pause()
        elif opcion == "6":
            show_requirements()
            pause()
        elif opcion == "0":
            print(GREEN + "\nSaliendo... ¡Hasta luego!" + RESET)
            sys.exit(0)
        else:
            print(RED + "Opción inválida. Intenta de nuevo." + RESET)
            pause()

# ----- Ejecutar -----
if __name__ == "__main__":
    try:
        menu_loop()
    except KeyboardInterrupt:
        print("\n" + RED + "Interrumpido por el usuario. Saliendo..." + RESET)
        sys.exit(0)

