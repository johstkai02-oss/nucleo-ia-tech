const CACHE='nucleo-v1';
const FILES=['./','./index.html','./modulos/mapeo_superficie.html','./modulos/simulador_video.html','./modulos/folleto_comercial.html','./modulos/edge_agro_ai.html','./modulos/trazabilidad_qr.html','./lib/qr_gen.js','./lib/qr_scan.js'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))));
self.addEventListener('fetch',e=>e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request))));
