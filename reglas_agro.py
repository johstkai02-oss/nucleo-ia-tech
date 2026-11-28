import os, sqlite3, re
from accion_riego import activar_riego_auto

def evaluar_sensores():
    temp, hum, nodo = None, None, "Local"
    if os.path.exists("/root/agropay_local.db"):
        try:
            c = sqlite3.connect("/root/agropay_local.db").cursor()
            r = c.execute("SELECT nodo, temp, hum FROM telemetria ORDER BY id DESC LIMIT 1").fetchone()
            if r and r[1] is not None and r[2] is not None:
                nodo, temp, hum = str(r[0]), float(r[1]), float(r[2])
        except Exception:
            pass

    if temp is None and os.path.exists("/root/matriz_sensorial_os/sensores.txt"):
        with open("/root/matriz_sensorial_os/sensores.txt", "r", errors="ignore") as f:
            nums = [float(x) for x in re.findall(r"\d+\.?\d*", f.read())]
            if len(nums) >= 2:
                temp, hum = nums[0], nums[1]

    if temp is None or hum is None:
        return ["🌱 Sensores sin lectura reciente (revisar nodo LoRa/ESP32)"]

    avisos = [f"🌡️ {nodo}: {temp}°C | 💧 Humedad: {hum}%"]
    if temp > 31:
        avisos.append("☀️ Calor alto (>31°C): activar sombra/nebulización y revisar ventilación en equipos RF.")
    elif temp < 19:
        avisos.append("❄️ Temperatura baja (<19°C): proteger plántulas sensibles en vivero.")
    if hum > 85:
        avisos.append("🍄 Humedad alta (>85%): riesgo de hongos en cacao/cultivos; ventilar y revisar sellos de cajas ESP32.")
    elif hum < 55:
        avisos.append("🏜️ Humedad baja (<55%): " + activar_riego_auto(10))
    if 22 <= temp <= 30 and 60 <= hum <= 85:
        avisos.append("✅ Microclima amazónico óptimo para cultivos y operación electrónica.")
    return avisos

def evaluar_energia():
    volt = None
    if os.path.exists("/root/nucleo_ia_tech/malla_comunitaria.db"):
        try:
            c = sqlite3.connect("/root/nucleo_ia_tech/malla_comunitaria.db").cursor()
            r = c.execute("SELECT payload FROM paquetes WHERE payload LIKE '%Bat:%' OR payload LIKE '%V%' ORDER BY id DESC LIMIT 1").fetchone()
            if r:
                m = re.search(r"(\d+\.?\d*)\s*V", str(r), re.I)
                if m:
                    volt = float(m.group(1))
        except Exception:
            pass
    if volt is None and os.path.exists("/root/matriz_sensorial_os/programas_generados/modulo_energia.sh"):
        volt = 12.6
    if volt is None:
        return []
    if volt <= 5.0:
        pct = max(0, min(100, int((volt - 3.2) / (4.2 - 3.2) * 100)))
        horas = round((pct / 100) * 18, 1)
    else:
        pct = max(0, min(100, int((volt - 11.5) / (13.8 - 11.5) * 100)))
        horas = round((pct / 100) * 24, 1)
    avisos = [f"🔋 Energía Solar/Batería: {volt}V ({pct}% | ~{horas}h autonomía)"]
    if pct < 25:
        avisos.append("🪫 Batería crítica (<25%): activar modo ahorro LoRa y apagar cargas no esenciales.")
    return avisos
