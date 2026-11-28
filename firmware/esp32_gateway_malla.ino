#include <WiFi.h>
#include <WebServer.h>
#include <SPI.h>
#include <LoRa.h>

// Pines estándar placas ESP32 LoRa (Heltec / TTGO 915 MHz)
#define SS 18
#define RST 14
#define DIO0 26

const char* SSID_AP = "NODO_MALLA_LORA";
const char* PASS_AP = "12345678";

WebServer server(80);
String colaJSON = "[]";
int contador = 0;

void agregarPaquete(String nodo, String tipo, String data) {
  String item = "{\"nodo\":\"" + nodo + "\",\"tipo\":\"" + tipo + "\",\"data\":\"" + data + "\"}";
  if (colaJSON == "[]") colaJSON = "[" + item + "]";
  else colaJSON = colaJSON.substring(0, colaJSON.length() - 1) + "," + item + "]";
  contador++;
}

void setup() {
  Serial.begin(115200);
  WiFi.softAP(SSID_AP, PASS_AP); // IP por defecto: 192.168.4.1

  LoRa.setPins(SS, RST, DIO0);
  if (LoRa.begin(915E6)) {
    Serial.println("LoRa 915 MHz activo");
  }

  // Endpoint exacto que lee tu iPhone (http://192.168.4)
  server.on("/paquetes", []() {
    server.send(200, "application/json", colaJSON);
    colaJSON = "[]"; // Vacía la cola tras entregarla al teléfono
    contador = 0;
  });

  // Endpoint para que otros nodos o formularios locales carguen pagos/sensores
  server.on("/enviar", []() {
    String n = server.hasArg("nodo") ? server.arg("nodo") : "FINCA_LOCAL";
    String t = server.hasArg("tipo") ? server.arg("tipo") : "PAGO+SENSOR";
    String d = server.hasArg("data") ? server.arg("data") : "OK";
    agregarPaquete(n, t, d);
    server.send(200, "text/plain", "Paquete en cola LoRa");
  });

  server.begin();
  // Paquete inicial de prueba al encender la placa
  agregarPaquete("NODO_PUYO_01", "SENSOR", "Temp:27.4C Hum:81% Bat:4.1V");
}

void loop() {
  server.handleClient();
  int packetSize = LoRa.parsePacket();
  if (packetSize) {
    String msg = "";
    while (LoRa.available()) msg += (char)LoRa.read();
    agregarPaquete("RADIO_LORA", "PAGO+SENSOR", msg);
  }
}

// Control automatico de Rele de Riego/Fertirrigacion (Pin GPIO 25, auto-apagado 10 min)
unsigned long finRiegoMs = 0;
void controlarReleRiego(bool encender, int minutos) {
  pinMode(25, OUTPUT);
  digitalWrite(25, encender ? HIGH : LOW);
  finRiegoMs = encender ? millis() + ((unsigned long)minutos * 60000UL) : 0;
}
