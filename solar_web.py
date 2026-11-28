import urllib.parse, urllib.request
from solar_riego import leer_y_controlar

def render_solar(path):
    _, _, query = path.partition("?")
    p = urllib.parse.parse_qs(query)
    vb = float(p.get("vb", ["12.4"])[0])
    vp = float(p.get("vp", ["18.2"])[0])
    aviso = ""

    if "riego" in p:
        act = p["riego"][0]
        try:
            urllib.request.urlopen(f"http://192.168.4{act}", timeout=1)
            aviso = f"💧 Electroválvula de Riego: {act.upper()} enviada al ESP32"
        except Exception:
            aviso = f"💧 Orden de Riego ({act.upper()}) lista (ESP32 fuera de WiFi)"

    d = leer_y_controlar(vb, vp)
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
    <meta name="viewport" content="width=device-width,initial-scale=1"><title>Microrred Solar</title><style>
    body{{font-family:system-ui;background:#0f172a;color:#fff;padding:16px;max-width:500px;margin:auto}}
    .c{{background:#1e293b;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid #334155}}
    .g{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
    input,button{{width:100%;padding:10px;margin-top:6px;border-radius:8px;border:1px solid #475569;background:#0f172a;color:#fff;box-sizing:border-box}}
    button{{background:#0284c7;border:none;font-weight:bold;cursor:pointer}}
    a{{display:block;text-align:center;padding:12px 6px;border-radius:10px;color:#fff;text-decoration:none;font-weight:bold;font-size:13px}}
    </style></head><body><h2>☀️ Microrred Solar & Riego</h2>
    {f"<div class='c' style='color:#34d399'>{aviso}</div>" if aviso else ""}
    <div class="c"><b>Fuente:</b> {d['fuente']}<br><br>
    🔋 Batería: <b>{d['v_bat']} V</b> ({d['pct']}%) | ⏳ Autonomía: <b>{d['horas']} h</b><br>
    ☀️ Panel Solar: <b>{d['v_panel']} V</b><br>
    ⚡ Cargas No Esenciales: <b>{d['cargas']}</b></div>
    <div class="c"><b>💧 Automatización de Riego (ESP32)</b><div class="g" style="margin-top:8px">
    <a href="/solar?riego=on&vb={vb}&vp={vp}" style="background:#059669">💦 Activar Riego (10m)</a>
    <a href="/solar?riego=fertActivar Riego</a>vb={vb}Activar Riego</a>vp={vp}" style="background:#0d9488">🧪 Fertirrigar (10m)</a>
    <a href="/solar?riego=off&vb={vb}&vp={vp}" style="background:#dc2626">🛑 Detener Riego</a>
    </div></div>
    <div class="c"><b>🧪 Probar Escenarios (Noche / Nublado / Sol)</b>
    <form action="/solar" method="get">
      <div style="display:flex;gap:6px">
        <input name="vb" type="number" step="0.1" value="{vb}" placeholder="Batería V">
        <input name="vp" type="number" step="0.1" value="{vp}" placeholder="Panel Solar V">
      </div>
      <button type="submit">Calcular Autonomía y Controlar Cargas</button>
    </form>
    <div class="g" style="margin-top:8px">
      <a href="/solar?vb=12.1&vp=1.2" style="background:#4f46e5">🌙 Simular Noche/Nublado</a>
      <a href="/" style="background:#475569">🧠 Volver al Núcleo</a>
    </div></div></body></html>"""
