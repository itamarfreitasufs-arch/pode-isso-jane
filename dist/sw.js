/* Pode isso, Jane? — service worker.
   Sempre busca na rede primeiro: com internet, o app abre a versão publicada mais recente.
   Sem internet, usa a última cópia guardada. Não toca no contador (.php) nem em subpastas (ex.: teste/). */
var CACHE = 'jane-arquivos';
var BASE = new URL('./', self.location).pathname; /* /jane/ */
var ESSENCIAIS = ['./', 'estilo.css', 'app.js', 'motor.js', 'triagem.js', 'sql-wasm.js', 'sql-wasm.wasm', 'norma.sqlite',
  'manifest.webmanifest', 'icones/icone-192.png'];

function chave(url) { var u = new URL(url); u.search = ''; u.hash = ''; if (u.pathname === BASE + 'index.html') u.pathname = BASE; return u.href; }
function doApp(url) {
  var u = new URL(url);
  if (u.origin !== self.location.origin || u.pathname.indexOf(BASE) !== 0) return false;
  var resto = u.pathname.slice(BASE.length);
  if (/\.php$/i.test(resto)) return false;
  return resto === '' || resto === 'index.html' || resto.indexOf('/') < 0 || resto.indexOf('icones/') === 0;
}

self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(ESSENCIAIS.map(function (a) {
      var url = new URL(a, self.location).href;
      return fetch(url, { cache: 'no-cache' }).then(function (r) { if (r.ok) return c.put(chave(url), r); }).catch(function () {});
    }));
  }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('jane-') === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || !doApp(req.url)) return;
  var k = chave(req.url);
  e.respondWith(fetch(req).then(function (r) {
    if (r.ok && r.type === 'basic') { var copia = r.clone(); caches.open(CACHE).then(function (c) { c.put(k, copia); }); }
    return r;
  }).catch(function () {
    return caches.match(k).then(function (r) { return r || (req.mode === 'navigate' ? caches.match(chave(self.location.origin + BASE)) : null); })
      .then(function (r) { return r || Response.error(); });
  }));
});
