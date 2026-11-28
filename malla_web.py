from malla_lora import estado_malla, recolectar_esp32, sincronizar_nube, guardar_paquete

def render_malla(path):
    msg = ""
    if path == "/malla/recolectar":
        msg = recolectar_esp32()
    elif path == "/malla/sinc":
        msg = sincronizar_nube()
    elif path == "/malla/test":
        guardar_paquete("FINCA_RURAL_01", "PAGO+SENSOR", "USD 45.00 | 27.5C 78%")
        msg = "📥 Paquete rural guardado en bóveda SQLite"

    e = estado_malla()
    señal = "🟢 CON SEÑAL (Listo para nube)" if e["online"] else "🔴 MODO CAMPO OFFLINE (Guardando en SQLite)"
    filas = "".join([f"<li style='margin:6px 0;font-size:13px'><b>[{u}]</b> {u}: {u} <small>({u})</small></li>" for u in e["ultimos"]])
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>Red Malla LoRa</title><style>
    body{{font-family:system-ui;background:#0f172a;color:#fff;padding:16px;max-width:500px;margin:auto}}
    .c{{background:#1e293b;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid #334155}}
    .g{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
    a{{display:block;text-align:center;padding:13px 6px;border-radius:10px;color:#fff;text-decoration:none;font-weight:bold;font-size:14px}}
    </style></head><body><h2>🌐 Gateway Red Malla LoRa</h2>
    {f"<div class='c' style='color:#34d399'>{msg}</div>" if msg else ""}
    <div class="c"><b>Estado Enlace:</b> {señal}<br><br>
    Pendientes en bóveda: <b>{e['pendientes']}</b> | Sincronizados: <b>{e['sincronizados']}</b></div>
    <div class="c"><div class="g">
    <a href="/malla/recolectar" style="background:#0284c7">📡 Recolectar ESP32</a>
    <a href="/malla/sinc" style="background:#10b981">☁️ Sincronizar Señal</a>
    <a href="/malla/test" style="background:#7c3aed">➕ Simular Paquete</a>
    <a href="/" style="background:#475569">🧠 Volver al Núcleo</a>
    </div></div>
    <div class="c"><b>Últimos Paquetes Capturados:</b><ul>{filas or '<li>Sin paquetes aún</li>'}</ul></div>
    </body></html>"""
