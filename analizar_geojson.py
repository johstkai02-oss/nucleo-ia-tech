import glob, json, os, math

rutas = glob.glob("/root/**/*topografia*.geojson", recursive=True) + glob.glob("/var/mobile/Containers/Data/Application/**/Documents/**/*topografia*.geojson", recursive=True)
if not rutas:
    print("📂 Aún no veo el archivo en /root. Mueve 'topografia_3d_finca.geojson' desde Descargas a iSH/root y vuelve a ejecutar.")
else:
    for r in rutas:
        print(f"\n✅ ARCHIVO DETECTADO: {os.path.basename(r)}")
        d = json.load(open(r))
        for f in d.get("features", []):
            capa = f["properties"].get("capa", "SinCapa")
            coords = f["geometry"]["coordinates"]
            pts = coords[0] if f["geometry"]["type"]=="Polygon" else (coords if f["geometry"]["type"]=="LineString" else [coords])
            zs = [p[2] for p in pts if len(p)>2]
            print(f"  🔹 Capa: {capa} | Vértices: {len(pts)}")
            for i, p in enumerate(pts):
                print(f"     V{i+1}: Lon={p[0]}, Lat={p[1]}, Z={p[2] if len(p)>2 else 'N/A'} m.s.n.m.")
            if zs:
                print(f"  ⛰️ Perfil Vertical Z: Mín={min(zs)}m | Máx={max(zs)}m | Desnivel ΔZ={round(max(zs)-min(zs),2)}m")
