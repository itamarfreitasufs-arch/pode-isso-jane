# v5.26: acrescenta ao banco o texto da Portaria Capes nº 494/2026 (seção 'Portaria Capes 494/2026'),
# um registro por caput, parágrafo e inciso, com o mesmo formato de localizador da resolução.
import os, re
SECAO = 'Portaria Capes 494/2026'
def unidades():
    linhas = open(os.path.join(os.path.dirname(__file__), 'portaria_capes_494_2026.txt'), encoding='utf8').read().split('\n')
    i = next(n for n, l in enumerate(linhas) if l.startswith('Art. 1º'))
    fim = next(n for n, l in enumerate(linhas) if l.startswith('ANTONIO GOMES'))
    out, art, pai = [], None, None
    for l in linhas[i:fim]:
        l = l.strip()
        if not l or re.match(r'^(CAPÍTULO|Seção) ', l) or (l.isupper()) or re.match(r'^(Do|Da|Dos|Das) ', l): continue
        m = re.match(r'^Art\. (\d+)(º)?\.? (.*)', l)
        if m:
            art = int(m.group(1)); num = m.group(1) + (m.group(2) or '')
            pai = 'Art. %s, caput' % num
            out.append((art, None, pai, 'caput', l)); base = num; continue
        m = re.match(r'^§ (\d+)º (.*)', l)
        if m:
            pai = 'Art. %s, § %sº' % (base, m.group(1)); out.append((art, 'Art. %s, caput' % base, pai, 'parágrafo', l)); continue
        if l.startswith('Parágrafo único.'):
            pai = 'Art. %s, parágrafo único' % base; out.append((art, 'Art. %s, caput' % base, pai, 'parágrafo', l)); continue
        m = re.match(r'^([IVXL]+) - ', l)
        if m:
            out.append((art, pai, pai + ', inciso ' + m.group(1), 'inciso', l)); continue
        raise ValueError('linha não reconhecida: ' + l)
    return out
def inserir(db):
    prox = db.execute('SELECT max(id) FROM unidade').fetchone()[0] + 1
    for n, (art, ctx, loc, tipo, texto) in enumerate(unidades()):
        db.execute('INSERT INTO unidade(id,secao,artigo,contexto,localizador,tipo,pagina_inicio,pagina_fim,texto) VALUES(?,?,?,?,?,?,?,?,?)',
                   (prox + n, SECAO, art, ctx, loc, tipo, None, None, texto))
    db.execute("INSERT INTO busca(busca) VALUES('rebuild')")
    db.execute("INSERT OR REPLACE INTO fonte VALUES('ato_capes','Portaria Capes nº 494, de 10 de dezembro de 2026')")
    db.execute("INSERT OR REPLACE INTO fonte VALUES('publicacao_capes','DOU de 14/12/2026, nº 234, seção 1')")
    db.execute("INSERT OR REPLACE INTO fonte VALUES('url_capes','https://www.gov.br/capes/pt-br/centrais-de-conteudo/documentos/portaria-ia-capes.pdf/@@display-file/file')")
if __name__ == '__main__':
    u = unidades(); print(len(u)); [print(x[2]) for x in u if x[0] in (4, 9, 30)]
    print(sorted({x[0] for x in u}) == list(range(1, 44)))
