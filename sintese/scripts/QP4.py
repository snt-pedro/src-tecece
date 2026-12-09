# -*- coding: utf-8 -*-
"""QP4 — Em que medida os estudos avaliaram o impacto na aprendizagem, com quais métodos e resultados?

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(feita lendo `Avaliação de impacto`, `Método de avaliação`, `Resultados reportados`,
`Tipo de estudo`, `Desempenho medido sem LLM` e `Disciplina ou contexto`, com `obs`
e blocos `revisao`), grava sintese/QP4-codificacao.csv e imprime todas
as tabelas usadas em QP4-sintese.md.

Uso (na raiz do projeto):  python sintese/scripts/QP4.py
"""
import csv, glob, json, os, re, sys, statistics
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
VIAB = os.path.join(ROOT, "viabilidade", "_resumo-final.md")
OUT_CSV = os.path.join(ROOT, "sintese", "QP4-codificacao.csv")
N_TOTAL = 64

# ---------------------------------------------------------------- categorias
INSTR = {
    "PROVA": "Prova, quiz ou pré/pós-teste de conhecimento ou habilidade",
    "TAREFA": "Nota de tarefa, exercício ou projeto feito na intervenção",
    "RUBRICA": "Correção por rubrica ou por avaliadores humanos (código, projeto, respostas)",
    "CODAUTO": "Correção automática ou análise de código (casos de teste, juiz online, Dr.Scratch)",
    "ESCALA": "Escala de autorrelato (competências, autoeficácia, motivação, aprendizagem percebida)",
    "LOGS": "Logs de interação ou da plataforma (erros, submissões, tempo)",
    "NOTA": "Nota final, aprovação ou exame da disciplina (dado institucional)",
}
DESENHO = {
    "ENTRE": "Entre grupos (experimental × comparação)",
    "INTRA": "Intra-sujeitos / cruzado (o mesmo aluno passa pelas condições)",
    "PREPOS1": "Pré/pós com grupo único, sem comparação",
    "SOPOS": "Só medida final, sem comparação nem linha de base",
    "CORR": "Correlacional / observacional (subgrupos autosselecionados, perfis, coortes históricas)",
}
COMP = {
    "SEM": "Comparação com condição sem LLM (ensino usual, recursos convencionais, outra ferramenta sem IA)",
    "OUTRA": "Comparação entre variantes de LLM (todos os braços usam alguma LLM)",
    "NIC": "Comparador não descrito na extração",
    "CORR": "Comparação de subgrupos não manipulados (uso autorrelatado, perfis, coortes)",
    "NENHUM": "Sem grupo de comparação",
}
DIR = {
    "POS": "positivo", "MISTO": "misto", "SEMDIF": "sem diferença",
    "NEG": "negativo", "NI": "NÃO INFORMADO",
}
NAT = {
    "A": "(a) desempenho sem LLM (prova/pós-teste declarado sem a ferramenta, ou aluno nunca usa a LLM)",
    "B": "(b) desempenho em tarefa com a LLM disponível",
    "NI": "(a/b?) desempenho com condição de acesso à LLM não informada",
    "C": "(c) autorrelato / percepção de aprendizagem ou competência",
}

# codificação dos 55 artigos com Avaliação de impacto = Sim
# artigo: (desenhos, comparadores, tem_pre_teste, instrumentos, direção_aprendizagem,
#          {natureza: direção da medida}, ES_desempenho, ES_qualquer, correlação, teste_estat, N, sessão_única)
#  ES: tamanho de efeito padronizado (d, g, η², r, CLES, δ) reportado
#  teste_estat: "S" teste de significância no desfecho de aprendizagem; "N" nenhum; "P" parcial
C = {
 "01": (["ENTRE"], ["SEM"], True, ["PROVA","ESCALA"], "POS", {"NI":"POS","C":"POS"}, False, True, False, "S", 80, False),
 "03": (["ENTRE"], ["OUTRA"], True, ["PROVA","TAREFA","RUBRICA","LOGS","ESCALA"], "MISTO", {"NI":"MISTO","B":"POS"}, True, True, False, "S", 74, False),
 "04": (["ENTRE"], ["SEM"], False, ["TAREFA","CODAUTO","ESCALA"], "POS", {"B":"POS"}, True, True, False, "N", 202, False),
 "05": (["CORR"], ["CORR"], False, ["PROVA"], "MISTO", {"A":"MISTO"}, True, True, False, "S", 158, False),
 "07": (["ENTRE"], ["OUTRA"], True, ["PROVA","RUBRICA","LOGS"], "POS", {"NI":"POS"}, True, True, False, "S", 124, False),
 "08": (["PREPOS1"], ["NENHUM"], True, ["PROVA","RUBRICA"], "POS", {"NI":"POS"}, False, False, False, "N", 57, False),
 "12": (["ENTRE"], ["SEM"], True, ["PROVA","TAREFA","RUBRICA","ESCALA"], "POS", {"A":"POS","C":"POS"}, False, False, False, "S", 160, False),
 "13": (["INTRA"], ["SEM"], False, ["TAREFA","RUBRICA","PROVA","ESCALA"], "MISTO", {"B":"MISTO"}, True, True, False, "S", 27, False),
 "14": (["CORR","INTRA"], ["CORR","SEM"], False, ["NOTA","TAREFA","RUBRICA","ESCALA"], "MISTO", {"NI":"SEMDIF","B":"MISTO"}, False, False, True, "P", 65, False),
 "15": (["ENTRE"], ["SEM","OUTRA"], True, ["PROVA","ESCALA"], "SEMDIF", {"NI":"SEMDIF","C":"POS"}, True, True, False, "S", 83, False),
 "16": (["ENTRE"], ["SEM"], False, ["PROVA"], "POS", {"A":"POS"}, False, False, False, "S", 343, False),
 "17": (["INTRA"], ["OUTRA"], False, ["PROVA","CODAUTO","RUBRICA","ESCALA"], "MISTO", {"A":"SEMDIF","B":"MISTO","C":"POS"}, True, True, False, "S", 18, True),
 "18": (["ENTRE"], ["SEM"], True, ["ESCALA"], "POS", {"C":"POS"}, False, True, False, "S", 49, False),
 "19": (["ENTRE"], ["SEM"], True, ["PROVA","TAREFA","RUBRICA","LOGS"], "SEMDIF", {"A":"SEMDIF"}, False, False, False, "S", 55, False),
 "20": (["ENTRE"], ["OUTRA"], True, ["ESCALA"], "MISTO", {"C":"MISTO"}, False, False, False, "S", 61, False),
 "21": (["ENTRE"], ["SEM"], False, ["PROVA","TAREFA","NOTA"], "SEMDIF", {"A":"SEMDIF","B":"SEMDIF"}, False, False, False, "S", 182, False),
 "22": (["INTRA"], ["NIC"], False, ["PROVA","RUBRICA","ESCALA"], "POS", {"A":"POS","C":"POS"}, False, False, False, "S", 24, True),
 "23": (["ENTRE"], ["SEM"], False, ["LOGS"], "POS", {"B":"POS"}, False, False, False, "N", 100, False),
 "24": (["ENTRE"], ["OUTRA"], True, ["PROVA","TAREFA","RUBRICA","ESCALA"], "POS", {"NI":"POS","B":"POS"}, False, False, False, "S", 20, True),
 "25": (["CORR"], ["CORR"], False, ["PROVA","NOTA","ESCALA"], "NEG", {"A":"NEG"}, False, False, True, "S", 231, False),
 "26": (["ENTRE"], ["SEM"], True, ["PROVA","ESCALA","LOGS"], "MISTO", {"NI":"MISTO","C":"MISTO"}, False, False, False, "S", 71, False),
 "27": (["ENTRE"], ["SEM","OUTRA"], True, ["PROVA","TAREFA","RUBRICA","ESCALA"], "POS", {"NI":"POS","B":"POS"}, False, True, True, "S", 157, True),
 "28": (["ENTRE"], ["SEM"], True, ["PROVA"], "POS", {"NI":"POS"}, True, True, False, "S", 18, False),
 "29": (["ENTRE"], ["SEM"], True, ["PROVA","LOGS"], "MISTO", {"NI":"MISTO"}, False, False, False, "S", 71, False),
 "31": (["ENTRE"], ["SEM","OUTRA"], False, ["LOGS","ESCALA"], "POS", {"B":"POS"}, True, True, False, "S", 87, False),
 "32": (["ENTRE"], ["SEM"], False, ["PROVA"], "POS", {"NI":"POS"}, False, False, False, "N", 140, False),
 "33": (["PREPOS1"], ["NENHUM"], True, ["PROVA"], "POS", {"NI":"POS"}, False, False, False, "N", 31, True),
 "34": (["ENTRE"], ["SEM"], False, ["TAREFA","ESCALA"], "NI", {}, False, False, False, "N", 60, False),
 "35": (["ENTRE"], ["SEM"], False, ["TAREFA","CODAUTO","RUBRICA","ESCALA"], "MISTO", {"B":"MISTO","NI":"NEG"}, False, False, False, "S", 24, True),
 "37": (["INTRA"], ["SEM"], False, ["TAREFA","RUBRICA","ESCALA"], "POS", {"B":"POS"}, True, True, False, "S", 30, False),
 "38": (["CORR"], ["CORR"], False, ["TAREFA","PROVA","ESCALA"], "SEMDIF", {"B":"SEMDIF"}, False, False, False, "S", 86, False),
 "39": (["CORR"], ["CORR"], False, ["TAREFA","CODAUTO","PROVA","LOGS"], "MISTO", {"B":"POS","A":"SEMDIF"}, False, False, False, "S", 412, False),
 "40": (["CORR"], ["CORR"], False, ["LOGS"], "SEMDIF", {"NI":"SEMDIF"}, True, True, False, "S", 366, False),
 "41": (["PREPOS1"], ["NENHUM"], True, ["PROVA","CODAUTO","ESCALA"], "POS", {"A":"POS"}, False, False, False, "N", 19, True),
 "42": (["ENTRE"], ["SEM"], True, ["PROVA","ESCALA"], "POS", {"A":"POS"}, True, True, False, "S", 147, False),
 "43": (["ENTRE"], ["OUTRA"], True, ["PROVA","ESCALA"], "POS", {"NI":"POS","C":"MISTO"}, False, True, False, "S", 111, False),
 "45": (["ENTRE"], ["SEM"], False, ["LOGS","PROVA"], "POS", {"B":"POS"}, False, False, False, "S", 94, False),
 "46": (["ENTRE"], ["OUTRA"], True, ["PROVA","ESCALA"], "POS", {"NI":"POS"}, False, False, False, "S", 80, False),
 "47": (["SOPOS"], ["NENHUM"], False, ["TAREFA","ESCALA"], "POS", {"B":"POS"}, False, False, False, "N", 27, False),
 "48": (["ENTRE"], ["SEM"], True, ["PROVA","LOGS","ESCALA"], "POS", {"A":"POS"}, True, True, False, "S", 68, False),
 "50": (["ENTRE"], ["SEM"], False, ["TAREFA","CODAUTO","LOGS"], "POS", {"B":"POS"}, False, False, False, "S", 37, True),
 "52": (["ENTRE"], ["SEM"], True, ["PROVA","RUBRICA","ESCALA"], "MISTO", {"NI":"MISTO","C":"POS"}, True, True, False, "S", 41, True),
 "53": (["ENTRE"], ["OUTRA"], False, ["TAREFA","PROVA"], "SEMDIF", {"B":"SEMDIF"}, False, False, False, "S", 148, False),
 "54": (["ENTRE"], ["SEM"], True, ["ESCALA","TAREFA","RUBRICA"], "POS", {"NI":"POS","C":"POS"}, True, True, False, "S", 79, False),
 "55": (["ENTRE"], ["SEM"], True, ["PROVA","LOGS"], "POS", {"NI":"POS"}, True, True, True, "S", 120, False),
 "56": (["INTRA"], ["SEM"], False, ["TAREFA","RUBRICA","CODAUTO","ESCALA"], "POS", {"B":"POS","C":"POS"}, False, False, False, "S", 24, False),
 "57": (["CORR"], ["CORR"], False, ["NOTA","ESCALA"], "NI", {"NI":"NI"}, False, False, False, "N", 166, False),
 "58": (["INTRA"], ["OUTRA"], False, ["PROVA","ESCALA"], "SEMDIF", {"NI":"SEMDIF","C":"POS"}, False, True, False, "S", 24, True),
 "59": (["ENTRE"], ["SEM"], False, ["TAREFA","PROVA","RUBRICA","ESCALA"], "MISTO", {"A":"MISTO","B":"SEMDIF"}, True, True, False, "S", 140, False),
 "61": (["ENTRE"], ["SEM"], True, ["PROVA","ESCALA"], "NEG", {"NI":"NEG","C":"NEG"}, True, True, False, "S", 153, False),
 "62": (["ENTRE"], ["SEM"], True, ["PROVA","ESCALA","LOGS"], "POS", {"A":"POS","C":"POS"}, True, True, False, "S", 215, False),
 "64": (["CORR"], ["CORR"], False, ["NOTA","ESCALA"], "POS", {"NI":"POS"}, False, False, False, "N", 3857, False),
 "65": (["INTRA"], ["SEM"], False, ["TAREFA","CODAUTO","ESCALA"], "POS", {"B":"POS"}, False, False, False, "S", 20, True),
 "66": (["ENTRE"], ["OUTRA"], False, ["TAREFA","LOGS","ESCALA"], "POS", {"B":"POS","C":"POS"}, False, False, False, "S", 100, False),
 "67": (["INTRA"], ["SEM"], False, ["PROVA","TAREFA","RUBRICA"], "POS", {"B":"POS"}, False, False, False, "S", 26, False),
}
# 9 artigos com Avaliação de impacto = Não: o que mediram no lugar
NAO = {
 "02": "taxa de execução do código e percepção/interesse (survey)",
 "06": "desempenho em tarefas com ChatGPT disponível, correlacionado a interesse e matemática; sem linha de base",
 "09": "desempenho do ChatGPT × notas dos alunos; autoavaliação e utilidade percebida",
 "36": "comportamentos de autorregulação em gravações de tela; rubrica só para agrupar",
 "44": "carga cognitiva e autoeficácia (autorrelato)",
 "49": "percepções (TAM) e notas em questão de prova sobre código gerado por LLM",
 "51": "pedidos de ajuda e % de alunos com erro não resolvido (autorrelato)",
 "60": "percepções e métricas do código refatorado com ChatGPT",
 "63": "engajamento autorrelatado",
}

# ---------------------------------------------------------------- leitura
def load():
    arts = {}
    for p in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
        d = json.load(open(p, encoding="utf-8"))
        arts[d["artigo"]] = d["campos"]
    return arts

def fmt_list(xs):
    return ", ".join(sorted(xs))

def pct(n, d=N_TOTAL):
    return f"{100*n/d:.1f}%"

def table(rows, header):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join(["---"] * len(header)) + "|")
    for r in rows:
        print("| " + " | ".join(str(x) for x in r) + " |")
    print()

def tipo_norm(t):
    t = t.lower()
    if t.startswith("experimento"): return "experimento"
    if t.startswith("quase"): return "quase-experimento"
    if t.startswith("métodos mistos"): return "métodos mistos"
    if t.startswith("estudo de desenvolvimento"): return "desenv. de ferramenta c/ avaliação"
    if t.startswith("estudo observacional"): return "observacional/exploratório"
    if t.startswith("outro"): return "outro (piloto/comparativo)"
    if t.startswith("estudo de caso"): return "estudo de caso"
    if t.startswith("relato"): return "relato de experiência"
    if t.startswith("survey"): return "survey"
    if "não informado" in t: return "NÃO INFORMADO"
    return t

def principal_nat(nats):
    for k in ("A", "NI", "B", "C"):
        if k in nats:
            return k
    return "nenhuma"

def nivel_abc(a):
    des, comp, _, _, _, nats, *_ = C[a]
    if not any(k in nats for k in ("A", "B", "NI")):
        return "C"
    if comp == ["NENHUM"]:
        return "B"
    return "A"

def main():
    arts = load()
    assert len(arts) == N_TOTAL, len(arts)
    sim = sorted(C); nao = sorted(NAO)
    assert len(sim) + len(nao) == N_TOTAL
    for a in arts:
        v = arts[a]["Avaliação de impacto"]["valor"]
        esperado = "Sim" if a in C else "Não"
        assert v.startswith(esperado), (a, v)
    S = len(sim)

    # ------------------------------------------------ CSV de codificação
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["artigo", "campo", "valor_original", "categoria"])
        for a in sorted(arts):
            c = arts[a]
            av = c["Avaliação de impacto"]["valor"]
            w.writerow([a, "Avaliação de impacto", av, "Sim" if a in C else "Não"])
            if a in NAO:
                w.writerow([a, "Avaliação de impacto", av, "medido no lugar: " + NAO[a]])
                continue
            des, comp, pre, ins, d, nats, esd, esq, corr, teste, n, ses = C[a]
            w.writerow([a, "Avaliação de impacto", av, "nível " + nivel_abc(a)])
            m = c["Método de avaliação"]["valor"]
            for x in des: w.writerow([a, "Método de avaliação", m, "desenho: " + DESENHO[x]])
            for x in comp: w.writerow([a, "Método de avaliação", m, "comparador: " + COMP[x]])
            w.writerow([a, "Método de avaliação", m, "pré-teste: " + ("sim" if pre else "não")])
            for x in ins: w.writerow([a, "Método de avaliação", m, "instrumento: " + INSTR[x]])
            r = c["Resultados reportados"]["valor"]
            w.writerow([a, "Resultados reportados", r, "direção (aprendizagem): " + DIR[d]])
            for k, v in nats.items():
                w.writerow([a, "Resultados reportados", r, f"natureza {NAT[k]} -> {DIR[v]}"])
            w.writerow([a, "Resultados reportados", r, "tamanho de efeito (desempenho): " + ("sim" if esd else "não")])
            w.writerow([a, "Resultados reportados", r, "teste estatístico: " + {"S":"sim","N":"não","P":"parcial"}[teste]])
            w.writerow([a, "Disciplina ou contexto", c["Disciplina ou contexto"]["valor"], f"N={n}" + ("; sessão única" if ses else "")])

    # ------------------------------------------------ cobertura
    print("## Cobertura\n")
    viab = {}
    for line in open(VIAB, encoding="utf-8"):
        m = re.match(r"\|\s*(\d\d)\s*\|(.*)\|\s*$", line)
        if m:
            cols = [x.strip() for x in m.group(2).split("|")]
            if len(cols) == 8 and cols[3] in "RPN":
                viab[m.group(1)] = cols[3]
    cv = Counter(viab[a] for a in arts)
    table([[k, cv[k], pct(cv[k]), fmt_list([a for a in arts if viab[a] == k])] for k in "RPN"],
          ["Matriz QP4", "n", "% de N", "artigos"])
    tab = [[k, sum(1 for a in arts if viab[a] == k and a in C), sum(1 for a in arts if viab[a] == k and a in NAO)] for k in "RPN"]
    table(tab, ["Matriz", "Avaliação=Sim", "Avaliação=Não"])

    print("Estado por campo (64 artigos)\n")
    rows = []
    for campo in ["Avaliação de impacto", "Método de avaliação", "Resultados reportados", "Tipo de estudo", "Desempenho medido sem LLM"]:
        e = Counter(arts[a][campo]["estado"] for a in arts)
        rev = sum(1 for a in arts if "revisao" in arts[a][campo])
        rows.append([campo] + [e.get(k, 0) for k in ("OK", "NÃO INFORMADO", "NÃO SE APLICA")] + [rev])
    table(rows, ["Campo", "OK", "NÃO INFORMADO", "NÃO SE APLICA", "revisados à mão"])
    dl = Counter(arts[a]["Desempenho medido sem LLM"]["valor"].split(" ")[0].strip("—") for a in arts)
    print("Desempenho medido sem LLM (valor, 64):", dict(dl), "\n")

    # ------------------------------------------------ avaliação de impacto
    print("## Avaliação de impacto\n")
    table([["Sim", S, pct(S), fmt_list(sim)], ["Não", len(nao), pct(len(nao)), fmt_list(nao)]],
          ["Avaliação de impacto", "n", "% de N", "artigos"])
    na = Counter(nivel_abc(a) for a in sim)
    lab = {"A": "A — desfecho medido com comparação", "B": "B — desfecho medido sem comparação", "C": "C — só autorrelato/percepção"}
    table([[lab[k], na[k], pct(na[k]), pct(na[k], S), fmt_list([a for a in sim if nivel_abc(a) == k])] for k in "ABC"],
          ["Nível (EXTRACAO.md)", "n", "% de N", "% dos 55", "artigos"])
    rev_sim = [a for a in sim if "revisao" in arts[a]["Avaliação de impacto"]]
    rev_nao = [a for a in nao if "revisao" in arts[a]["Avaliação de impacto"]]
    print("Avaliação de impacto revisada à mão (fronteira Sim/Não): Sim", fmt_list(rev_sim), "| Não", fmt_list(rev_nao), "\n")

    # ------------------------------------------------ método: desenho, comparador, instrumentos
    print("## Desenho\n")
    cd = Counter(x for a in sim for x in C[a][0])
    table([[DESENHO[k], cd[k], pct(cd[k]), pct(cd[k], S), fmt_list([a for a in sim if k in C[a][0]])] for k in DESENHO],
          ["Desenho", "n", "% de N", "% dos 55", "artigos"])
    print("## Comparador\n")
    cc = Counter(x for a in sim for x in C[a][1])
    table([[COMP[k], cc[k], pct(cc[k]), pct(cc[k], S), fmt_list([a for a in sim if k in C[a][1]])] for k in COMP],
          ["Comparador", "n", "% de N", "% dos 55", "artigos"])
    pre = [a for a in sim if C[a][2]]
    print(f"Com pré-teste/linha de base de aprendizagem: {len(pre)}/{S} ({fmt_list(pre)})\n")
    sem_pre_entre = [a for a in sim if "ENTRE" in C[a][0] and not C[a][2]]
    print(f"Entre grupos sem pré-teste: {len(sem_pre_entre)} ({fmt_list(sem_pre_entre)})\n")

    print("## Instrumentos\n")
    ci = Counter(x for a in sim for x in C[a][3])
    table([[INSTR[k], ci[k], pct(ci[k]), pct(ci[k], S), fmt_list([a for a in sim if k in C[a][3]])] for k in INSTR],
          ["Instrumento", "n", "% de N", "% dos 55", "artigos"])
    so_escala = [a for a in sim if C[a][3] == ["ESCALA"]]
    print("Só escala de autorrelato:", fmt_list(so_escala))
    ninst = Counter(len(C[a][3]) for a in sim)
    print("Nº de instrumentos por estudo:", dict(sorted(ninst.items())), "\n")

    # ------------------------------------------------ direção
    print("## Direção (aprendizagem, como os autores dizem)\n")
    cdir = Counter(C[a][4] for a in sim)
    table([[DIR[k], cdir[k], pct(cdir[k]), pct(cdir[k], S), fmt_list([a for a in sim if C[a][4] == k])] for k in DIR],
          ["Direção", "n", "% de N", "% dos 55", "artigos"])

    # ------------------------------------------------ natureza da medida
    print("## Natureza da medida (por medida; um artigo pode ter várias)\n")
    cn = Counter(k for a in sim for k in C[a][5])
    table([[NAT[k], cn[k], pct(cn[k]), fmt_list([a for a in sim if k in C[a][5]])] for k in NAT],
          ["Natureza", "n artigos", "% de N", "artigos"])
    print("Natureza × direção da medida (contagem de medidas)\n")
    rows = []
    for k in NAT:
        cnt = Counter(C[a][5][k] for a in sim if k in C[a][5])
        tot = sum(cnt.values())
        rows.append([NAT[k]] + [cnt.get(d, 0) for d in DIR] + [tot,
                    f"{100*cnt.get('POS',0)/tot:.0f}%" if tot else "-"])
    table(rows, ["Natureza"] + [DIR[d] for d in DIR] + ["total", "% positivo"])
    for k in NAT:
        print(f"  {k}: " + "; ".join(f"{DIR[d]}: {fmt_list([a for a in sim if C[a][5].get(k) == d])}" for d in DIR if any(C[a][5].get(k) == d for a in sim)))
    print()
    pn = {a: principal_nat(C[a][5]) for a in sim}
    print("Natureza principal por artigo (A > NI > B > C)\n")
    rows = []
    for k in ["A", "NI", "B", "C", "nenhuma"]:
        arts_k = [a for a in sim if pn[a] == k]
        cnt = Counter(C[a][4] for a in arts_k)
        rows.append([k, len(arts_k)] + [cnt.get(d, 0) for d in DIR] + [fmt_list(arts_k)])
    table(rows, ["Natureza principal", "n"] + [DIR[d] for d in DIR] + ["artigos"])

    # campo Desempenho sem LLM × natureza A
    print("Campo `Desempenho medido sem LLM` × natureza (a) nesta codificação\n")
    rows = []
    for v in ["Sim", "Não", "NÃO"]:
        arts_v = [a for a in sim if arts[a]["Desempenho medido sem LLM"]["valor"].startswith(v)]
        comA = [a for a in arts_v if "A" in C[a][5]]
        semA = [a for a in arts_v if "A" not in C[a][5]]
        rows.append([v if v != "NÃO" else "NÃO INFORMADO", len(arts_v), fmt_list(comA), fmt_list(semA)])
    table(rows, ["Campo (55 com avaliação)", "n", "com medida (a) do grupo LLM", "sem medida (a) do grupo LLM"])

    # ------------------------------------------------ cruzamentos
    print("## Direção × tipo de estudo\n")
    tipos = {a: tipo_norm(arts[a]["Tipo de estudo"]["valor"]) for a in arts}
    ordem = Counter(tipos[a] for a in sim).most_common()
    rows = []
    for t, _ in ordem:
        aa = [a for a in sim if tipos[a] == t]
        cnt = Counter(C[a][4] for a in aa)
        rows.append([t, len(aa)] + [cnt.get(d, 0) for d in DIR] + [fmt_list(aa)])
    table(rows, ["Tipo de estudo", "n"] + [DIR[d] for d in DIR] + ["artigos"])
    print("Tipo de estudo dos 9 'Não':", {a: tipos[a] for a in nao}, "\n")

    print("## Direção × desenho / comparador\n")
    rows = []
    for k in DESENHO:
        aa = [a for a in sim if k in C[a][0]]
        cnt = Counter(C[a][4] for a in aa)
        rows.append([DESENHO[k], len(aa)] + [cnt.get(d, 0) for d in DIR])
    table(rows, ["Desenho", "n"] + [DIR[d] for d in DIR])
    rows = []
    for k in COMP:
        aa = [a for a in sim if k in C[a][1]]
        cnt = Counter(C[a][4] for a in aa)
        rows.append([COMP[k], len(aa)] + [cnt.get(d, 0) for d in DIR])
    table(rows, ["Comparador", "n"] + [DIR[d] for d in DIR])

    print("## Subconjunto mais exigente: comparação com condição sem LLM + medida (a) do grupo LLM\n")
    forte = [a for a in sim if "A" in C[a][5] and ("SEM" in C[a][1] or "NIC" in C[a][1] or "CORR" in C[a][1])]
    for a in forte:
        print(f"  {a}: desenho={C[a][0]} comp={C[a][1]} dir(a)={DIR[C[a][5]['A']]} N={C[a][10]} tipo={tipos[a]}")
    forte2 = [a for a in sim if "A" in C[a][5] and "SEM" in C[a][1] and "ENTRE" in C[a][0]]
    print("  entre grupos manipulados, controle sem LLM, medida (a):", fmt_list(forte2),
          Counter(C[a][5]["A"] for a in forte2), "\n")

    print("## Tamanho de efeito e teste estatístico\n")
    esd = [a for a in sim if C[a][6]]
    esq = [a for a in sim if C[a][7]]
    corr = [a for a in sim if C[a][8]]
    tN = [a for a in sim if C[a][9] == "N"]; tP = [a for a in sim if C[a][9] == "P"]
    table([
        ["Tamanho de efeito padronizado em desfecho de desempenho/aprendizagem", len(esd), pct(len(esd), S), fmt_list(esd)],
        ["Tamanho de efeito em qualquer desfecho (inclui afetivos/percepção)", len(esq), pct(len(esq), S), fmt_list(esq)],
        ["Coeficiente de correlação como resultado principal ou complementar", len(corr), pct(len(corr), S), fmt_list(corr)],
        ["Sem teste de significância no desfecho de aprendizagem", len(tN), pct(len(tN), S), fmt_list(tN)],
        ["Teste só em parte dos desfechos", len(tP), pct(len(tP), S), fmt_list(tP)],
    ], ["Item", "n", "% dos 55", "artigos"])
    cnt = Counter(C[a][4] for a in esd)
    print("Direção entre os que reportam ES de desempenho:", {DIR[k]: v for k, v in cnt.items()}, "\n")

    print("## N dos estudos com avaliação\n")
    Ns = [C[a][10] for a in sim]
    Ns_sem64 = [C[a][10] for a in sim if a != "64"]
    print(f"N (55): mediana={statistics.median(Ns)}, Q1={statistics.quantiles(Ns, n=4)[0]}, Q3={statistics.quantiles(Ns, n=4)[2]}, min={min(Ns)}, max={max(Ns)} (64 = matrículas históricas)")
    print(f"N sem o 64: mediana={statistics.median(Ns_sem64)}, max={max(Ns_sem64)}\n")
    faixas = [("< 30", 0, 29), ("30–59", 30, 59), ("60–99", 60, 99), ("100–199", 100, 199), ("≥ 200", 200, 10**6)]
    rows = []
    for lab_, lo, hi in faixas:
        aa = [a for a in sim if lo <= C[a][10] <= hi]
        cnt = Counter(C[a][4] for a in aa)
        rows.append([lab_, len(aa), pct(len(aa), S)] + [cnt.get(d, 0) for d in DIR] + [fmt_list(aa)])
    table(rows, ["N", "n", "% dos 55"] + [DIR[d] for d in DIR] + ["artigos"])
    for k in DESENHO:
        v = [C[a][10] for a in sim if k in C[a][0]]
        if v:
            print(f"  mediana N {k}: {statistics.median(v)} (n={len(v)})")
    ses = [a for a in sim if C[a][11]]
    cnt = Counter(C[a][4] for a in ses)
    print(f"\nSessão única (≤ 1 dia): {len(ses)} ({fmt_list(ses)}); direção: { {DIR[k]: v for k, v in cnt.items()} }\n")

    print("## Negativos e sem diferença\n")
    for a in sim:
        if C[a][4] in ("NEG", "SEMDIF") or "NEG" in C[a][5].values():
            print(f"  {a}: dir={DIR[C[a][4]]} nat={C[a][5]} tipo={tipos[a]} N={C[a][10]}")
    print()

if __name__ == "__main__":
    main()
