import urllib.request, json

def leer_y_controlar(v_bat=12.4, v_panel=18.2, ip_esp="http://192.168.4.1"):
    fuente = "Simulación / Manual"
    try:
        with urllib.request.urlopen(f"{ip_esp}/energia", timeout=2) as r:
            d = json.loads(r.read().decode("utf-8"))
            v_bat = float(d.get("v_bat", v_bat))
            v_panel = float(d.get("v_panel", v_panel))
            fuente = "ESP32 en Vivo"
    except Exception:
        pass

    pct = max(0, min(100, int((v_bat - 11.4) / (13.8 - 11.4) * 100)))
    horas = round((pct / 100.0) * 28.0, 1)
    noche_nublado = v_panel < 6.0
    apagar_cargas = noche_nublado or pct < 35

    estado_cargas = "🔴 APAGADAS (Ahorro por Noche/Nublado o Bat <35%)" if apagar_cargas else "🟢 ACTIVAS (Generación Solar Óptima)"
    try:
        cmd = "off" if apagar_cargas else "on"
        urllib.request.urlopen(f"{ip_esp}/rele?carga={cmd}", timeout=1)
    except Exception:
        pass

    return {"fuente": fuente, "v_bat": v_bat, "v_panel": v_panel, "pct": pct, "horas": horas, "cargas": estado_cargas}
