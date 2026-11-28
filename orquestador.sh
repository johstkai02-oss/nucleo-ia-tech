#!/bin/sh
echo "=== ORQUESTADOR CENTRAL IA & TECH ==="
python3 /root/nucleo_ia_tech/inteligencia.py
[ -f /root/puente_sensorial.py ] && python3 -c "import puente_sensorial; print('Sensores:', puente_sensorial.sincronizar_matriz())" 2>/dev/null
echo "====================================="
