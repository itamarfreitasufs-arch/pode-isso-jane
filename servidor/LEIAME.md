# Contador de visitas (opcional)

O app funciona sem esta pasta. Ela serve a quem hospeda o Jane num servidor com PHP e quer saber quantas pessoas usam o app.

## Instalação

Copie `conta.php`, `painel.php` e a pasta `contagem/` (com o `.htaccess`) para a mesma pasta de `app/`. O servidor precisa permitir que o PHP grave em `contagem/`.

## O que é gravado

`conta.php` soma, por dia, o tipo de uso (visita, perfil escolhido, ficha aberta, dúvida escrita, busca na norma), o perfil e o código da ficha, em `contagem/AAAA-MM.json`. **Não grava IP, navegador, hora, cookie nem nada do que a pessoa escreve.** Eventos e perfis fora da lista são recusados, e cada dia aceita no máximo 400 chaves. Uma visita é uma aba aberta; recarregar não conta de novo.

Desde a 5.24, conta também a instalação no celular: `instalou` (aviso do navegador, só Android e computador) e `app` (primeira abertura pelo ícone, uma vez por aparelho), com o sistema (`android`, `iphone` ou `outro`). O número é aproximado.

Por GET, `conta.php` devolve só o total de visitas, que o app mostra discreto no rodapé.

## Painel

`painel.php?k=CHAVE` mostra os totais por dia, por perfil e por ficha. A chave fica em `contagem/chave.txt`, que **você cria no servidor** com uma sequência aleatória de pelo menos 12 caracteres (por exemplo, a saída de `openssl rand -hex 16`). Nunca coloque esse arquivo no repositório; o `.gitignore` já o exclui. O `.htaccess` fecha a pasta `contagem/` ao navegador.

## Sugestões (desde a 5.27)

Copie também `sugestao.php`, `painel_sugestoes.php` e a pasta `sugestoes/` (com o `.htaccess`) para a mesma pasta de `app/`. O servidor precisa permitir que o PHP grave em `sugestoes/`.

No fim de cada ficha, a pessoa pode abrir a caixa "Sugerir melhoria nesta resposta"; na página `teste-e-ficha.html`, preencher a ficha do avaliador (cinco números e um comentário). `sugestao.php` grava em `sugestoes/AAAA-MM.jsonl` o dia, a hora, a versão do app, o perfil, o assunto, o código da ficha aberta, o tipo escolhido e o texto. **Não grava IP, navegador nem cookie**; e-mails e números com 8 ou mais algarismos (CPF, telefone, matrícula) são trocados por `[e-mail removido]` e `[número removido]` antes de gravar. Um campo invisível recusa robôs, e cada mês aceita até 2 MB.

`painel_sugestoes.php?k=CHAVE` (a mesma chave de `contagem/chave.txt`) lista as sugestões, com filtro por tipo e planilha CSV. Para apagar uma sugestão, apague a linha no arquivo do mês.
