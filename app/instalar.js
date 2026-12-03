/* Pode isso, Jane? — convite para instalar no celular (sem loja). */
(function () {
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(function () {});
  var box = document.getElementById('instala'), go = document.getElementById('instala-go'), no = document.getElementById('instala-no'),
      and = document.getElementById('instala-and'), link = document.getElementById('instala-link'), ev = null;
  if (!box) return;
  var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
  var ua = navigator.userAgent || '', ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var sistema = ios ? 'iphone' : /Android/.test(ua) ? 'android' : 'outro';
  /* Contador: só o evento e o sistema; a marca de "já contado" fica só neste aparelho. */
  function conta(e) { try { if (navigator.sendBeacon && /^https?:$/.test(location.protocol)) navigator.sendBeacon('conta.php', new URLSearchParams({ e: e, s: sistema })); } catch (x) {} }
  window.addEventListener('appinstalled', function () { conta('instalou'); });
  if (standalone) {
    try { if (!localStorage.getItem('jane-app-contado')) { localStorage.setItem('jane-app-contado', '1'); conta('app'); } } catch (x) {}
    return;
  }
  var movel = ios || /Android/.test(ua) || (window.matchMedia && matchMedia('(pointer:coarse)').matches);
  var forca = /[?&]instalar=1/.test(location.search);
  function lido() { try { var v = +localStorage.getItem('jane-instala'); return v > 0 && Date.now() - v < 2592000000; } catch (x) { return false; } }
  function marca() { try { localStorage.setItem('jane-instala', String(Date.now())); } catch (x) {} }
  function abre() { box.hidden = false; }
  function fecha() { box.hidden = true; marca(); }
  if (ios) box.classList.add('ios');
  if (movel || forca) link.hidden = false;
  if (forca || (movel && !lido())) abre();
  window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); ev = e; go.hidden = false; and.hidden = true; link.hidden = false; });
  go.addEventListener('click', function () { if (!ev) return; ev.prompt(); ev.userChoice.then(function () { ev = null; fecha(); }); });
  no.addEventListener('click', fecha);
  link.querySelector('a').addEventListener('click', function (e) { e.preventDefault(); abre(); box.scrollIntoView({ block: 'center' }); });
  window.addEventListener('appinstalled', function () { box.hidden = true; link.hidden = true; marca(); });
})();
