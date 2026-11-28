import os, subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from inteligencia import diagnosticar
from reporte_diario import generar
from pwa import MANIFEST, ICONO_SVG
from rutas import MODULOS
from malla_web import render_malla
from solar_web import render_solar
from exportador import ultimo_respaldo, enlaces_envio
from licencia_kit import info_kit

BOTON_FLOTANTE = b"""<a href="/" style="position:fixed;top:12px;right:12px;z-index:2147483647;background:#0284c7;color:#fff;padding:8px 14px;border-radius:20px;font-family:system-ui;font-size:13px;font-weight:bold;text-decoration:none;box-shadow:0 4px 12px rgba(0,0,0,0.4);border:1px solid #38bdf8">N\xc3\xbacleo</a>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/solar"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(render_solar(self.path).encode("utf-8"))
            return
        if self.path.startswith("/malla"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(render_malla(self.path).encode("utf-8"))
            return
        if self.path == "/manifest.json":
            self.send_response(200)
            self.send_header("Content-Type", "application/manifest+json; charset=utf-8")
            self.end_headers()
            self.wfile.write(MANIFEST.encode("utf-8"))
            return
        if self.path in ["/lib/qr_gen.js", "/lib/qr_scan.js"]:
            p = "/root/nucleo_ia_tech" + self.path
            if os.path.exists(p):
                with open(p, "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-Type", "application/javascript")
                    self.end_headers()
                    self.wfile.write(f.read())
                return
        if self.path == "/icon.svg":
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml")
            self.end_headers()
            self.wfile.write(ICONO_SVG.encode("utf-8"))
            return
        if self.path == "/descargar_tar":
            tar = ultimo_respaldo()
            if tar and os.path.exists(tar):
                with open(tar, "rb") as f:
                    self.send_response(200)
                    self.send_header("Content-Type", "application/gzip")
                    self.send_header("Content-Disposition", f"attachment; filename={os.path.basename(tar)}")
                    self.end_headers()
                    self.wfile.write(f.read())
                return
        if self.path in MODULOS and os.path.exists(MODULOS[self.path]):
            ctype = "text/csv; charset=utf-8" if self.path == "/csv" else "text/html; charset=utf-8"
            with open(MODULOS[self.path], "rb") as f:
                contenido = f.read()
            if self.path != "/csv":
                contenido = contenido + BOTON_FLOTANTE
            self.send_response(200)
            self.send_header("Content-Type", ctype)
            self.end_headers()
            self.wfile.write(contenido)
            return
        msg = ""
        if self.path == "/comprimir":
            subprocess.run(["/root/nucleo_ia_tech/compresor.sh"])
            msg = "✅ Respaldo comprimido creado"
        elif self.path == "/lora":
            subprocess.run(["python3", "/root/lora_nodo.py"])
            msg = "📡 Sincronización LoRa ejecutada"
        elif self.path == "/reporte":
            ruta = generar()
            with open(ruta, "r", encoding="utf-8") as f:
                msg = f"<pre style='margin:0;white-space:pre-wrap;font-size:13px'>{f.read()}</pre>"
        elif self.path == "/instalar":
            msg = "📲 <b>iPhone/iPad:</b> Compartir (⬆️) &rarr; <i>Agregar a inicio</i>.<br>💻 <b>Mac/Linux/PC:</b> Toca <i>Instalar App</i> en el navegador."

        d = diagnosticar()
        gmail_url, wa_url = enlaces_envio()
        alertas = "".join([f"<li>⚡ {a}</li>" for a in d["alertas"]])
        html = f"""<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
        <meta name="viewport" content="width=device-width,initial-scale=1">
        <meta name="apple-mobile-web-app-capable" content="yes">
        <link rel="manifest" href="/manifest.json"><link rel="icon" href="/icon.svg">
        <link rel="apple-touch-icon" href="/icon.svg"><title>Núcleo IA</title><style>
        body{{font-family:system-ui;background:#0f172a;color:#fff;padding:16px;max-width:500px;margin:auto}}
        .c{{background:#1e293b;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid #334155}}
        .g{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
        a{{display:block;text-align:center;padding:13px 6px;border-radius:10px;color:#fff;text-decoration:none;font-weight:bold;font-size:14px}}
        </style></head><body><h2>🧠 Núcleo Central IA</h2>
        {f"<div class='c' style='color:#34d399'>{msg}</div>" if msg else ""}
        <div class="c"><b>Diagnóstico:</b><ul>{alertas}</ul>
        <p>LoRa: <b>{d['pagos_lora']}</b> (${d['usd_pendiente']}) | Ventas: <b>{d['ventas']}</b></p></div>
        <div class="c"><b>🚀 Ecosistemas</b><div class="g" style="margin-top:8px">
        <a href="/solar" style="background:#d97706">☀️ Microrred Solar</a>
        <a href="/trazabilidad" style="background:#059669">🏷️ Pasaporte QR</a>
        <a href="/edge_ai" style="background:#16a34a">🌿 Edge AI Cultivos</a>
        <a href="/malla" style="background:#0d9488">🌐 Red Malla LoRa</a>
        <a href="/campo" style="background:#0284c7">🛰️ Centro Campo Pro</a>
        <a href="/fabrica" style="background:#2563eb">🏭 Fábrica Servicios</a>
        <a href="/robotica" style="background:#7c3aed">🤖 Robótica ESP32</a>
        <a href="/rf" style="background:#0891b2">📶 Analizador RF</a>
        <a href="/antenas" style="background:#0d9488">📡 Orientar Antenas</a>
        <a href="/vhf" style="background:#4f46e5">📻 Alcance VHF/UHF</a>
        <a href="/agropay" style="background:#059669">💳 Kiosco AgroPay</a>
        <a href="/vivero" style="background:#16a34a">🌱 Vivero Amazónico</a>
        <a href="/bio" style="background:#db2777">🧬 Bioinformática</a>
        <a href="/radar" style="background:#ea580c">✈️ Radar ADS-B 1090</a>
        </div></div>
        <div class="c"><b>📤 Exportar & Enviar</b><div class="g" style="margin-top:8px">
        <a href="/gemelo_3d" style="background:#7c3aed">🌌 Gemelo 3D & Visión</a>
        <a href="/mapeo_gps" style="background:#0284c7">🧭 Estación Topográfica 3D (1m)</a>
        <a href="/piloto15" style="background:#0d9488">📋 Piloto 15 Días</a>
        <a href="/simulador_video" style="background:#9333ea">▶️ Video Demo Auto</a>
        <a href="/demo60" style="background:#e11d48">🎬 Demo Video 60s</a>
        <a href="/folleto" style="background:#059669">📄 Ficha Ventas PDF</a>
        <a href="/descargar_tar" style="background:#0369a1">📥 Guardar .tar.gz</a>
        <a href="/csv" style="background:#b45309">📑 Guardar CSV</a>
        <a href="{gmail_url}" style="background:#dc2626">✉️ Enviar a Gmail</a>
        <a href="{wa_url}" style="background:#16a34a">💬 Enviar WhatsApp</a>
        </div></div>
        <div class="c"><b>⚙️ Utilidades</b><div class="g" style="margin-top:8px">
        <a href="/reporte" style="background:#d97706">📊 Reporte TXT Hoy</a>
        <a href="/comprimir" style="background:#0284c7">📦 Comprimir Todo</a>
        <a href="/lora" style="background:#10b981">📡 Enviar LoRa</a>
        <a href="/instalar" style="background:#6366f1">📲 Instalar en Inicio</a>
        </div><a href="/" style="background:#475569;margin-top:8px">🔄 Actualizar</a></div></body></html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

HTTPServer(("0.0.0.0", 8090), Handler).serve_forever()
