import os, sqlite3, time, urllib.request, urllib.parse, json

DB = "/root/nucleo_ia_tech/malla_comunitaria.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS paquetes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT, nodo TEXT, tipo TEXT, payload TEXT,
        estado TEXT DEFAULT 'PENDIENTE')""")
    conn.commit()
    conn.close()

def guardar_paquete(nodo, tipo, payload):
    init_db()
    conn = sqlite3.connect(DB)
    conn.execute("INSERT INTO paquetes (ts, nodo, tipo, payload) VALUES (?,?,?,?)",
                 (time.strftime("%Y-%m-%d %H:%M:%S"), nodo, tipo, payload))
    conn.commit()
    conn.close()

def recolectar_esp32(ip="http://192.168.4"):
    try:
        with urllib.request.urlopen(ip, timeout=2) as r:
            datos = json.loads(r.read().decode("utf-8"))
            for p in datos:
                guardar_paquete(p.get("nodo", "ESP32"), p.get("tipo", "SENSOR"), str(p.get("data", "")))
            return f"✅ {len(datos)} paquetes recolectados del nodo ESP32"
    except Exception:
        return "⚠️ Nodo ESP32 no detectado en WiFi local (modo espera)"

def hay_internet():
    try:
        urllib.request.urlopen("https://1.1.1", timeout=2)
        return True
    except Exception:
        return False

def sincronizar_nube(endpoint=""):
    init_db()
    if not hay_internet():
        return "📴 Sin señal/datos: paquetes seguros en bóveda SQLite local"
    conn = sqlite3.connect(DB)
    pend = conn.execute("SELECT id, ts, nodo, tipo, payload FROM paquetes WHERE estado='PENDIENTE'").fetchall()
    if not pend:
        conn.close()
        return "✅ Red Malla al día (0 paquetes pendientes)"
    if endpoint:
        req = urllib.request.Request(endpoint, data=json.dumps(pend).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=4)
    conn.execute("UPDATE paquetes SET estado='SINCRONIZADO' WHERE estado='PENDIENTE'")
    conn.commit()
    conn.close()
    return f"☁️ {len(pend)} paquetes sincronizados automáticamente al detectar señal"

def estado_malla():
    init_db()
    conn = sqlite3.connect(DB)
    p = conn.execute("SELECT COUNT(*) FROM paquetes WHERE estado='PENDIENTE'").fetchone()[0]
    s = conn.execute("SELECT COUNT(*) FROM paquetes WHERE estado='SINCRONIZADO'").fetchone()[0]
    ult = conn.execute("SELECT ts, nodo, tipo, payload, estado FROM paquetes ORDER BY id DESC LIMIT 5").fetchall()
    conn.close()
    return {"pendientes": p, "sincronizados": s, "ultimos": ult, "online": hay_internet()}

def enviar_chat_lora(canal, mensaje, ip="http://192.168.4"):
    msg_limpio = mensaje.strip()[:120]
    if not msg_limpio:
        return "⚠️ Escribe un mensaje primero"
    guardar_paquete(canal, "CHAT_LORA", msg_limpio)
    try:
        q = urllib.parse.urlencode({"nodo": canal, "tipo": "CHAT_LORA", "data": msg_limpio})
        with urllib.request.urlopen(f"{ip}?{q}", timeout=2):
            return f"📡 Transmitido por radio LoRa a [{canal}]"
    except Exception:
        return f"💾 Guardado en cola local para [{canal}] (ESP32 fuera de alcance)"
