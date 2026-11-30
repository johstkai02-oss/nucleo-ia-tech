const CACHE = "nucleo-v3";
const ARCHIVOS = [
  './',
  './index.html',
  './manifest.json',
  './modulos/campo_pro.html',
  './modulos/demo_60s.html',
  './modulos/edge_agro_ai.html',
  './modulos/folleto_comercial.html',
  './modulos/gemelo_3d.html',
  './modulos/mapeo_superficie.html',
  './modulos/piloto_15dias.html',
  './modulos/plano_horizonte.html',
  './modulos/simulador_video.html',
  './modulos/trazabilidad_qr.html',
  './lib/qr_gen.js',
  './lib/qr_scan.js'
];

self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARCHIVOS)));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))));
});

self.addEventListener('fetch', e => {
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request).catch(() => caches.match('./index.html'))));
});
