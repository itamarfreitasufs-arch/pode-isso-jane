# Gera a bateria cp (Portaria Capes 494/2026) a partir das perguntas-exemplo das fichas novas. Congelada antes do código.
import json, sys, unicodedata, re
n=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if not unicodedata.combining(c))
d=json.load(open(sys.argv[1],encoding='utf8'))
# frase distintiva de cada ficha nova (no texto normalizado da resposta)
alvo={
 'pos_capes_defesa':'formular, sugerir ou completar respostas',
 'ps_capes_banca_defesa':'a arguicao e o julgamento sao da banca',
 'pos_capes_literacia':'conjunto minimo de atividades de formacao em ia',
 'pos_capes_oculto':'conteudo oculto',
 'ps_capes_parecerista':'externa a infraestrutura da capes',
 'ps_capes_sucupira':'leia e valide tudo antes de enviar',
 'pos_capes_relatorio':'so para organizar, formatar',
 'pos_capes_hipotese':'a ia pode sugerir',
 'pos_capes_panorama':'ela vale para o mestrado e o doutorado',
 'ps_capes_coordenador':'o programa precisa prever a formacao em ia',
}
out=[];i=0
for x in d:
    if x['tipo']!='nova': continue
    resp=n(x['resposta']); frase=n(alvo[x['id']]); assert frase in resp, (x['id'], resp)
    for q in x['exemplos_de_pergunta']:
        i+=1
        perfil='profSuperior' if x['perfis'][0]=='profSuperior' or re.search(r'\b(sou consultor|sou membro de banca|coordenador|avaliador|secretaria do ppg)\b',n(q)) and 'profSuperior' in x['perfis'] else x['perfis'][0]
        out.append(dict(id='CP%02d'%i,perfil=perfil,tipo='',q=q,classe='FICHA',deve=[re.escape(frase)],nao=[],ficha=x['id']))
# controles: perguntas antigas que não devem mudar de ficha
for q,p,deve in [
 ('posso usar IA para revisar a gramática da minha dissertação?','pos','revis'),
 ('sou parecerista de revista, posso usar IA para avaliar o manuscrito?','profSuperior','manuscrito|revista|periodico'),
 ('o detector deu 60% de IA no meu artigo da disciplina, o professor pode me reprovar?','pos','41, x\\b'),
]:
    i+=1; out.append(dict(id='CP%02d'%i,perfil=p,tipo='',q=q,classe='FICHA',deve=[deve],nao=[]))
json.dump(out,open(sys.argv[2],'w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(out))
