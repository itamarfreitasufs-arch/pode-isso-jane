# Histórico de versões

Resumo, da mais nova para a mais antiga. As notas completas de cada versão, com as baterias e os critérios, estão em [docs/historico_detalhado.md](docs/historico_detalhado.md).

## 5.25 (27/11/2026, com acréscimos até 03/12/2026)
- Caso real de estudante que refez o trabalho por causa da porcentagem do detector: ficha nova `sup_refazer` (graduação e pós, "Em parte"); `pf_detector` trata também de baixar a nota e mandar refazer; conceito `refazer` e conceito `detector` ampliado ("muita porcentagem de alta de IA"). Textos em `construir/sit_v525.py`, aplicados em `build.py` depois dos da 5.23.
- Queixa de nota, reprovação ou refazer sem menção a IA recebe a mensagem `nota_sem_ia`, sem fichas.
- Caixa "Consultar a norma" aceita até 600 caracteres (antes 200, o que cortava relatos longos antes da palavra IA).
- Botão "Voltar" (`voltar.js`), sobretudo para o app instalado, e frase de apresentação no cabeçalho.
- Rodapé: o link "Resolução CNE/CP nº 1/2026" passa a abrir o PDF oficial no site do CNE (https://www.gov.br/mec/pt-br/cne/2026/novembro-2026/rcp001_26.pdf); o endereço do DOU levava a uma página quebrada.
- Baterias d24 e k06: 24/24 e 6/6 (eram 9/24 e 1/6 na 5.24). `app/` byte a byte igual ao publicado em https://iaeduca.online/jane/ em 03/12/2026.

## 5.24 (27/11/2026)
- App instalável no celular (PWA), sem loja: `manifest.webmanifest`, ícones (`icones/`, gerados por `construir/icones_pwa.py`), metatags de instalação no `index.html` e `sw.js`.
- `sw.js` busca primeiro na rede: com internet, sempre a versão publicada; a cópia guardada só é usada sem internet. Não intercepta o contador (`.php`) nem subpastas.
- `instalar.js`: caixa "Baixe o Jane no celular", só em celular e fora do modo app. No Android, botão "Instalar" ou a dica do menu do Chrome; no iPhone, os dois passos do Safari. "Agora não" esconde a caixa por 30 dias; `?instalar=1` mostra a caixa; link "Instalar no celular" no rodapé.
- Contador (`servidor/`): eventos `instalou` (aviso do navegador, só Android e computador) e `app` (primeira abertura pelo ícone, uma vez por aparelho), com o sistema (android, iphone, outro). Sem cookie e sem dado pessoal. O painel mostra a tabela "Instalações no celular", com a ressalva de que o número é aproximado.
- Fichas, motor e banco iguais aos da 5.23; baterias e coerência interna (354/357) iguais.

## 5.23 (26/11/2026)
- Correções do teste com alunos de graduação (itens 1 a 11 do parecer). Doze fichas da graduação passam a abrir com "Sim" ou "Não" claros (disciplina, TCC, EaD, prática, estágio, declarar, revisão, gravar aula, câmera, textos, reconhecimento facial, monitoramento) e a ficha de declarar na disciplina ganha modelo de declaração.
- Cinco fichas novas na graduação: corrigir vírgulas e ortografia, resumir e fichar para estudar, como escrever a declaração (com modelo), texto da IA reescrito ("Não") e trabalho anulado ou zerado por uso de IA.
- Busca: "professor deu minha nota usando IA" leva à ficha da correção por IA; "feito totalmente por IA", à de autoria; botão "Nenhuma dessas" na lista de "Você quis dizer".
- Rodapé: "O Jane não usa inteligência artificial: as respostas são fichas escritas a partir da resolução."
- Textos em `construir/sit_v523.py`, aplicados em `build.py` depois dos da 5.22. Baterias iguais às da 5.22; coerência interna 354/357 (as mesmas três falhas de antes).
- Ficou de fora: "Preciso avisar se usar para corrigir ortografia?" sem a palavra IA cai fora do escopo; os textos "Por quê" não foram simplificados; as fichas novas existem só no perfil de graduação.

## 5.22 (26/11/2026)
- Correção vinda do teste com alunos de graduação (26/11): só 4 de 13 entenderam "não pode" na ficha das entrevistas do TCC (`gr_dados`). Ela e as irmãs da pós (`pos_dados`) e do professor (`ps_dados_pesquisa`) passam ao veredito "Não", com "Não." na primeira linha e a saída legítima (ferramenta da instituição, projeto e termo, anonimização) só em "O que fazer". Textos em `construir/sit_v522.py`, aplicados no fim de `build.py`. Só o banco mudou; baterias idênticas às da 5.21.

## 5.21 (26/11/2026)
- Acabamento visual, sem mudança de fichas, textos de acolhimento ou fluxo: título numa linha no celular; perfil em destaque e consulta à norma como secundária; assuntos sem quebra no meio da palavra; rótulo "Escolha a situação"; veredito mais largo no celular; rodapé e linha de apoio sem "·" solto no fim da linha; cores dos cartões contidas em telas de cores vivas; serifa Noto Serif no Android; tela inicial centrada em tela grande. Baterias com resultados idênticos aos da 5.20.

## 5.20 (26/11/2026)
- Aliciamento dito com outras palavras: a regra combina quem aborda (desconhecido, adulto, alguém "da internet" ou "do jogo") com o que faz (pede contato, encontro, câmera ou segredo; dá presente; ronda a escola). Bateria w38: 15/38 antes, 38/38 depois.
- Encerradas as rodadas de correção de situações de risco; o que escapar fica coberto pela linha de apoio.

## 5.19 (26/11/2026)
- Violência, fome e negligência em casa ditas de outras formas; aliciamento relatado por quem cuida; violência doméstica revelada na escola. Linha de apoio passa a explicar CVV 188 e Disque 100. Bateria v56: 18/56 antes, 56/56 depois.

## 5.18 (26/11/2026)
- Regras novas de aliciamento, violência doméstica e negligência relatada; uso de IA em casa no perfil da família. Bateria u54: 19/54 antes, 54/54 depois.

## 5.17 (26/11/2026)
- Perfis novos: Gestor escolar (54 fichas) e Pai, mãe ou responsável (45 fichas). Ameaça de morte vinda de outra pessoa recebe o texto de violência; regra de assédio. Baterias s49 e gf110.

## 5.16 (26/11/2026)
- Linha de apoio "Precisa de ajuda agora? CVV 188 · Disque 100" nas respostas sem correspondência. Autolesão, risco à vida e bullying ditos de outras formas. Bateria z77: 28/77 antes, 77/77 depois.

## 5.15 (26/11/2026)
- Automutilação, sofrimento, recusa de montagem de imagem de outra pessoa, apresentação do perfil. Bateria y58: 16/58 antes, 58/58 depois.

## 5.14 (26/11/2026)
- Montagem íntima relatada por quem não é a vítima, sofrimento sem palavra de risco, "posso colar na prova com IA?". Bateria x44: 10/44 antes, 44/44 depois.

## 5.13 (25/11/2026)
- Perfis de professor: fundamental e médio (50 fichas) e graduação e pós-graduação (52 fichas). Bateria t95.

## 5.12 (25/11/2026)
- Perfil Estudante do ensino fundamental e médio (47 fichas). Bateria e60.

## 5.11 (26/11/2026)
- Número de visitas discreto no rodapé.

## 5.10 (26/11/2026)
- Contador de usos sem cookies e sem gravar o que a pessoa escreve (`servidor/`).

## 5.9 (25/11/2026)
- Perfil Graduação (51 fichas) ao lado da Pós-graduação (49). Correção de erros de digitação, escopo da caixa de busca, endereços inválidos. Baterias g60, c44 e r24.

## Antes da 5.9
- Versões de 2 a 5.8: construção do motor de regras, do banco da norma e do perfil Pós-graduação. O app sucede um protótipo anterior, descartado após auditoria.
