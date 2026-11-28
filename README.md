# 🧠 nucleo-ia-tech

Orquestador central nativo y ultra ligero para **iSH (iOS), Alpine Linux, Linux y macOS**.
Unifica pagos offline (AgroPay/LoRa), diagnóstico agrícola/técnico, herramientas RF/Antenas, Robótica ESP32, Bioinformática, Radar ADS-B y reportes diarios automatizados en una PWA táctil sin dependencias externas.

## 📁 Estructura del Proyecto
- `nucleo`: Comando lanzador global (automatiza reporte, respaldo y servidor).
- `servidor_nucleo.py`: Servidor HTTP nativo (puerto `8090`) con inyección de botón flotante.
- `inteligencia.py` & `reglas_agro.py`: Motor de diagnóstico de ventas, LoRa y alertas climáticas.
- `reporte_diario.py` & `exportador.py`: Generación de reportes `.txt`/`.csv` y exportación segura.
- `compresor.sh`: Limpieza de cachés y respaldos comprimidos `.tar.gz`.
- `modulos/campo_pro.html`: Inventario offline, calculadora de enlaces RF/LoRa y visor ESP32-CAM.

## 🚀 Instalación Rápida (Alpine / iSH / Linux / macOS)
1. Clona el repositorio en `/root/nucleo_ia_tech`:
   `git clone https://github.com /root/nucleo_ia_tech`
2. Instala el comando global y configura tu correo privado:
   `cd /root/nucleo_ia_tech && cp nucleo /usr/local/bin/ && chmod +x /usr/local/bin/nucleo compresor.sh orquestador.sh`
   `cp config_privada.example.json config_privada.json`
3. Inicia todo el sistema con una sola palabra:
   `nucleo`
4. Abre **`http://localhost:8090`** en tu navegador e instálalo en la pantalla de inicio.
- `firmware/esp32_gateway_malla.ino`: Firmware Arduino para placa ESP32 LoRa 915 MHz (AP WiFi `NODO_MALLA_LORA` -> `192.168.4.1/paquetes`).
