<?php
// Pode isso, Jane? Recebe uma sugestão escrita pela pessoa na caixa "Sugerir melhoria".
// Recebe também a "Ficha do avaliador" (teste-e-ficha.html), com cinco números.
// Grava em sugestoes/AAAA-MM.jsonl só o dia, a hora, a versão, o perfil, o assunto, o código da ficha, o tipo e o texto.
// Não grava IP, navegador, cookie nem identificador. E-mails e números longos (CPF, telefone, matrícula) saem do texto.
header('Cache-Control: no-store');
header('Content-Type: text/plain; charset=utf-8');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); exit; }
// Campo-isca: invisível para pessoas; se vier preenchido, é robô. Responde como se tivesse gravado.
if (trim((string) ($_POST['site'] ?? '')) !== '') { http_response_code(204); exit; }
const PERFIS = ['basico', 'graduacao', 'pos', 'profBasico', 'profSuperior', 'gestorEscolar', 'responsavel'];
const TIPOS = ['A resposta está errada ou incompleta', 'O texto está difícil de entender', 'Minha situação é outra',
  'Faltou uma situação', 'Achei um erro', 'Outra sugestão', 'Ficha do avaliador'];
$codigo = fn($k) => preg_match('/^[a-z0-9_]{1,40}$/', (string) ($_POST[$k] ?? '')) ? $_POST[$k] : '';
$texto = trim(preg_replace('/\s+/u', ' ', (string) ($_POST['x'] ?? '')));
$texto = mb_substr($texto, 0, 600);
$texto = preg_replace('/[\w.+\-]+@[\w\-]+(\.[\w\-]+)+/u', '[e-mail removido]', $texto);
// 8 ou mais algarismos seguidos (com ponto, traço, espaço ou parênteses no meio): CPF, telefone, matrícula.
// A barra não conta como separador, para "494/2026" e "1/2026" ficarem.
$texto = preg_replace('/\(?\d(?:[\s.\-()]*\d){7,}/u', '[número removido]', $texto);
// Ficha do avaliador (teste-e-ficha.html): cinco números; o comentário é opcional.
$ficha = ($_POST['t'] ?? '') === 'Ficha do avaliador';
$num = function ($k, $max) { $v = (string) ($_POST[$k] ?? ''); return preg_match('/^\d{1,3}$/', $v) && (int) $v <= $max ? (int) $v : null; };
$notas = $ficha ? ['consultou' => $num('n1', 999), 'errada' => $num('n2', 999), 'nao_achou' => $num('n3', 999), 'dificeis' => $num('n4', 999), 'ajudou' => $num('n5', 10)] : null;
if ($ficha && in_array(null, $notas, true)) { http_response_code(400); echo 'incompleta'; exit; }
if (!$ficha && mb_strlen($texto) < 5) { http_response_code(400); echo 'vazio'; exit; }
date_default_timezone_set('America/Sao_Paulo');
$r = ['dia' => date('Y-m-d'), 'hora' => date('H:i'),
      'versao' => preg_match('/^\d+\.\d+$/', (string) ($_POST['v'] ?? '')) ? $_POST['v'] : '',
      'perfil' => in_array($_POST['p'] ?? '', PERFIS, true) ? $_POST['p'] : '',
      'assunto' => $codigo('a'), 'ficha' => $codigo('f'),
      'tipo' => in_array($_POST['t'] ?? '', TIPOS, true) ? $_POST['t'] : 'Outra sugestão',
      'texto' => $texto];
if ($ficha) $r['notas'] = $notas;
$pasta = __DIR__ . '/sugestoes';
$arquivo = $pasta . '/' . date('Y-m') . '.jsonl';
// Freio contra enxurrada: até 2 MB por mês (cerca de 3 mil sugestões).
if (is_file($arquivo) && filesize($arquivo) > 2000000) { http_response_code(507); exit; }
$h = @fopen($arquivo, 'a');
if (!$h) { http_response_code(500); exit; }
if (flock($h, LOCK_EX)) { fwrite($h, json_encode($r, JSON_UNESCAPED_UNICODE) . "\n"); fflush($h); flock($h, LOCK_UN); }
fclose($h);
http_response_code(204);
