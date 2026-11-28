import os, glob, json, urllib.parse
from inteligencia import diagnosticar

def obtener_email():
    cfg = "/root/nucleo_ia_tech/config_privada.json"
    if os.path.exists(cfg):
        try:
            with open(cfg, "r", encoding="utf-8") as f:
                return json.load(f).get("email_destino", "")
        except Exception:
            pass
    return os.environ.get("NUCLEO_EMAIL", "")

def ultimo_respaldo():
    archivos = sorted(glob.glob("/root/nucleo_ia_tech/respaldos/*.tar.gz"))
    return archivos[-1] if archivos else None

def enlaces_envio():
    d = diagnosticar()
    texto = f"Reporte Nucleo IA - Ventas: {d['ventas']} | LoRa: {d['pagos_lora']} (${d['usd_pendiente']}) | {' | '.join(d['alertas'])}"
    q = urllib.parse.quote(texto)
    destino = obtener_email()
    gmail = f"mailto:{destino}?subject={urllib.parse.quote('Reporte Diario Nucleo IA')}&body={q}"
    wa = f"https://whatsapp.com{q}"
    return gmail, wa
