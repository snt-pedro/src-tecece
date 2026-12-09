"""QP7 — Dependência e desempenho sem a LLM.

Refaz todas as contagens da síntese da QP7 a partir dos JSONs de extração.
Uso (a partir da raiz do projeto):  python sintese/scripts/QP7.py
Saídas: sintese/QP7-codificacao.csv e as tabelas impressas na tela
(também gravadas em sintese/scripts/QP7-saida.md).

A codificação manual (dicionários em MAIÚSCULAS abaixo) foi feita lendo
`valor` + `obs` de cada campo. Ela é a parte interpretativa; o resto é contagem.
"""
import csv, glob, json, os, sys
from collections import Counter, defaultdict

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTR = os.path.join(RAIZ, "extracao")
SAIDA = os.path.join(RAIZ, "sintese")

# ---------------------------------------------------------------- carga
art = {}
for f in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
    d = json.load(open(f, encoding="utf-8"))
    art[d["artigo"]] = d["campos"]
IDS = sorted(art)
N = len(IDS)
assert N == 64, N

def v(a, campo):
    return art[a][campo]["valor"].strip()

# ---------------------------------------------------------------- codificação manual
# 1) Dependência [analisada]: como foi investigada (múltipla)
DEP_METODO = {
    "05": ["logs de interação (prompts)", "prova/pós-teste sem IA"],
    "14": ["frequência de uso", "entrevistas/análise qualitativa"],
    "22": ["entrevistas/análise qualitativa"],
    "25": ["frequência de uso", "escala de percepção", "prova/pós-teste sem IA"],
    "29": ["logs de interação (prompts)"],
    "35": ["logs de interação (prompts)", "perguntas de compreensão"],
    "36": ["logs de interação (prompts)"],
    "38": ["frequência de uso", "prova/pós-teste sem IA"],
    "39": ["frequência de uso", "prova/pós-teste sem IA"],
    "55": ["logs de interação (prompts)"],
    "59": ["escala de percepção", "prova/pós-teste sem IA"],
    "63": ["entrevistas/análise qualitativa"],
}
# 2) Dependência [analisada]: o que encontraram (múltipla)
DEP_ACHADO = {
    "05": ["uso dependente ligado a pior desempenho sem IA", "padrões de cópia/uso passivo", "orientação reduz uso dependente", "menos conhecimento prévio → uso mais dependente"],
    "14": ["sem associação clara uso × desempenho", "padrões de cópia/uso passivo"],
    "22": ["padrões de cópia/uso passivo"],
    "25": ["uso dependente ligado a pior desempenho sem IA", "dependência autorrelatada baixa"],
    "29": ["uso dependente ligado a pior desempenho sem IA", "menos conhecimento prévio → uso mais dependente"],
    "35": ["tarefa resolvida sem compreensão", "padrões de cópia/uso passivo", "menos conhecimento prévio → uso mais dependente"],
    "36": ["padrões de cópia/uso passivo"],
    "38": ["menos conhecimento prévio → uso mais dependente", "sem associação clara uso × desempenho"],
    "39": ["tarefa resolvida sem compreensão", "sem associação clara uso × desempenho"],
    "55": ["orientação reduz uso dependente"],
    "59": ["uso dependente ligado a pior desempenho sem IA", "menos conhecimento prévio → uso mais dependente", "preocupação autorrelatada com dependência"],
    "63": ["preocupação autorrelatada com dependência"],
}
# 3) Desempenho sem LLM = Sim: de que forma
FORMA = {
    # A: quem usou a LLM fez prova/teste declarado sem a LLM
    **{a: "A. quem usou a LLM fez prova sem LLM" for a in
       ["05", "12", "16", "17", "21", "22", "25", "38", "39", "41", "59", "62"]},
    # B1: só a condição sem LLM; o grupo com LLM foi medido com a LLM aberta
    **{a: "B1. só condição sem LLM; grupo LLM medido com a LLM aberta" for a in
       ["13", "14", "31", "35", "50", "56", "65", "67"]},
    # B2: só a condição sem LLM; acesso do grupo LLM na medida não declarado
    **{a: "B2. só grupo controle sem LLM; acesso do grupo LLM não declarado" for a in
       ["15", "28", "29", "52", "61"]},
    # C: aluno não usou a LLM (só professor/ferramenta) — medidas sem LLM por construção
    **{a: "C. aluno não interage com a LLM" for a in ["19", "42", "48"]},
    # D: declarada, mas sem resultado separado
    "04": "D. declarada, sem resultado separado",
}
# 4) Direção da medida sem LLM (para os Sim): comparação LLM × sem LLM ou entre perfis de uso
DIR_SEM_LLM = {
    "04": "não informado", "05": "misto", "12": "positivo", "13": "misto", "14": "misto",
    "15": "sem diferença", "16": "positivo", "17": "sem diferença", "19": "sem diferença",
    "21": "sem diferença", "22": "positivo", "25": "negativo", "28": "positivo", "29": "misto",
    "31": "positivo", "35": "misto", "38": "negativo", "39": "sem diferença", "41": "positivo",
    "42": "positivo", "48": "positivo", "50": "positivo", "52": "misto", "56": "positivo",
    "59": "negativo", "61": "negativo", "62": "positivo", "65": "positivo", "67": "positivo",
}
# 5) Direção geral do resultado (campo Resultados reportados, como os autores dizem)
DIR_GERAL_OVERRIDE = {
    "14": "misto", "19": "sem diferença", "34": "misto", "38": "misto",
    "57": "não informado", "59": "negativo",
}
# 6) Mitigações implementadas (de Grau de restrição + obs), múltipla
MIT = {
    "dicas em vez de código": ["01", "22", "24", "28", "29", "40", "46", "62", "66"],
    "perguntas-guia / socrático": ["03", "41", "54", "55", "56"],
    "ajuda só após tentativa própria ou após submissão": ["18", "22", "31", "45", "54"],
    "bloqueio técnico (cópia bloqueada, código oculto, quebra-cabeça)": ["17", "26", "55"],
    "aluno não interage com a LLM (só professor/ferramenta)": ["19", "32", "42", "45", "48"],
    "treino ou roteiro de prompts": ["05", "07", "14", "20", "27", "33", "34", "38", "44", "65"],
    "regras de uso (não copiar, não pedir código, registrar uso)": ["02", "25", "39", "46", "47", "50"],
    "reflexão, justificativa ou mapa mental obrigatórios": ["02", "07", "18", "43", "54", "56"],
    "supervisão do professor durante o uso": ["12", "15", "43", "52"],
    "avaliação sem IA ou defesa oral como salvaguarda": ["02", "21", "25", "38", "39", "59"],
}
DESIGN = {"dicas em vez de código", "perguntas-guia / socrático",
          "ajuda só após tentativa própria ou após submissão",
          "bloqueio técnico (cópia bloqueada, código oculto, quebra-cabeça)"}

# ---------------------------------------------------------------- funções
def dep_cat(a):
    s = v(a, "Dependência investigada")
    if s.startswith("Sim [analisada]"): return "Sim [analisada]"
    if s.startswith("Sim [citada]"): return "Sim [citada]"
    if s.startswith("Não"): return "Não"
    return "NÃO INFORMADO"

def sn(a, campo):
    s = v(a, campo)
    if s.startswith("Sim"): return "Sim"
    if s.startswith("Não"): return "Não"
    if s.startswith("NÃO INFORMADO"): return "NÃO INFORMADO"
    return "outro:" + s[:30]

def dir_geral(a):
    if a in DIR_GERAL_OVERRIDE: return DIR_GERAL_OVERRIDE[a]
    s = v(a, "Resultados reportados").lower()
    if s.startswith("não se aplica"): return "não se aplica"
    if s.startswith("não informado"): return "não informado"
    head = s[:45]
    achados = [(head.find(k), k) for k in ["sem diferença", "negativo", "misto", "positivo"] if k in head]
    if achados: return min(achados)[1]  # o rótulo que aparece primeiro é o dos autores
    return "?" + s[:40]

def restr(a):
    s = v(a, "Grau de restrição").lower()
    if s.startswith("não informado"): return "NÃO INFORMADO"
    if s.startswith("não se aplica"): return "NÃO SE APLICA"
    tem = [k for k in ["restrito", "orientado", "livre"] if k in s]
    return "+".join(tem) if len(tem) > 1 else (tem[0] if tem else "?")

def nivel(a):
    s = v(a, "Nível de ensino")
    out = []
    if "Fundamental" in s: out.append("Ensino Fundamental")
    if "Médio" in s: out.append("Ensino Médio")
    if "graduação" in s and "pós-graduação" not in s.replace("graduação;", ""): pass
    if "– graduação" in s: out.append("Graduação")
    if "pós-graduação" in s: out.append("Pós-graduação")
    if "Outro" in s: out.append("Outro/formação livre")
    if s.startswith("NÃO INFORMADO"): out.append("NÃO INFORMADO")
    return out

def prev_knowledge(a):
    s = v(a, "Fatores do estudante analisados").lower()
    return any(k in s for k in ["conhecimento", "proficiência", "experiência prévia em programação",
                                 "experiência/formação prévia"])

def lista(xs): return ", ".join(sorted(xs))
def pct(n, d=N): return f"{100*n/d:.1f}%"

out = []
def P(s=""): out.append(s)

def tabela(titulo, cont, membros, denom=N, ordem=None, nota=""):
    P(f"### {titulo}")
    P()
    P(f"| Categoria | n | % de {'N' if denom == N else 'n=' + str(denom)} | Artigos |")
    P("|---|---:|---:|---|")
    ks = ordem or [k for k, _ in cont.most_common()]
    for k in ks:
        P(f"| {k} | {cont[k]} | {pct(cont[k], denom)} | {lista(membros[k])} |")
    if nota: P(); P(nota)
    P()

# ---------------------------------------------------------------- contagens
dep = {a: dep_cat(a) for a in IDS}
dsl = {a: sn(a, "Desempenho medido sem LLM") for a in IDS}
ret = {a: sn(a, "Retenção") for a in IDS}
dg = {a: dir_geral(a) for a in IDS}
rs = {a: restr(a) for a in IDS}

def agrupa(d):
    c, m = Counter(), defaultdict(list)
    for a, k in d.items():
        ks = k if isinstance(k, list) else [k]
        for kk in ks:
            c[kk] += 1; m[kk].append(a)
    return c, m

P(f"# Saída do script QP7 (N = {N})"); P()
c, m = agrupa(dep)
tabela("Dependência investigada", c, m, ordem=["Sim [analisada]", "Sim [citada]", "Não", "NÃO INFORMADO"])
c, m = agrupa(dsl)
tabela("Desempenho medido sem LLM", c, m, ordem=["Sim", "Não", "NÃO INFORMADO"])
c, m = agrupa(ret)
tabela("Retenção", c, m, ordem=["Sim", "Não", "NÃO INFORMADO"])

# revisões humanas nos campos QP7
P("### Campos da QP7 alterados na revisão humana"); P()
for campo in ["Dependência investigada", "Desempenho medido sem LLM", "Retenção"]:
    revs = [a for a in IDS if "revisao" in art[a][campo]]
    amb = [a for a in revs if art[a][campo]["revisao"].get("estado_anterior") in ("AMBÍGUO", "INCOMPLETO")]
    P(f"- {campo}: {len(revs)} com bloco revisao; {len(amb)} vinham de AMBÍGUO/INCOMPLETO ({lista(amb)})")
    if campo == "Desempenho medido sem LLM":
        for de in ["Sim", "Não"]:
            mud = [a for a in amb if art[a][campo]["revisao"]["valor_anterior"].startswith(de)]
            para = Counter(dsl[a] for a in mud)
            P(f"  - antes '{de}': {len(mud)} → hoje {dict(para)} ({lista(mud)})")
P()

# dependência analisada: métodos e achados
an = [a for a in IDS if dep[a] == "Sim [analisada]"]
assert sorted(an) == sorted(DEP_METODO) == sorted(DEP_ACHADO), (an, sorted(DEP_METODO))
c, m = agrupa({a: DEP_METODO[a] for a in an})
tabela("Como a dependência foi investigada (só [analisada])", c, m, denom=len(an),
       nota="Um artigo pode usar mais de um método; a soma passa de 12.")
c, m = agrupa({a: DEP_ACHADO[a] for a in an})
tabela("O que os estudos [analisada] encontraram", c, m, denom=len(an),
       nota="Categorias múltiplas; a soma passa de 12.")

# forma da medida sem LLM
sim = [a for a in IDS if dsl[a] == "Sim"]
assert sorted(sim) == sorted(FORMA) == sorted(DIR_SEM_LLM), (set(sim) ^ set(FORMA))
c, m = agrupa({a: FORMA[a] for a in sim})
tabela("Forma da medida sem LLM (só os Sim)", c, m, denom=len(sim), ordem=sorted(c))

# cruzamento forma × direção (medida sem LLM)
P("### Cruzamento: forma da medida sem LLM × direção dessa medida (contagem de votos)"); P()
dirs = ["positivo", "misto", "sem diferença", "negativo", "não informado"]
P("| Forma | " + " | ".join(dirs) + " | Total |"); P("|---|" + "---:|" * (len(dirs) + 1))
for f in sorted(set(FORMA.values())):
    arts = [a for a in sim if FORMA[a] == f]
    cel = []
    for d_ in dirs:
        xs = [a for a in arts if DIR_SEM_LLM[a] == d_]
        cel.append(f"{len(xs)} ({lista(xs)})" if xs else "0")
    P(f"| {f} | " + " | ".join(cel) + f" | {len(arts)} |")
tot = Counter(DIR_SEM_LLM[a] for a in sim)
P("| **Total** | " + " | ".join(str(tot[d_]) for d_ in dirs) + f" | {len(sim)} |")
P()

# cruzamento desempenho sem LLM × direção geral (autores)
P("### Cruzamento: Desempenho medido sem LLM × direção geral do resultado (campo Resultados reportados)"); P()
dirs2 = ["positivo", "misto", "sem diferença", "negativo", "não informado", "não se aplica"]
P("| Desempenho sem LLM | " + " | ".join(dirs2) + " | Total |"); P("|---|" + "---:|" * (len(dirs2) + 1))
for k in ["Sim", "Não", "NÃO INFORMADO"]:
    arts = [a for a in IDS if dsl[a] == k]
    cel = []
    for d_ in dirs2:
        xs = [a for a in arts if dg[a] == d_]
        cel.append(f"{len(xs)} ({lista(xs)})" if xs else "0")
    P(f"| {k} | " + " | ".join(cel) + f" | {len(arts)} |")
P()
outros = [a for a in IDS if dg[a] not in dirs2]
if outros: P(f"ATENÇÃO direção não classificada: {outros}"); P()

# dependência × conhecimento prévio
P("### Cruzamento: dependência × conhecimento prévio analisado (QP8)"); P()
P("| Dependência | Analisa conhecimento prévio | Não analisa | Total |"); P("|---|---|---|---:|")
for k in ["Sim [analisada]", "Sim [citada]", "Não"]:
    arts = [a for a in IDS if dep[a] == k]
    s_ = [a for a in arts if prev_knowledge(a)]; n_ = [a for a in arts if not prev_knowledge(a)]
    P(f"| {k} | {len(s_)} ({lista(s_)}) | {len(n_)} | {len(arts)} |")
P()

# dependência × desempenho sem LLM
P("### Cruzamento: dependência × desempenho medido sem LLM"); P()
P("| Dependência | Sim | Não | NÃO INFORMADO |"); P("|---|---|---|---|")
for k in ["Sim [analisada]", "Sim [citada]", "Não"]:
    arts = [a for a in IDS if dep[a] == k]
    cel = []
    for d_ in ["Sim", "Não", "NÃO INFORMADO"]:
        xs = [a for a in arts if dsl[a] == d_]
        cel.append(f"{len(xs)} ({lista(xs)})")
    P(f"| {k} | " + " | ".join(cel) + " |")
P()

# dependência × nível
P("### Cruzamento: dependência × nível de ensino (múltiplo)"); P()
niv = {a: nivel(a) for a in IDS}
nvs = ["Ensino Fundamental", "Ensino Médio", "Graduação", "Pós-graduação", "Outro/formação livre", "NÃO INFORMADO"]
P("| Dependência | " + " | ".join(nvs) + " |"); P("|---|" + "---:|" * len(nvs))
for k in ["Sim [analisada]", "Sim [citada]", "Não"]:
    arts = [a for a in IDS if dep[a] == k]
    P(f"| {k} | " + " | ".join(str(sum(1 for a in arts if n_ in niv[a])) for n_ in nvs) + " |")
P()

# mitigações
mit_por_art = defaultdict(list)
for k, xs in MIT.items():
    for a in xs: mit_por_art[a].append(k)
c = Counter({k: len(xs) for k, xs in MIT.items()}); m = {k: xs for k, xs in MIT.items()}
tabela("Mitigações implementadas (de Grau de restrição e obs)", c, m,
       nota=f"Categorias múltiplas. Artigos com pelo menos uma mitigação: {len(mit_por_art)} de {N}. "
            f"Com mitigação de desenho da ferramenta ({'; '.join(sorted(DESIGN))}): "
            f"{len([a for a in mit_por_art if set(mit_por_art[a]) & DESIGN])}. "
            f"Sem nenhuma: {lista([a for a in IDS if a not in mit_por_art])}.")

c, m = agrupa(rs)
tabela("Grau de restrição (apoio)", c, m)

# mitigação de desenho × resultado da medida sem LLM
P("### Cruzamento: mitigação de desenho × direção da medida sem LLM (só Sim, formas A e B2)"); P()
P("| Grupo | " + " | ".join(dirs) + " | Total |"); P("|---|" + "---:|" * (len(dirs) + 1))
alvo = [a for a in sim if FORMA[a][0] in "A" or FORMA[a].startswith("B2")]
for nome, filt in [("com mitigação de desenho", lambda a: bool(set(mit_por_art.get(a, [])) & DESIGN)),
                   ("sem mitigação de desenho", lambda a: not (set(mit_por_art.get(a, [])) & DESIGN))]:
    arts = [a for a in alvo if filt(a)]
    cel = []
    for d_ in dirs:
        xs = [a for a in arts if DIR_SEM_LLM[a] == d_]
        cel.append(f"{len(xs)} ({lista(xs)})" if xs else "0")
    P(f"| {nome} | " + " | ".join(cel) + f" | {len(arts)} |")
P()
P("### Cruzamento: grau de restrição × direção da medida sem LLM (só Sim, formas A e B2)"); P()
for a in sorted(alvo):
    P(f"- {a}: restrição={rs[a]}; forma={FORMA[a][:2]}; direção={DIR_SEM_LLM[a]}; mitigações={mit_por_art.get(a, [])}")
P()

# NÃO INFORMADO em Desempenho sem LLM: há grupo controle sem LLM?
ni = [a for a in IDS if dsl[a] == "NÃO INFORMADO"]
com_ctl = [a for a in ni if "controle" in (art[a]["Desempenho medido sem LLM"]["obs"]
                                          + art[a]["Desempenho medido sem LLM"].get("revisao", {}).get("valor_anterior", "")).lower()
           and "sem" in (art[a]["Desempenho medido sem LLM"]["obs"]
                         + art[a]["Desempenho medido sem LLM"].get("revisao", {}).get("valor_anterior", "")).lower()]
P(f"### NÃO INFORMADO em Desempenho sem LLM: {len(ni)} ({lista(ni)})")
P(f"- mencionam grupo controle/condição sem LLM no obs ou valor anterior (busca textual, conferir à mão): {lista(com_ctl)}")
# Conferência manual (leitura do obs): têm grupo controle realmente sem LLM com a mesma avaliação,
# e ficaram NÃO INFORMADO só porque não se sabe se o grupo LLM tinha acesso no pós-teste —
# a mesma situação dos B2 (15, 28, 29, 52, 61), que ficaram Sim.
NI_COM_CONTROLE = ["01", "26", "27", "34", "45", "54"]
NI_CONTROLE_AMBIGUO = ["55"]  # resumo diz controle sem IA; Tabela 2 diz ChatGPT livre
assert set(NI_COM_CONTROLE + NI_CONTROLE_AMBIGUO) <= set(ni)
P(f"- conferência manual — controle sem LLM claro: {len(NI_COM_CONTROLE)} ({lista(NI_COM_CONTROLE)}); ambíguo: {lista(NI_CONTROLE_AMBIGUO)}")
P(f"- sem nenhuma condição sem LLM: {len(ni) - len(NI_COM_CONTROLE) - len(NI_CONTROLE_AMBIGUO)} "
  f"({lista(set(ni) - set(NI_COM_CONTROLE) - set(NI_CONTROLE_AMBIGUO))})")
P()

# matriz de viabilidade (QP7)
P("### Matriz de viabilidade (QP7)"); P()
viab = {}
for f in glob.glob(os.path.join(RAIZ, "viabilidade", "_resumo-final.md")):
    for linha in open(f, encoding="utf-8"):
        p = [x.strip() for x in linha.strip().strip("|").split("|")]
        if len(p) == 9 and p[0].isdigit() and p[7] in "RPN":
            viab[p[0]] = p[7]
c, m = agrupa({a: viab.get(a, "?") for a in IDS})
tabela("QP7 na matriz de viabilidade", c, m, ordem=["R", "P", "N"])

# ---------------------------------------------------------------- CSV de codificação
os.makedirs(SAIDA, exist_ok=True)
linhas = []
def add(a, campo, valor, cat): linhas.append([a, campo, valor.replace("\n", " "), cat])
for a in IDS:
    add(a, "Dependência investigada", v(a, "Dependência investigada"), dep[a])
    for x in DEP_METODO.get(a, []): add(a, "Dependência investigada (método)", v(a, "Dependência investigada"), x)
    for x in DEP_ACHADO.get(a, []): add(a, "Dependência investigada (achado)", art[a]["Dependência investigada"]["obs"], x)
    add(a, "Desempenho medido sem LLM", v(a, "Desempenho medido sem LLM"), dsl[a])
    if a in FORMA:
        add(a, "Desempenho medido sem LLM (forma)", v(a, "Desempenho medido sem LLM"), FORMA[a])
        add(a, "Desempenho medido sem LLM (direção)", v(a, "Desempenho medido sem LLM"), DIR_SEM_LLM[a])
    add(a, "Retenção", v(a, "Retenção"), ret[a])
    for x in mit_por_art.get(a, []):
        add(a, "Grau de restrição (mitigação implementada)",
            v(a, "Grau de restrição") + " | obs: " + art[a]["Grau de restrição"]["obs"], x)
    add(a, "Resultados reportados (direção geral)", v(a, "Resultados reportados")[:300], dg[a])
with open(os.path.join(SAIDA, "QP7-codificacao.csv"), "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["artigo", "campo", "valor_original", "categoria"])
    w.writerows(linhas)

texto = "\n".join(out)
open(os.path.join(os.path.dirname(__file__), "QP7-saida.md"), "w", encoding="utf-8").write(texto)
sys.stdout.reconfigure(encoding="utf-8")
print(texto)
print(f"\nCSV: {len(linhas)} linhas")
