           .-.
          /   \
         /_____\
           | |
           | |
          /   \
         /_____\
           | |
           | |
           | |
          /   \
         /_____\
        /       \



---

## 🔹 Funcionalidades y comandos

### **1) Origen de número telefónico**
- Analiza un número internacional y devuelve ciudad/región, tipo, si es válido.
- **Comando:** Opción `1`
- **Dependencia:** `phonenumbers`  
- **Ejemplo:**


### **2) Resolver dominio a IP**
- Convierte un dominio a su dirección IP.
- **Comando:** Opción `2`  
- **Ejemplo:**

### **3) Geolocalizar IP**
- Consulta la ubicación de una IP (ciudad, país, ISP, coordenadas).
- **Comando:** Opción `3`  
- **Dependencia:** `requests`  
- **Ejemplo:**

### **4) Ping**
- Envía 4 paquetes ICMP a un host/IP y muestra tiempos de respuesta.
- **Comando:** Opción `4`  
- **Ejemplo:**

### **5) Traceroute / Tracepath**
- Muestra la ruta completa que siguen los paquetes hasta un host.
- **Comando:** Opción `5`  
- **Ejemplo con mini diagrama ASCII:**

### **6) Ver dependencias / requerimientos**
- Comprueba si librerías y comandos necesarios están instalados.
- **Comando:** Opción `6`  
- **Ejemplo:**

### **0) Salir**
- Finaliza el script de manera segura.

---

## 🔹 Instalación paso a paso

1. Clonar o descargar el proyecto.
    
3. Crear carpeta `lib/`:
```bash
mkdir lib
```
3. Instalar librerías necesarias en lib/:
```bash
pip install phonenumbers requests --target=./lib
``` 
4.Instalar utilidades de red (Linux):
```bash
sudo apt install traceroute iputils-ping -y
 ```
5.Ejecutar el script:
```bash
python3 Analisis.py
 ```

