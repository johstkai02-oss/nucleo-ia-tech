const CACHE = "nucleo-v1795972636";
const ARCHIVOS = ['./','./index.html','./manifest.json','./modulos/mapeo_superficie.html','./modulos/simulador_v1795972636ideo.html','./modulos/folleto_comercial.html','./modulos/edge_agro_ai.html','./modulos/trazabilidad_qr.html','./modulos/piloto_15dias.html','./lib/qr_gen.js','./lib/qr_scan.js'];
self.addEv1795972636entListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARCHIVOS))); });
self.addEv1795972636entListener('activ1795972636ate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))); });
self.addEv1795972636entListener('fetch', e => { e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).catch(() => caches.match('./index.html')))); });
