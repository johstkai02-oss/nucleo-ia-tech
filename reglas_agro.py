import os, sqlite3, re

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
        avisos.append("🏜️ Humedad baja (<55%): programar riego ligero en vivero amazónico.")
    if 22 <= temp <= 30 and 60 <= hum <= 85:
        avisos.append("✅ Microclima amazónico óptimo para cultivos y operación electrónica.")
    return avisos
