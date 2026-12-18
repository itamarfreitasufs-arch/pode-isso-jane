# Histórico de versões

Resumo, da mais nova para a mais antiga. As notas completas de cada versão, com as baterias e os critérios, estão em [docs/historico_detalhado.md](docs/historico_detalhado.md).

## 5.28 (18/12/2026)

Correções a partir dos primeiros retornos da ficha do avaliador (17/12/2026: 5 fichas e 1 sugestão).
- Ficha gr_declarar (graduação): a resposta passa a dizer em palavras simples o que costuma contar como ajuda relevante da IA (conteúdo, dados, análise, estrutura, código) e o que costuma não contar (vírgulas, ortografia), e que, sem regra do curso, quem decide primeiro é o próprio aluno; o motivo avisa que os exemplos são leitura prática, não lista da resolução. Responde à sugestão "a relevância da IA" e à dúvida do teste de 26/11 ("quem decide o que é relevante?").
- Ficha do avaliador: quem marca resposta errada (pergunta 2) ou situação não achada (pergunta 3) precisa escrever na pergunta 6 qual foi. Duas fichas de 17/12 diziam só "fiz uma pergunta e ela não respondeu", sem dizer qual.
- Caixa "Sugerir melhoria nesta resposta": o rótulo do texto muda com o tipo escolhido (em "Minha situação é outra", pede a situação em uma ou duas frases).
- Baterias com saída idêntica à da 5.27.

## 5.27 (15/12/2026)

- Módulo para quem usa ajudar a melhorar o Jane, em duas partes:
  - Página `teste-e-ficha.html` ("Teste e ficha do testador"), adaptada da página de mesmo nome do BH.Correção pós-defesa (iaeduca.online/correcao/teste-e-ficha.html): mostra os testes já feitos (teste com graduandos de 26/11/2026, baterias congeladas), com ressalvas, e a ficha do testador com perfil, cinco perguntas sobre os erros do Jane (situações consultadas, respostas erradas ou incompletas, situações não achadas, frases difíceis, quanto ajudou de 0 a 10) e um comentário opcional. Diferente do modelo, a ficha é enviada ao servidor, sem copiar e mandar por e-mail. Link no rodapé do app: "Ajude a melhorar o Jane: teste e ficha do testador".
  - No fim de cada ficha, a caixa fechada "Sugerir melhoria nesta resposta" (resposta errada ou incompleta, texto difícil, minha situação é outra, outra sugestão), que leva junto o perfil, o assunto e o código da ficha.
- `servidor/sugestao.php` grava as duas em `sugestoes/AAAA-MM.jsonl`: dia, hora, versão, perfil, assunto, código da ficha, tipo, texto e, na ficha do avaliador, os cinco números. Não grava IP, navegador nem cookie; apaga do texto e-mails e números com 8 ou mais algarismos (CPF, telefone, matrícula); campo-isca contra robôs; limite de 2 MB por mês. Nada do que a pessoa digitou nas outras caixas vai junto.
- `servidor/painel_sugestoes.php?k=CHAVE` (mesma chave do contador): totais das fichas do avaliador, fichas mais apontadas, sugestões das mais novas às mais antigas com filtro por tipo e link para a ficha, e planilha CSV. O painel do contador ganhou o link "Ver as sugestões".
- 16/12/2026: a entrada da ficha do testador deixou de ser só um link no rodapé e virou um cartão na tela inicial, abaixo de "Consultar a norma" ("Ajude a melhorar o Jane", com o botão "Quero ajudar a avaliar o Jane"), no padrão do botão "Quero ajudar a avaliar a skill" do BH.Correção.
- 17/12/2026: na página da ficha, a ficha do testador vem primeiro; "Testes feitos" fica depois, recolhido, para que as notas anteriores não influenciem quem vai responder.
- 17/12/2026: "testador" virou "avaliador" nas telas e no painel (página "Ficha do avaliador"; tipo gravado "Ficha do avaliador").
- Rodapé: no celular, os links da Resolução e da Portaria ficavam colados; agora cada um ocupa a sua linha.
- Baterias: `testes/todas.sh` com saída idêntica à da 5.26; banco sem mudança (mesmo SHA-256). `testes/montar_app.sh` copia também `teste-e-ficha.html`.

## 5.26 (rodapé)

- Rodapé com link para a Portaria Capes nº 494/2026 (PDF oficial da Capes), ao lado da Resolução.

## 5.26 (15/12/2026)
- Portaria Capes nº 494, de 10/12/2026 (DOU 14/12/2026), sobre IA na pós-graduação stricto sensu, na avaliação e no fomento da Capes. O texto entra no banco na seção `Portaria Capes 494/2026` (121 dispositivos, `construir/portaria_capes.py` e `construir/portaria_capes_494_2026.txt`), e as fichas citam seus dispositivos como `Capes, Art. 9º, § 2º`. O gerador confere as citações das duas normas separadamente ("art. N" é da resolução; "Portaria Capes 494/2026, art. N" ou "da Portaria, art. N" é da Portaria).
- Assunto novo "Portaria da Capes (mestrado e doutorado)" com 10 fichas: IA na defesa, banca e defesa, formação em IA no programa, texto oculto e injeção de prompt, avaliador e parecerista da Capes, dados oficiais (Sucupira), relatório de bolsa e prestação de contas, hipótese e projeto, panorama da Portaria e o que o programa precisa fazer.
- 40 fichas existentes de pós-graduação e de professor do superior ajustadas (declaração no próprio trabalho, detector, banca, autoria, referências falsas, prazos e outras). Oito delas eram comuns a graduação ou a professor da educação básica (`sup_assistiva`, `sup_sancao`, `pf_detector`, `pf_suspeita`, `pf_inventou`, `pf_prazo`, `pf_formacao`, `pf_decisao`): por decisão do autor, foram divididas, e a original fica sem mudança para esses perfis, enquanto a cópia `<id>_capes`, com o texto da Portaria, vai para pós e professor do superior. Textos em `construir/capes_v526.json`, aplicados por `construir/sit_v526.py`.
- Duas fichas revistas a partir de comparações externas das duas normas: a de revisão na pós (declara-se o recurso escolhido, não a função automática que nem foi acionada; art. 11, parágrafo único, trata do acompanhamento institucional) e a do parecerista da Capes (comissões institucionais de bolsa: "pode alcançar; confira o edital").
- Busca: conceitos novos (defesa, portaria da Capes, conteúdo oculto, parecer para a Capes, Sucupira, relatório de bolsa, hipótese, literacia, coordenação de programa); "sou coordenador de pós" passa a falar como professor do superior, e não como gestor escolar. A caixa "Consultar a norma" continua consultando só a resolução.
- Tela: fontes da ficha com "Ler na resolução e na portaria" quando há dispositivo da Portaria.
- Bateria cp47, congelada antes do código (hash em `congelado/SHA256_cp47.txt`): 5.25 com 2/47; 5.26 com 45/47. `testes/todas.sh` idêntica à da 5.25; d24 24/24, k06 6/6; tudo.sh igual (q42, n46, a62 61/62, h16); coerência interna 369/372 (as três falhas de antes).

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
