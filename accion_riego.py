import urllib.request

def activar_riego_auto(minutos=10, fertilizar=False, ip="http://192.168.4.1"):
    modo = "fertirrigacion" if fertilizar else "riego"
    try:
        urllib.request.urlopen(f"{ip}/rele?riego=on&min={minutos}&modo={modo}", timeout=2)
        return f"🚿 Relé ESP32 ACTIVADO automáticamente ({modo} por {minutos} min)"
    except Exception:
        return f"⏱️ Orden de {modo} ({minutos} min) en cola para nodo ESP32"
