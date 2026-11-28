import urllib.parse
from malla_lora import estado_malla, recolectar_esp32, sincronizar_nube, guardar_paquete, enviar_chat_lora

def render_malla(path):
    msg = ""
    ruta_base, _, query = path.partition("?")
    params = urllib.parse.parse_qs(query)

    if ruta_base == "/malla/recolectar":
        msg = recolectar_esp32()
    elif ruta_base == "/malla/sinc":
        msg = sincronizar_nube()
    elif ruta_base == "/malla/test":
        guardar_paquete("FINCA_RURAL_01", "PAGO+SENSOR", "USD 45.00 | 27.5C 78%")
        msg = "📥 Paquete rural guardado en bóveda SQLite"
    elif ruta_base == "/malla/chat":
        canal = params.get("canal", ["GENERAL"])
        texto = params.get("txt", [""])
        msg = enviar_chat_lora(canal, texto)

    e = estado_malla()
    señal = "🟢 CON SEÑAL (Listo para nube)" if e["online"] else "🔴 MODO CAMPO OFFLINE (Guardando en SQLite)"
    filas = "".join([f"<li style='margin:6px 0;font-size:13px'><b>[{u}]</b> {u}: {u} <small>({u})</small></li>" for u in e["ultimos"]])
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>Red Malla LoRa</title><style>
    body{{font-family:system-ui;background:#0f172a;color:#fff;padding:16px;max-width:500px;margin:auto}}
    .c{{background:#1e293b;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid #334155}}
    .g{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
    input,select,button{{width:100%;padding:11px;margin-top:6px;border-radius:8px;border:1px solid #475569;background:#0f172a;color:#fff;box-sizing:border-box;font-size:14px}}
    button{{background:#0284c7;border:none;font-weight:bold;cursor:pointer}}
    a{{display:block;text-align:center;padding:12px 6px;border-radius:10px;color:#fff;text-decoration:none;font-weight:bold;font-size:13px}}
    </style></head><body><h2>🌐 Gateway Red Malla LoRa</h2>
    {f"<div class='c' style='color:#34d399'>{msg}</div>" if msg else ""}
    <div class="c"><b>📻 Chat Corto & Emergencia (Sin Internet)</b>
    <form action="/malla/chat" method="get">
      <select name="canal">
        <option value="SOS_EMERGENCIA">🚨 SOS Emergencia General</option>
        <option value="FINCAS_AISLADAS">🌱 Fincas Aisladas</option>
        <option value="BRIGADAS_TECNICAS">🛠️ Brigadas Técnicas</option>
        <option value="TRANSPORTE_FLUVIAL">🚤 Transporte Fluvial / Río</option>
      </select>
      <input name="txt" maxlength="120" placeholder="Mensaje corto max 120 caracteres..." required>
      <button type="submit">📡 Transmitir por Radio LoRa</button>
    </form>
    <div class="g" style="margin-top:8px">
      <a href="/malla/chat?canal=SOS_EMERGENCIA&txt=ALERTA+MEDICA+SOLICITO+APOYO" style="background:#dc2626">🚨 SOS Médico</a>
      <a href="/malla/chat?canal=TRANSPORTE_FLUVIAL&txt=CRECIDA+DE+RIO+PRECAUCION" style="background:#d97706">🌊 Alerta Río</a>
    </div></div>
    <div class="c"><b>Estado Enlace:</b> {señal}<br><br>
    Pendientes: <b>{e['pendientes']}</b> | Sincronizados: <b>{e['sincronizados']}</b>
    <div class="g" style="margin-top:10px">
    <a href="/malla/recolectar" style="background:#0284c7">📡 Recolectar ESP32</a>
    <a href="/malla/sinc" style="background:#10b981">☁️ Sincronizar Señal</a>
    <a href="/malla/test" style="background:#7c3aed">➕ Simular Paquete</a>
    <a href="/" style="background:#475569">🧠 Volver al Núcleo</a>
    </div></div>
    <div class="c"><b>Últimos Mensajes y Paquetes:</b><ul>{filas or '<li>Sin registros aún</li>'}</ul></div>
    </body></html>"""
