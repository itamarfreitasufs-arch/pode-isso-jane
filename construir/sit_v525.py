# v5.25 (27/11/2026): caso real de estudante que refez o trabalho por causa da porcentagem do detector e foi reprovada por meio ponto.
GRA, POS = 'graduacao', 'pos'
A = 'amarelo'

CONCEITOS = {
 # Alguém mandou refazer, ou a pessoa refez o trabalho (não "usar IA para refazer").
 'refazer': r'\b(mand\w+|ped\w+|exig\w+|obrig\w+|tive que|tenho que|tive de|precisei|preciso|vou ter que|me fez|fez eu|se eu|que eu|o aluno|a aluna|os alunos|o estudante|a estudante)\b.{0,30}\b(refa[zc]\w*|refiz\w*|refeit\w*|nova versao|outra versao)\b|\b(refiz|refizemos|refazendo) (o |a |meu |minha )?(trabalho|texto|atividade|redacao|capitulo|artigo|relatorio|projeto|de novo|tudo|duas vezes|tres vezes|varias vezes)\b',
}
# "muita porcentagem de alta de IA", "alta porcentagem de IA", "tinha muita IA": o relato falado não diz "porcentagem de IA".
AMPLIA = {
 'detector': r'\b(porcentage\w*|percentua\w*|indice|taxa)\b.{0,25}\b(ia|inteligencia artificial|maquina|robo|gpt|chat\w*)\b|\b(tinha|tem|estava com|esta com|deu|dava|dando|apontou|acusou|mostrou) (muita|muito|bastante|alta|alto|excesso de) (ia|inteligencia artificial)\b|\b\d{1,3} (por cento|porcento) (de )?(ia|inteligencia artificial|maquina|robo|gpt|chat\w*)\b',
}

# Queixa de nota sem IA no texto (falha 1): não vira caso de IA; a mensagem diz o limite e aponta as fichas, se a IA entrou.
MENSAGENS = {
 'nota_sem_ia': 'Você falou de nota, de reprovação ou de refazer o trabalho, mas não disse se a inteligência artificial entrou na história. Se não entrou, a revisão da nota segue o regulamento do curso ou da escola, e este app não trata disso: ele só consulta a resolução sobre IA na educação. Se entrou, por exemplo um detector de IA, uma porcentagem de IA, a suspeita de que você usou IA ou uma nota dada por IA, conte isso na pergunta.',
}

# Falha 3: o professor pode pedir nova versão, mas não pode baixar ou travar a nota pelo número do detector.
AJUSTES = {
 'pf_detector': dict(
   pergunta='O detector apontou IA no trabalho. Posso zerar, reprovar, baixar a nota ou mandar refazer por isso?',
   resposta='Não para punir: zerar, reprovar ou baixar a nota pelo número do detector é vedado. Pedir uma nova versão pode, desde que a nota dela venha da sua leitura do trabalho.',
   motivo='A resolução veda a aplicação de sanção acadêmica ou disciplinar fundada exclusivamente em resultado de ferramenta automatizada de detecção (art. 41, X). O detector é admitido exclusivamente como elemento auxiliar de análise (art. 40, § 1º, IX). Definir um corte (por exemplo, 50%) que leva automaticamente a zero ou a reprovação também esbarra na vedação de decisões exclusivamente automatizadas sobre sanção (art. 41, V). Pedir uma nova versão não é vedado, mas a nota dela precisa vir da leitura integral do trabalho (art. 40, § 4º, II), e não do novo número do detector. A resolução não fixa percentual aceitável de IA.',
   conferir='Há outros elementos além do detector, como rascunhos, versões ou uma arguição? O estudante foi ouvido? Qual regra da atividade ou do regimento se aplica? O critério de avaliação da nova versão é o mesmo da primeira?',
   disp=['Art. 41, caput, inciso X', 'Art. 40, § 1º, inciso IX', 'Art. 41, caput, inciso V', 'Art. 40, § 4º, inciso II'],
   exige='detector+sancao|refazer', reforca='ia suspeita nota'),
}

NOVAS = [
 ('sup_sancao', dict(id='sup_refazer', nucleo='refazer_estudante', perfis=[GRA, POS], sinal=A, tema='Refazer por causa do detector',
   pergunta='O professor mandou refazer por causa da porcentagem de IA do detector, e minha nota caiu ou não subiu. Pode?',
   resposta='Pedir uma nova versão, pode. Baixar ou travar a nota por causa do número do detector, não: a nota tem de sair da leitura do trabalho por uma pessoa. Mas, se a nota mede só a qualidade do texto, a resolução não garante a nota de que você precisava.',
   motivo='O detector só é admitido como elemento auxiliar de análise (art. 40, § 1º, IX), e é vedada sanção acadêmica fundada exclusivamente no seu resultado (art. 41, X). O Glossário acrescenta que, por causa de falsos positivos e falsos negativos, o detector não deve fundamentar sanções (Anexo I, verbete 34). Se a nota caiu ou ficou travada pelo número do detector, e não pela qualidade do trabalho, ela foi fundada no detector. A nota de trabalho escrito exige leitura integral e apreciação direta por uma pessoa (art. 40, § 4º, II) e não pode vir só de um sistema (art. 41, IX). Notas e reprovação ficam sob a responsabilidade de um profissional, com fundamentação, registro e possibilidade de revisão (art. 40, § 3º), e você tem direito a explicação e a contestação com revisão humana (art. 40, § 2º, V e VI). Essas vedações valem desde a publicação da resolução (art. 46). A resolução não fixa percentual aceitável de IA, nem trata de critério de avaliação divulgado antes ou de prazo de recurso: isso é regra do curso, do programa ou da instituição.',
   conferir='O professor disse, por escrito ou em mensagem, que a nota dependia da porcentagem? Qual era o critério de avaliação da atividade? Cada versão recebeu uma explicação da nota? Qual é o prazo para pedir revisão no seu curso ou programa?',
   acao='Guarde as versões com as datas, os rascunhos e as mensagens, sobretudo a que pediu para refazer. Peça ao professor, por escrito, o critério e o motivo de cada nota, e se o detector influiu. Se influiu, ou se não houver resposta, peça revisão à coordenação do curso ou do programa e ofereça-se para explicar o trabalho oralmente. Confira logo o prazo de revisão de nota, que costuma ser curto.',
   disp=['Art. 40, § 1º, inciso IX', 'Art. 41, caput, inciso X', 'Glossário, verbete 34', 'Art. 40, § 4º, inciso II', 'Art. 41, caput, inciso IX', 'Art. 40, § 3º', 'Art. 40, § 2º, inciso V', 'Art. 40, § 2º, inciso VI', 'Art. 46, caput'],
   exige='refazer+detector|suspeita', reforca='nota sancao ia', exclui='avaliado_por_ia professor_usou', peso=16, destaque=0,
   modelo='Solicito o critério de avaliação da atividade [nome] e a fundamentação de cada nota atribuída às versões entregues em [datas]. Peço que informem se o resultado do detector de IA influiu na nota ou no pedido para refazer. A Resolução CNE/CP nº 1/2026 veda sanção fundada exclusivamente em detector (art. 41, X) e assegura explicação e revisão humana (art. 40, § 2º, V e VI). Coloco-me à disposição para explicar o trabalho oralmente.')),
]
