#!/bin/sh
echo "Limpiando cachés..."
rm -rf /root/.npm/_cacache /root/__pycache__
FECHA=$(date '+%Y%m%d_%H%M')
ARCHIVO="/root/nucleo_ia_tech/respaldos/sistema_${FECHA}.tar.gz"
tar -czf "$ARCHIVO" /root/*.py /root/fabrica_servicios_es /root/matriz_sensorial_os 2>/dev/null
echo "Listo: $ARCHIVO"
du -h "$ARCHIVO"
