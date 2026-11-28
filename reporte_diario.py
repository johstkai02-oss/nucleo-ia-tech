import os, sqlite3, time
from inteligencia import diagnosticar

def generar():
    hoy = time.strftime("%Y-%m-%d")
    d = diagnosticar()
    sensor = "Sin datos"
    if os.path.exists("/root/matriz_sensorial_os/sensores.txt"):
        with open("/root/matriz_sensorial_os/sensores.txt", "r", errors="ignore") as f:
            sensor = f.read().strip() or "Sin datos"

    txt_path = f"/root/nucleo_ia_tech/reportes/reporte_{hoy}.txt"
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(f"=== REPORTE DIARIO ({hoy}) ===\n")
        f.write(f"Ventas Fabrica: {d['ventas']}\n")
        f.write(f"Pagos LoRa Pendientes: {d['pagos_lora']} (${d['usd_pendiente']})\n")
        f.write(f"Ultimos Sensores: {sensor}\n")
        f.write(f"Estado: {', '.join(d['alertas'])}\n")

    csv_path = "/root/nucleo_ia_tech/reportes/historico_diario.csv"
    nuevo = not os.path.exists(csv_path)
    with open(csv_path, "a", encoding="utf-8") as f:
        if nuevo:
            f.write("Fecha,Ventas_Fabrica,Pagos_LoRa,Monto_LoRa_USD,Sensores\n")
        f.write(f"{hoy},{d['ventas']},{d['pagos_lora']},{d['usd_pendiente']},\"{sensor}\"\n")
    return txt_path

if __name__ == "__main__":
    print("Generado:", generar())
