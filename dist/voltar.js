// Botão "Voltar" do Jane: aparece quando há perfil, assunto ou ficha abertos e desfaz um passo,
// como o Voltar do navegador. Serve sobretudo ao app instalado, que não tem barra de ferramentas.
(function () {
  if (typeof history === 'undefined' || !history.pushState || document.getElementById('jane-voltar')) return;

  // Cada passo dado dentro do Jane fica marcado, para o botão saber se o passo anterior ainda é do Jane.
  var empurrar = history.pushState;
  history.pushState = function (estado, titulo, url) {
    var n = ((history.state && history.state.jane) || 0) + 1;
    var r = empurrar.call(history, {jane: n}, titulo, url);
    atualizar();
    return r;
  };

  var css = document.createElement('style');
  css.textContent =
    '#jane-voltar{position:fixed;left:max(14px,env(safe-area-inset-left));bottom:max(14px,env(safe-area-inset-bottom));z-index:50;' +
    'display:inline-flex;align-items:center;gap:.4em;padding:.6em 1.05em;border:0;border-radius:999px;' +
    'background:#133b32;color:#fff;font-family:inherit;font-size:1rem;font-weight:600;line-height:1.2;cursor:pointer;' +
    'box-shadow:0 2px 10px rgba(0,0,0,.28);-webkit-tap-highlight-color:transparent}' +
    '#jane-voltar[hidden]{display:none}' +
    '#jane-voltar:hover{background:#0e2d26}' +
    '#jane-voltar:focus-visible{outline:3px solid #a34e18;outline-offset:2px}' +
    '@media print{#jane-voltar{display:none}}';
  document.head.appendChild(css);

  var botao = document.createElement('button');
  botao.type = 'button';
  botao.id = 'jane-voltar';
  botao.setAttribute('aria-label', 'Voltar à tela anterior');
  botao.innerHTML = '<span aria-hidden="true">←</span> Voltar';
  botao.hidden = true;
  document.body.appendChild(botao);

  function partes() {
    return decodeURIComponent(location.hash.slice(1)).split('/').filter(Boolean);
  }
  function atualizar() {
    botao.hidden = partes().length === 0;
  }

  botao.addEventListener('click', function () {
    if (history.state && history.state.jane > 0) {
      history.back();
      return;
    }
    // Ficha aberta direto por um link (sem passo anterior no Jane): sobe um nível.
    var acima = partes().slice(0, -1);
    empurrar.call(history, null, '', acima.length ? '#' + acima.join('/') : location.pathname + location.search);
    window.dispatchEvent(new PopStateEvent('popstate'));
    atualizar();
  });

  window.addEventListener('popstate', atualizar);
  window.addEventListener('hashchange', atualizar);
  window.addEventListener('pageshow', atualizar);
  atualizar();
})();
