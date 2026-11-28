import os, sqlite3, json
from reglas_agro import evaluar_sensores, evaluar_energia

def diagnosticar():
    res = {"pagos_lora": 0, "usd_pendiente": 0.0, "ventas": 0, "alertas": []}
    if os.path.exists("/root/agropay_local.db"):
        c = sqlite3.connect("/root/agropay_local.db").cursor()
        try:
            r = c.execute("SELECT COUNT(*), COALESCE(SUM(monto),0) FROM transacciones WHERE estado='PENDIENTE'").fetchone()
            if r:
                res["pagos_lora"] = int(r[0])
                res["usd_pendiente"] = round(float(r[1]), 2)
                if res["pagos_lora"] > 0:
                    res["alertas"].append(f"{res['pagos_lora']} pagos listos para enviar por LoRa")
        except Exception:
            pass
    if os.path.exists("/root/fabrica_servicios_es/contabilidad.csv"):
        with open("/root/fabrica_servicios_es/contabilidad.csv", "r", errors="ignore") as f:
            res["ventas"] = max(0, len([l for l in f if l.strip()]) - 1)
    res["alertas"].extend(evaluar_sensores())
    res["alertas"].extend(evaluar_energia())
    return res

if __name__ == "__main__":
    print(json.dumps(diagnosticar(), indent=2, ensure_ascii=False))
