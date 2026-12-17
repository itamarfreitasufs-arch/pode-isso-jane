<?php
// Pode isso, Jane? Painel das sugestões. Abre com a mesma chave do contador (contagem/chave.txt):
// painel_sugestoes.php?k=CHAVE   (acrescente &tipo=... para filtrar e &csv=1 para baixar a planilha)
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex, nofollow');
$chave = @trim((string) file_get_contents(__DIR__ . '/contagem/chave.txt'));
if (strlen($chave) < 12 || !hash_equals($chave, (string) ($_GET['k'] ?? ''))) { http_response_code(404); header('Content-Type: text/plain; charset=utf-8'); echo 'Não encontrado.'; exit; }
date_default_timezone_set('America/Sao_Paulo');
const NOMES_PERFIS = ['basico' => 'Estudante · fundamental e médio', 'graduacao' => 'Estudante · graduação', 'pos' => 'Estudante · pós-graduação',
  'profBasico' => 'Professor · fundamental e médio', 'profSuperior' => 'Professor · graduação e pós', 'gestorEscolar' => 'Gestor escolar', 'responsavel' => 'Pai, mãe ou responsável'];
$todas = [];
foreach (glob(__DIR__ . '/sugestoes/*.jsonl') ?: [] as $arq)
  foreach (file($arq, FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $l) { $d = json_decode($l, true); if (is_array($d)) $todas[] = $d; }
usort($todas, fn($a, $b) => strcmp(($b['dia'] ?? '') . ($b['hora'] ?? ''), ($a['dia'] ?? '') . ($a['hora'] ?? '')));
$perguntas = [];
try {
  $db = new PDO('sqlite:' . __DIR__ . '/norma.sqlite', null, null, [PDO::SQLITE_ATTR_OPEN_FLAGS => PDO::SQLITE_OPEN_READONLY]);
  foreach ($db->query('SELECT id, pergunta FROM situacao') as $l) $perguntas[$l['id']] = $l['pergunta'];
} catch (Throwable $t) {}
$tipo = (string) ($_GET['tipo'] ?? '');
$rs = $tipo === '' ? $todas : array_values(array_filter($todas, fn($r) => ($r['tipo'] ?? '') === $tipo));
if (isset($_GET['csv'])) {
  header('Content-Type: text/csv; charset=utf-8');
  header('Content-Disposition: attachment; filename="sugestoes_jane.csv"');
  $o = fopen('php://output', 'w'); fwrite($o, "\xEF\xBB\xBF");
  fputcsv($o, ['Dia', 'Hora', 'Versão', 'Perfil', 'Ficha', 'Situação da ficha', 'Tipo', 'Sugestão', 'Consultou', 'Errada', 'Não achou', 'Frases difíceis', 'Ajudou (0-10)'], ';');
  foreach ($rs as $r) fputcsv($o, [$r['dia'] ?? '', $r['hora'] ?? '', $r['versao'] ?? '', NOMES_PERFIS[$r['perfil'] ?? ''] ?? '', $r['ficha'] ?? '',
    $perguntas[$r['ficha'] ?? ''] ?? '', $r['tipo'] ?? '', $r['texto'] ?? '',
    ...array_map(fn($c) => $r['notas'][$c] ?? '', ['consultou', 'errada', 'nao_achou', 'dificeis', 'ajudou'])], ';');
  exit;
}
header('Content-Type: text/html; charset=utf-8');
$h = fn($s) => htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8');
$tipos = array_count_values(array_map(fn($r) => $r['tipo'] ?? '', $todas));
arsort($tipos);
$fichas = array_count_values(array_filter(array_map(fn($r) => $r['ficha'] ?? '', $todas)));
arsort($fichas);
$q = fn($extra = []) => '?' . http_build_query(array_merge(['k' => $_GET['k']], $extra));
?><!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow"><title>Jane · sugestões</title>
<style>
:root{--fundo:#f6f5f1;--texto:#1d1d1b;--suave:#5d5b55;--linha:#dcd9d0;--cartao:#fff}
@media (prefers-color-scheme:dark){:root{--fundo:#1b1b19;--texto:#eceae4;--suave:#a9a69e;--linha:#3a3934;--cartao:#252522}}
body{margin:0;background:var(--fundo);color:var(--texto);font:16px/1.45 system-ui,sans-serif}
main{max-width:860px;margin:0 auto;padding:16px}
h1{font-size:1.4rem;margin:.5rem 0 0}.sub{color:var(--suave);margin:.2rem 0 1rem;font-size:.9rem}
h2{font-size:1.05rem;margin:1.4rem 0 .4rem}
.tabela{overflow-x:auto}table{border-collapse:collapse;width:100%;background:var(--cartao);font-size:.92rem}
th,td{border-bottom:1px solid var(--linha);padding:6px 8px;text-align:left;vertical-align:top}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
nav a{margin-right:.8rem;display:inline-block;padding:2px 0}a{color:inherit}
p.nota{color:var(--suave);font-size:.85rem}.peq{color:var(--suave);font-size:.82rem}
</style></head><body><main>
<h1>Jane · sugestões dos usuários</h1>
<p class="sub">Atualizado em <?= $h(date('d/m/Y H:i')) ?> (Brasília). <?= count($todas) ?> sugestões no total. <a href="<?= $h($q(array_merge($tipo !== '' ? ['tipo' => $tipo] : [], ['csv' => 1]))) ?>">Baixar planilha (CSV)</a> · <a href="<?= $h('painel.php?' . http_build_query(['k' => $_GET['k']])) ?>">Contador de visitas</a></p>
<?php if ($tipos): ?><nav><a href="<?= $h($q()) ?>">Todas</a><?php foreach ($tipos as $t => $n): ?><a href="<?= $h($q(['tipo' => $t])) ?>"><?= $h($t) ?> (<?= $n ?>)</a><?php endforeach; ?></nav><?php endif; ?>
<?php $ft = array_values(array_filter($todas, fn($r) => is_array($r['notas'] ?? null))); if ($ft):
  $soma = fn($c) => array_sum(array_map(fn($r) => (int) ($r['notas'][$c] ?? 0), $ft)); ?>
<h2>Fichas do avaliador</h2>
<div class="tabela"><table><tr><th>Ficha do avaliador</th><th class="n">Total</th></tr>
<tr><td>Fichas recebidas</td><td class="n"><?= count($ft) ?></td></tr>
<tr><td>Situações consultadas</td><td class="n"><?= $soma('consultou') ?></td></tr>
<tr><td>Respostas que pareceram erradas ou incompletas</td><td class="n"><?= $soma('errada') ?></td></tr>
<tr><td>Situações não achadas</td><td class="n"><?= $soma('nao_achou') ?></td></tr>
<tr><td>Frases difíceis</td><td class="n"><?= $soma('dificeis') ?></td></tr>
<tr><td>Quanto o Jane ajudou (média, 0 a 10)</td><td class="n"><?= number_format($soma('ajudou') / count($ft), 1, ',', '') ?></td></tr>
</table></div>
<?php endif; ?>
<?php if ($fichas): ?><h2>Fichas mais apontadas</h2>
<div class="tabela"><table><tr><th>Ficha</th><th class="n">Sugestões</th></tr>
<?php foreach (array_slice($fichas, 0, 10, true) as $f => $n): ?><tr><td><?= $h($perguntas[$f] ?? $f) ?> <span class="peq">(<?= $h($f) ?>)</span></td><td class="n"><?= $n ?></td></tr><?php endforeach; ?>
</table></div><?php endif; ?>
<h2><?= $tipo === '' ? 'Todas as sugestões' : $h($tipo) ?>, das mais novas às mais antigas</h2>
<div class="tabela"><table><tr><th>Quando</th><th>Onde</th><th>Sugestão</th></tr>
<?php if (!$rs): ?><tr><td colspan="3">Ainda nenhuma.</td></tr><?php endif; foreach ($rs as $r):
  $f = $r['ficha'] ?? ''; $p = $r['perfil'] ?? ''; $a = $r['assunto'] ?? '';
  $link = $f !== '' && $p !== '' && $a !== '' ? './#' . rawurlencode($p) . '/' . rawurlencode($a) . '/' . rawurlencode($f) : ''; ?>
<tr><td class="n"><?= $h(implode('/', array_reverse(explode('-', $r['dia'] ?? '')))) ?><br><span class="peq"><?= $h($r['hora'] ?? '') ?> · v<?= $h($r['versao'] ?? '') ?></span></td>
<td><?= $h(NOMES_PERFIS[$p] ?? 'Perfil não escolhido') ?><br><span class="peq"><?php if ($f !== ''): ?><?= $link ? '<a href="' . $h($link) . '" target="_blank" rel="noopener">' : '' ?><?= $h($perguntas[$f] ?? $f) ?><?= $link ? '</a>' : '' ?><?php else: ?><?= ($r['tipo'] ?? '') === 'Ficha do avaliador' ? 'Teste e ficha' : 'Caixa do rodapé' ?><?php endif; ?></span></td>
<td><b><?= $h($r['tipo'] ?? '') ?></b><?php if (is_array($r['notas'] ?? null)): $nt = $r['notas']; ?><br><span class="peq">consultou <?= (int) $nt['consultou'] ?> · errada <?= (int) $nt['errada'] ?> · não achou <?= (int) $nt['nao_achou'] ?> · frases difíceis <?= (int) $nt['dificeis'] ?> · ajudou <?= (int) $nt['ajudou'] ?>/10</span><?php endif; ?><br><?= $h($r['texto'] ?? '') ?></td></tr>
<?php endforeach; ?></table></div>
<p class="nota">A caixa não grava nome, IP, navegador nem cookie: só o dia, a hora, a versão, o perfil e a ficha abertos e o que a pessoa escreveu. E-mails e números com 8 ou mais algarismos (CPF, telefone, matrícula) são apagados do texto antes de gravar. Para apagar uma sugestão, apague a linha no arquivo sugestoes/AAAA-MM.jsonl pelo gerenciador de arquivos.</p>
</main></body></html>
