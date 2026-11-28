import os, json, uuid

CFG_KIT = "/root/nucleo_ia_tech/kit_cliente.json"

def info_kit():
    if os.path.exists(CFG_KIT):
        try:
            with open(CFG_KIT, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    datos = {
        "cliente": "Estación Base Maestra (Nueva Loja / Amazonía)",
        "plan": "Kit Llave en Mano Pro",
        "serial": "NUC-" + hex(uuid.getnode())[2:].upper()[:8]
    }
    with open(CFG_KIT, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=2, ensure_ascii=False)
    return datos
