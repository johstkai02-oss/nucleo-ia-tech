#!/bin/sh
echo "🚀 Instalando Estación Base Autónoma: Nucleo Central IA & Tech..."

# 1. Instalar dependencias mínimas si no existen (Debian/Raspberry Pi OS o Alpine)
if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update -qq && sudo apt-get install -y -qq python3 git avahi-daemon
elif command -v apk >/dev/null 2>&1; then
  apk add --no-cache python3 git
fi

# 2. Instalar comando global 'nucleo'
cp /root/nucleo_ia_tech/nucleo /usr/local/bin/nucleo 2>/dev/null || sudo cp ./nucleo /usr/local/bin/nucleo
chmod +x /usr/local/bin/nucleo /root/nucleo_ia_tech/*.sh 2>/dev/null

# 3. Configurar auto-arranque al encender la Raspberry Pi / Mini PC (systemd)
if command -v systemctl >/dev/null 2>&1; then
  sudo bash -c 'cat << SVC > /etc/systemd/system/nucleo-ia.service
[Unit]
Description=Estacion Base Autonoma Nucleo IA & Tech
After=network.target

[Service]
Type=forking
ExecStart=/usr/local/bin/nucleo
Restart=always

[Install]
WantedBy=multi-user.target
SVC'
  sudo systemctl daemon-reload
  sudo systemctl enable nucleo-ia.service
  sudo systemctl start nucleo-ia.service
fi

echo "✅ Estación Base lista y configurada con auto-arranque."
echo "🌐 Accede desde cualquier teléfono/PC en la red: http://$(hostname).local:8090"
