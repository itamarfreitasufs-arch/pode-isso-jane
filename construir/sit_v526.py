# v5.26 (15/12/2026): Portaria Capes nº 494, de 10/12/2026 (DOU 14/12/2026), sobre IA na pós-graduação stricto sensu,
# na avaliação e no fomento da Capes. Textos das fichas em capes_v526.json (ajustes de fichas existentes e fichas novas).
# Dispositivos da Portaria entram nas fichas como 'Capes, Art. 9º, § 2º' e no banco na seção 'Portaria Capes 494/2026'.
import json, os
_d = json.load(open(os.path.join(os.path.dirname(__file__), 'capes_v526.json'), encoding='utf8'))

def _res(loc):
    if loc.startswith('Anexo I Item '): return 'Glossário, verbete ' + loc.split()[-1]
    return loc

CONCEITOS = {
 'defesa_oral': r'\b(defesa|defesas|arguicao|arguir|defender (a |minha |sua )?(tese|dissertacao))\b|\bmembro\w* (de|da) banca\b|\bbanca (de |da )?(defesa|mestrado|doutorado|tese|dissertacao)\b',
 'portaria_capes': r'\bportaria\b.{0,25}\b(capes|494)\b|\b(capes|494)\b.{0,25}\bportaria\b|\bportaria 494\b|\b(regra|regras|norma|normas|diretriz\w*) (nova |novas )?da capes\b|\bcapes .{0,25}\b(mudou|mudar|publicou|lancou|nova regra|novas regras)\b|\bcapes\b.{0,30}\b(vai )?(cobrar|cobra|exig\w+|obrig\w+)\b',
 'oculto': r'\b(texto|instruc\w*|comando\w*|prompt\w*|frase\w*) .{0,20}\b(ocult\w*|escondid\w*|invisive\w*|em branco|branc[oa]s?)\b|\b(prompt|instruction) injection\b|\binje\w* de (prompt|instruc\w*|comando\w*)\b|\bescond\w* .{0,30}\b(instruc\w*|prompt\w*|comando\w*)\b|\b(fonte|letra) (branca|minuscula|invisivel)\b',
 'parecer_capes': r'\b(consultor\w*|avaliador\w*|parecerista\w*|comissao de area|coordenador\w* de area|ad hoc) .{0,30}\bcapes\b|\bcapes\b .{0,30}\b(consultor\w*|avaliador\w*|parecer\w*|ad hoc)\b|\bparecer\w* (de|da|para|pra) (a )?(avaliacao (de|do) programa|capes)\b|\bcomissao de bolsas\b|\b(ranque\w*|classific\w+) (os )?projetos\b',
 'sucupira': r'\b(sucupira|coleta (da )?capes|coleta de dados (da|para a) capes|dados oficiais|informac\w+ oficia\w+|relatorio (da|de) avaliacao|avaliacao quadrienal|quadrienal|termo de responsabilidade)\b|\bpreench\w* .{0,40}\b(plataforma|dados|informac\w+)\b.{0,40}\b(capes|ppg|programa)\b|\b(secretaria|coordenac\w+) do (ppg|programa)\b.{0,60}\b(preench\w*|plataforma|dados)\b',
 'relatorio_bolsa': r'\b(relatorio\w*|prestac\w+ de contas?) .{0,25}\b(bolsa\w*|bolsista\w*|sanduiche|projeto\w* (da|de) capes|capes|cnpq|fomento|parcia\w+|fina\w+)\b|\bprestac\w+ de contas?\b|\brelatorio (parcial|final|anual)\b|\bbolsist\w* .{0,60}\brelatorio\b|\bbolsa\b.{0,40}\brelatorio\b|\brelatorio\b.{0,40}\bbolsa\b',
 'hipotese': r'\b(hipotes\w*|pergunta\w*[ -]problema|problema de pesquisa|pergunta\w* de pesquisa|plano de trabalho|justificativa|objetivos? (da|de) pesquisa)\b',
 'literacia': r'\b(literacia|letramento)\b|\b(formacao|disciplina|curso|aula|aulas|modulo|treinamento|capacitac\w*|ensin\w*)\b.{0,40}\b(ia|inteligencia artificial)\b.{0,40}\b(programa|ppg|mestrado|doutorado|pos)\b|\b(programa|ppg|mestrado|doutorado)\b.{0,40}\b(obrigad\w*|tem que|tem de|precisa|deve|nao) .{0,30}\b(oferecer|dar|ensinar|ensina|formacao)\b',
 'coord_ppg': r'\b(coordenador\w*|coordenac\w+|colegiado) (do |de |da )?(programa|ppg|pos\w*)\b|\bregimento do (programa|ppg)\b|\b(o|meu|nosso) (ppg|programa) (tem|tera|precisa|deve)\b|\badequ\w+ (o |nosso |meu )?(programa|ppg)\b|\bavaliacao (de|do) programa\b|\b(meu|nosso) (programa|ppg)\b',
}

# Concepção da ficha: (conceitos exigidos, reforço, exclusões, peso, núcleo)
_TRIAGEM = {
 'pos_capes_defesa': ('defesa_oral+ia|sistema|portaria_capes', 'permissao assistiva', 'parecer_capes camera', 22, 'capes_defesa'),
 'ps_capes_banca_defesa': ('defesa_oral+ia|sistema', 'nota leitura_por_ia', 'parecer_capes', 22, 'capes_banca_defesa'),
 'pos_capes_literacia': ('literacia', 'ia', '', 30, 'capes_literacia'),
 'pos_capes_oculto': ('oculto', 'ia', '', 30, 'capes_oculto'),
 'ps_capes_parecerista': ('parecer_capes+ia|sistema', 'fomento', '', 28, 'capes_parecerista'),
 'ps_capes_sucupira': ('sucupira', 'ia fomento', '', 28, 'capes_sucupira'),
 'pos_capes_relatorio': ('relatorio_bolsa+ia|sistema', 'fomento', 'parecer_capes', 22, 'capes_relatorio'),
 'pos_capes_hipotese': ('hipotese+ia|sistema', 'pesquisa fomento', '', 20, 'capes_hipotese'),
 'pos_capes_panorama': ('portaria_capes', 'ia prazo', 'oculto', 30, 'capes_panorama'),
 'ps_capes_coordenador': ('portaria_capes|literacia+coord_ppg|prazo|politica', 'ia', '', 34, 'capes_coordenador'),
}
NUCLEOS_CAPES = ' '.join(v[4] for v in _TRIAGEM.values())
ASSUNTO = ('capes', 'Portaria da Capes (mestrado e doutorado)')

AJUSTES = {}
for x in _d:
    if x['tipo'] != 'ajuste': continue
    AJUSTES[x['id']] = (dict(x['campos']), ['Capes, ' + l for l in x['disp_capes']])

NOVAS = []
for x in _d:
    if x['tipo'] != 'nova': continue
    exige, reforca, exclui, peso, nucleo = _TRIAGEM[x['id']]
    NOVAS.append(dict(id=x['id'], nucleo=nucleo, perfis=list(x['perfis']),
        sinal='azul' if x['id'] == 'pos_capes_panorama' else x['sinal'], tema=x['tema'], pergunta=x['pergunta'],
        resposta=x['resposta'], motivo=x['motivo'], conferir=x['conferir'], acao=x['acao'],
        disp=[_res(l) for l in x['disp_res']] + ['Capes, ' + l for l in x['disp_capes']],
        exige=exige, reforca=reforca, exclui=exclui, peso=peso, destaque=0, modelo=''))

# "Sou coordenador de pós" fala como professor do superior, e não como gestor escolar.
PAPEL_ANTES = ('docente', 1, r'\bsou (a |o )?(coordenador\w*|vice-?coordenador\w*|secretari\w*) (de|do|da) (pos\w*|ppg|programa|mestrado|doutorado)\b')
TEMAS = ['portaria_capes', 'oculto', 'sucupira']
