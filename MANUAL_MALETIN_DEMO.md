# 💼 Manual del Maletín Demo Portátil (Núcleo IA & AgroTech)

## 1. Lista de Hardware
- **Estación Base:** 1x Raspberry Pi 4 (o Mini PC Linux) con `./instalar_estacion_base.sh` + iPhone como respaldo móvil.
- **Radio LoRa 915 MHz:** 2x Placas ESP32 LoRa (Heltec V3 / TTGO) con antenas 915 MHz.
  - *Nodo 1 (Maletín):* Firmware `firmware/esp32_gateway_malla.ino`.
  - *Nodo 2 (Remoto):* Sensor DHT22 + Relé 5V (GPIO 25) para demo de riego automático.
- **Energía:** 1x Power Bank 20.000 mAh + 1x Panel Solar portátil 10W-20W.
- **Muestras:** 1x Funda de cacao/café con etiqueta Pasaporte QR impresa + 1x Hoja de muestra para Edge AI.

## 2. Secuencia de Demo en Vivo (5 Minutos - Modo Avión)
1. Conectar dispositivos al WiFi local del maletín y abrir `:8090`.
2. **Red Malla LoRa:** Enviar mensaje de emergencia/fluvial sin señal celular.
3. **Edge AI Cultivos:** Fotografiar hoja y diagnosticar plaga sin datos.
4. **Microrred Solar & Riego:** Simular noche/nublado y activar relé de riego 10 min.
5. **Pasaporte QR & AgroPay:** Verificar certificado de comercio justo y saldo de socio.
- **Material Impreso:** 3-4 copias de `/folleto` en PDF + 1 etiqueta QR adhesiva impresa desde `/trazabilidad` pegada en funda de cacao/café de muestra.
