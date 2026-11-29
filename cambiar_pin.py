import hashlib, json, re, os

nuevo = input("🔑 Nuevo PIN: ").strip()
if len(nuevo) < 4:
    print("❌ Mínimo 4 dígitos/caracteres.")
    exit()

cfg = json.load(open('config_privada.json')) if os.path.exists('config_privada.json') else {}
cfg['pin'] = nuevo
json.dump(cfg, open('config_privada.json', 'w'), indent=2)

h = hashlib.sha256(nuevo.encode()).hexdigest()
f = 'modulos/mapeo_superficie.html'
open(f, 'w').write(re.sub(r'hex!=="[a-f0-9]{64}"', f'hex!=="{h}"', open(f).read()))

print("✅ PIN actualizado en bóveda local y blindado.")
os.system('git add modulos/mapeo_superficie.html && git commit -m "Actualizar huella PIN" && git push')
