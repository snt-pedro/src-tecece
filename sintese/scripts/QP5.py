# -*- coding: utf-8 -*-
"""QP5 — Divisão de trabalho aluno–LLM.

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(feita lendo `Atividade do aprendiz mediada`, `Papel da LLM` e `Grau de restrição`,
com `obs` e blocos `revisao`), grava sintese/QP5-codificacao.csv e
imprime todas as tabelas usadas em QP5-sintese.md.

A direção do resultado (cruzamento com QP4) vem da codificação de QP4.py
(dicionário C), importada sem rodar o main.

Uso (na raiz do projeto):  python sintese/scripts/QP5.py
"""
import csv, glob, importlib.util, json, os, re, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
VIAB = os.path.join(ROOT, "viabilidade", "_resumo-final.md")
OUT_CSV = os.path.join(ROOT, "sintese", "QP5-codificacao.csv")
N_TOTAL = 64

spec = importlib.util.spec_from_file_location("qp4", os.path.join(HERE, "QP4.py"))
qp4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(qp4)
C4, DIR = qp4.C, qp4.DIR

# ---------------------------------------------------------------- 1. atividades
# rótulos do formulário; atribuição automática pelo texto do campo (os extratores
# usaram os rótulos literalmente). "NI" = campo NÃO INFORMADO.
ATIV = {
    "CP":  ("compreensão do problema", "Compreensão do problema (entender enunciado, requisitos, conceitos da tarefa)"),
    "PL":  ("planejamento/decomposição", "Planejamento/decomposição (plano, algoritmo, design)"),
    "ESC": ("escrita de código", "Escrita de código"),
    "DEP": ("depuração", "Depuração"),
    "TES": ("teste", "Teste"),
    "EXP": ("explicação/compreensão de código", "Explicação/compreensão de código"),
    "REV": ("revisão/refatoração", "Revisão/refatoração"),
    "REF": ("reflexão/metacognição", "Reflexão/metacognição"),
    "OUT": ("outra", "Outra"),
}
# subcódigos de "outra" (manual, lendo o valor)
OUTRA = {
    "CONC": ("Dúvidas sobre conceitos/teoria fora do código", ["25", "26", "35", "40", "51", "57", "58", "61", "64", "66"]),
    "PRAT": ("Resolver questões/exercícios gerados ou sequenciados pela LLM", ["31", "32", "40", "44", "48"]),
    "API":  ("Consulta de sintaxe, API, bibliotecas", ["35", "38", "61", "67"]),
    "MAT":  ("Conteúdo que não é código (diálogos, imagens, sons) ou material do professor", ["42", "44", "56"]),
    "DIV":  ("Outros (tradução de código e geração de dados; mensagens de erro do compilador; detecção de code smells)", ["25", "45", "60"]),
}

# ---------------------------------------------------------------- 2. papel
PAPEL = {
    "GERA":   "Gerar a resposta/código (solução, trechos, código corrigido ou refatorado)",
    "DICA":   "Dar dicas ou passos graduais, sem a solução",
    "EXPL":   "Explicar (conceitos, código, erros; tutor de perguntas e respostas)",
    "SOCR":   "Questionar (socrático, coach metacognitivo, perguntas-guia)",
    "AVAL":   "Avaliar/dar feedback sobre o código ou o trabalho do aluno (inclui apontar erros)",
    "EXER":   "Gerar exercícios, questões ou material de estudo",
    "ASSIST": "Assistente geral sob demanda, sem papel específico descrito",
    "OUTRO":  "Outro (aluno simulado, membro de equipe, mediador, tradutor de mídia)",
    "NI":     "NÃO INFORMADO",
}
P = {
 "01": ["EXPL", "AVAL", "DICA"], "02": ["OUTRO"], "03": ["EXPL", "SOCR"], "04": ["EXPL", "AVAL"],
 "05": ["GERA", "AVAL", "EXPL", "DICA"], "06": ["GERA"], "07": ["ASSIST"], "08": ["NI"], "09": ["NI"],
 "12": ["EXPL"], "13": ["NI"], "14": ["NI"], "15": ["EXPL", "AVAL"], "16": ["EXPL"],
 "17": ["GERA", "DICA"], "18": ["AVAL", "DICA"], "19": ["AVAL"], "20": ["SOCR", "GERA", "EXPL", "AVAL"],
 "21": ["ASSIST"], "22": ["AVAL", "DICA"], "23": ["EXER", "AVAL"], "24": ["DICA", "AVAL", "OUTRO"],
 "25": ["EXPL", "AVAL", "GERA"], "26": ["EXPL", "AVAL"], "27": ["GERA", "EXPL"], "28": ["EXPL", "AVAL", "DICA"],
 "29": ["DICA", "GERA"], "31": ["AVAL", "EXER"], "32": ["EXER"], "33": ["EXPL"], "34": ["EXPL", "GERA", "AVAL"],
 "35": ["GERA", "EXPL"], "36": ["EXPL", "AVAL"], "37": ["ASSIST"], "38": ["GERA", "AVAL", "EXPL"],
 "39": ["GERA"], "40": ["EXPL", "EXER", "AVAL"], "41": ["SOCR", "DICA", "GERA"], "42": ["EXER"],
 "43": ["EXPL", "AVAL"], "44": ["EXPL", "EXER", "OUTRO"], "45": ["AVAL"], "46": ["SOCR", "DICA", "AVAL", "ASSIST"],
 "47": ["EXPL", "AVAL"], "48": ["EXER"], "49": ["EXER"], "50": ["EXPL", "AVAL", "DICA"], "51": ["EXPL", "GERA"],
 "52": ["OUTRO", "GERA"], "53": ["GERA", "EXPL", "AVAL"], "54": ["AVAL", "SOCR"], "55": ["SOCR", "DICA"],
 "56": ["SOCR", "GERA", "EXPL", "OUTRO"], "57": ["GERA", "AVAL", "EXPL"], "58": ["EXPL"], "59": ["NI"],
 "60": ["GERA", "AVAL"], "61": ["EXPL"], "62": ["AVAL", "EXPL"], "63": ["EXPL", "AVAL"], "64": ["NI"],
 "65": ["GERA"], "66": ["AVAL", "DICA", "EXPL"], "67": ["ASSIST"],
}
# Notas da codificação de papel:
#  17: a solução corrigida é gerada, mas entregue como puzzle de Parsons (andaime) -> GERA + DICA.
#  29: dicas graduais; a 3ª dica é a solução completa -> DICA + GERA.
#  41: "Refine" traduz o pseudocódigo do próprio aluno para Python -> GERA.
#  46: Grupo B (socrático/dicas) e Grupo A (assistente geral).
#  49: código com erros gerado pela LLM como material de tarefa -> EXER.
#  52: aluno simulado (agente ensinável) que gera o código seguindo o aluno -> OUTRO + GERA.

# ---------------------------------------------------------------- 3. grau de restrição
GRAU = ["restrito", "orientado", "livre", "NÃO INFORMADO", "NÃO SE APLICA"]
def graus(valor):
    v = valor.lower()
    if v.startswith("não informado"): return ["NÃO INFORMADO"]
    if v.startswith("não se aplica"): return ["NÃO SE APLICA"]
    return [g for g in ("restrito", "orientado", "livre") if g in v]
def grau_max(gs):
    for g in GRAU:
        if g in gs: return g
# braço de comparação com LLM livre citado só na obs (valor registra só o braço experimental)
BASELINE_LIVRE = ["22", "24", "55", "58", "66"]
# braço de comparação em que a LLM entrega a solução direta (só na obs)
BASELINE_SUBST = ["17"]
# "restrito" em que a obs registra que a LLM entrega ou pode entregar código/solução
#  01 e 04: não se diz se há bloqueio de código; 26: às vezes deu a solução; 29: 3ª dica = solução;
#  31: feedback pode trazer o código corrigido; 43: não recusa e alunos interagiam livremente;
#  51: pedido FIX devolve o código; 52: o código final é o gerado pela LLM; 66: correções concretas de linhas
RESTRITO_VAZA = ["01", "04", "26", "29", "31", "43", "51", "52", "66"]

# ---------------------------------------------------------------- 4. o que restou ao aluno
RESTOU = {
    "TODO":    "Escreve todo o código; a LLM só orienta, explica ou dá feedback (não entrega código por desenho)",
    "ESCDICA": "Escreve o código e pede ajuda sob demanda; a LLM pode dar trechos ou correções",
    "REVISA":  "Revisa, integra ou corrige código gerado pela LLM",
    "SUPERV":  "Só formula pedidos, guia e verifica; o código final é da LLM",
    "NAOCOD":  "Tarefa sem escrita de código (responde questões, estuda conceitos)",
    "VARIA":   "Varia por aluno (uso livre: de escrever tudo a colar a resposta)",
    "ND":      "Não descrito",
}
R = {
 "01": "ESCDICA", "02": "REVISA", "03": "TODO", "04": "ESCDICA", "05": "VARIA", "06": "VARIA", "07": "REVISA",
 "08": "ND", "09": "ND", "12": "ESCDICA", "13": "ND", "14": "VARIA", "15": "ESCDICA", "16": "ESCDICA",
 "17": "ESCDICA", "18": "TODO", "19": "TODO", "20": "ESCDICA", "21": "ESCDICA", "22": "TODO", "23": "TODO",
 "24": "TODO", "25": "ESCDICA", "26": "TODO", "27": "SUPERV", "28": "TODO", "29": "ESCDICA", "31": "TODO",
 "32": "NAOCOD", "33": "ESCDICA", "34": "ESCDICA", "35": "VARIA", "36": "TODO", "37": "ND", "38": "REVISA",
 "39": "REVISA", "40": "TODO", "41": "TODO", "42": "TODO", "43": "ESCDICA", "44": "TODO", "45": "TODO",
 "46": "NAOCOD", "47": "ESCDICA", "48": "NAOCOD", "49": "REVISA", "50": "ESCDICA", "51": "ESCDICA",
 "52": "SUPERV", "53": "REVISA", "54": "TODO", "55": "TODO", "56": "ESCDICA", "57": "VARIA", "58": "NAOCOD",
 "59": "VARIA", "60": "REVISA", "61": "ESCDICA", "62": "TODO", "63": "ESCDICA", "64": "VARIA", "65": "REVISA",
 "66": "TODO", "67": "VARIA",
}
# TODO com ressalva (a obs diz que a LLM às vezes entregou solução/código corrigido apesar do desenho)
TODO_RESSALVA = ["26", "31", "66"]

# ---------------------------------------------------------------- 5. forma de contato (dimensão extra)
CONTATO = {
    "CHAT": "Uso direto sob demanda (chat geral ou ferramenta com conversa/assistente no editor)",
    "BOT":  "Acionamento sem conversa livre (botões, dicas ou relatório automáticos na ferramenta)",
    "IND":  "Indireto: a LLM é usada pelo professor/equipe e o aluno recebe o artefato",
    "NI":   "Não descrito",
}
K = {a: "CHAT" for a in R}
K.update({a: "BOT" for a in ["17", "18", "22", "23", "31", "48", "54", "55"]})
K.update({a: "IND" for a in ["19", "29", "32", "42", "45", "49"]})
K.update({a: "NI" for a in ["08", "09", "37"]})

# ---------------------------------------------------------------- 6. origem da descrição do uso
# atividade/papel descritos a partir do uso observado ou relatado pelos alunos, não do desenho
ORIGEM_USO = ["05", "06", "13", "14", "21", "25", "35", "38", "39", "46", "50", "51", "57", "64", "67"]

# ---------------------------------------------------------------- utilidades
def load():
    arts = {}
    for p in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
        d = json.load(open(p, encoding="utf-8"))
        arts[d["artigo"]] = d["campos"]
    return arts

def fl(xs): return ", ".join(sorted(xs))
def pct(n, d=N_TOTAL): return f"{100*n/d:.1f}%"
def table(rows, header):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join(["---"] * len(header)) + "|")
    for r in rows: print("| " + " | ".join(str(x) for x in r) + " |")
    print()

def ativ(valor):
    v = valor.lower()
    if v.startswith("não informado"): return ["NI"]
    # "teste" como palavra inteira: evita "testes/avaliações" (32, questões geradas pela LLM)
    return [k for k, (lab, _) in ATIV.items() if (re.search(r"\bteste\b", v) if k == "TES" else lab in v)]

def main():
    arts = load()
    A = sorted(arts)
    assert len(A) == N_TOTAL and set(A) == set(P) == set(R) == set(K)
    at = {a: ativ(arts[a]["Atividade do aprendiz mediada"]["valor"]) for a in A}
    gs = {a: graus(arts[a]["Grau de restrição"]["valor"]) for a in A}
    gm = {a: grau_max(gs[a]) for a in A}
    # checagens de consistência entre codificação e campo
    for a in A:
        assert (P[a] == ["NI"]) == (arts[a]["Papel da LLM"]["estado"] == "NÃO INFORMADO"), a
        assert gs[a], a
    for k, (_, xs) in OUTRA.items():
        for a in xs: assert "OUT" in at[a], (k, a)
    sem_sub = [a for a in A if "OUT" in at[a] and not any(a in xs for _, xs in OUTRA.values())]
    assert not sem_sub, sem_sub

    # ------------------------------------------------ CSV
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["artigo", "campo", "valor_original", "categoria"])
        for a in A:
            c = arts[a]
            v = c["Atividade do aprendiz mediada"]["valor"]
            for k in at[a]:
                lab = "NÃO INFORMADO" if k == "NI" else ATIV[k][1]
                w.writerow([a, "Atividade do aprendiz mediada", v, lab])
            for k, (d, xs) in OUTRA.items():
                if a in xs: w.writerow([a, "Atividade do aprendiz mediada", v, "outra: " + d])
            v = c["Papel da LLM"]["valor"]
            for k in P[a]: w.writerow([a, "Papel da LLM", v, PAPEL[k]])
            v = c["Grau de restrição"]["valor"]
            for g in gs[a]: w.writerow([a, "Grau de restrição", v, g])
            w.writerow([a, "Grau de restrição", v, "grau mais restrito entre os braços com LLM: " + gm[a]])
            if a in BASELINE_LIVRE: w.writerow([a, "Grau de restrição", v, "braço de comparação com LLM livre (só na obs)"])
            o = c["Grau de restrição"].get("obs", "")
            w.writerow([a, "Grau de restrição (obs: o que restou ao aluno)", o, RESTOU[R[a]] + (" [ressalva: a LLM às vezes entregou código]" if a in TODO_RESSALVA else "")])
            w.writerow([a, "Forma de contato (dimensão extra)", v, CONTATO[K[a]]])
            if a in ORIGEM_USO:
                w.writerow([a, "Origem da descrição (dimensão extra)", "", "uso observado/relatado pelos alunos, não o desenho"])

    # ------------------------------------------------ cobertura
    print("## Cobertura\n")
    viab = {}
    for line in open(VIAB, encoding="utf-8"):
        m = re.match(r"\|\s*(\d\d)\s*\|(.*)\|\s*$", line)
        if m:
            cols = [x.strip() for x in m.group(2).split("|")]
            if len(cols) == 8 and cols[4] in "RPN": viab[m.group(1)] = cols[4]
    cv = Counter(viab[a] for a in A)
    table([[k, cv[k], pct(cv[k]), fl([a for a in A if viab[a] == k])] for k in "RPN"], ["Matriz QP5", "n", "% de N", "artigos"])

    print("Estado por campo (64)\n")
    rows = []
    for campo in ["Atividade do aprendiz mediada", "Papel da LLM", "Grau de restrição"]:
        e = Counter(arts[a][campo]["estado"] for a in A)
        rev = [a for a in A if "revisao" in arts[a][campo]]
        rev_ni = [a for a in rev if arts[a][campo]["estado"] == "NÃO INFORMADO"]
        ni = [a for a in A if arts[a][campo]["estado"] == "NÃO INFORMADO"]
        rows.append([campo, e.get("OK", 0), e.get("NÃO INFORMADO", 0), e.get("NÃO SE APLICA", 0), len(rev), len(rev_ni), fl(ni)])
    table(rows, ["Campo", "OK", "NÃO INFORMADO", "NÃO SE APLICA", "revisados à mão", "revisados → NI", "artigos NI"])

    ni_sets = {
        "atividade": {a for a in A if at[a] == ["NI"]},
        "papel": {a for a in A if P[a] == ["NI"]},
        "grau": {a for a in A if gs[a] == ["NÃO INFORMADO"]},
    }
    algum = set().union(*ni_sets.values())
    todos = set.intersection(*ni_sets.values())
    print(f"Algum dos três NI: {len(algum)} ({fl(algum)})")
    print(f"Os três NI: {len(todos)} ({fl(todos)})")
    dois = [a for a in A if sum(a in s for s in ni_sets.values()) >= 2]
    print(f"Dois ou mais NI: {len(dois)} ({fl(dois)})")
    nd = [a for a in A if R[a] == "ND"]
    print(f"'O que restou ao aluno' não descrito: {len(nd)} ({fl(nd)})")
    sem_desc = set(algum) | set(nd)
    print(f"Uso pouco descrito (algum NI ou restou=ND): {len(sem_desc)} ({fl(sem_desc)})")
    print(f"Descrição baseada no uso observado/relatado, não no desenho: {len(ORIGEM_USO)} ({fl(ORIGEM_USO)})\n")
    print("Viabilidade × NI:", {k: fl([a for a in A if viab[a] == k and a in algum]) for k in "RPN"}, "\n")

    # ------------------------------------------------ atividades
    print("## Atividades (múltipla)\n")
    ca = Counter(k for a in A for k in at[a])
    keys = list(ATIV) + ["NI"]
    rows = []
    for k in sorted(keys, key=lambda k: -ca[k]):
        lab = "NÃO INFORMADO" if k == "NI" else ATIV[k][1]
        rows.append([lab, ca[k], pct(ca[k]), fl([a for a in A if k in at[a]])])
    table(rows, ["Atividade", "n", "% de N", "artigos"])
    print("Soma:", sum(ca.values()))
    com = [a for a in A if at[a] != ["NI"]]
    nat = Counter(len(at[a]) for a in com)
    print(f"Nº de atividades por artigo (n={len(com)} com atividade): {dict(sorted(nat.items()))}; média {sum(len(at[a]) for a in com)/len(com):.1f}")
    uma = [a for a in com if len(at[a]) == 1]
    print("Só uma atividade:", {a: at[a] for a in uma})
    ciclo = [a for a in com if {"PL", "ESC", "DEP"} <= set(at[a])]
    print(f"Planejar + escrever + depurar: {len(ciclo)} ({fl(ciclo)})")
    so_esc = [a for a in com if "ESC" in at[a] and not ({"PL", "REF", "CP"} & set(at[a]))]
    print(f"Escrita sem planejamento/compreensão/reflexão: {len(so_esc)} ({fl(so_esc)})")
    sem_esc = [a for a in com if "ESC" not in at[a]]
    print(f"Sem escrita de código mediada: {len(sem_esc)} ({fl(sem_esc)})\n")
    print("Subcódigos de 'outra'\n")
    table([[d, len(xs), pct(len(xs)), fl(xs)] for d, xs in OUTRA.values()], ["Outra", "n", "% de N", "artigos"])

    # ------------------------------------------------ papel
    print("## Papel da LLM (múltipla)\n")
    cp = Counter(k for a in A for k in P[a])
    table([[PAPEL[k], cp[k], pct(cp[k]), fl([a for a in A if k in P[a]])] for k in sorted(PAPEL, key=lambda k: -cp[k])],
          ["Papel", "n", "% de N", "artigos"])
    print("Soma:", sum(cp.values()))
    npap = Counter(len(P[a]) for a in A if P[a] != ["NI"])
    print("Nº de papéis por artigo:", dict(sorted(npap.items())))
    sem_gera = [a for a in A if P[a] != ["NI"] and "GERA" not in P[a] and "ASSIST" not in P[a]]
    print(f"Papel descrito sem gerar código nem assistente geral: {len(sem_gera)} ({fl(sem_gera)})")
    andaime = [a for a in A if {"DICA", "SOCR"} & set(P[a])]
    print(f"Dica ou questionamento (andaime): {len(andaime)} ({fl(andaime)})")
    so_gera = [a for a in A if P[a] == ["GERA"]]
    print(f"Só gerar código: {fl(so_gera)}\n")

    # ------------------------------------------------ grau
    print("## Grau de restrição\n")
    cg = Counter(g for a in A for g in gs[a])
    table([[g, cg[g], pct(cg[g]), fl([a for a in A if g in gs[a]])] for g in GRAU], ["Grau (todos os braços)", "n", "% de N", "artigos"])
    print("Soma:", sum(cg.values()))
    multi = {a: gs[a] for a in A if len(gs[a]) > 1}
    print("Mais de um braço/fase com grau diferente:", multi)
    cm = Counter(gm[a] for a in A)
    table([[g, cm[g], pct(cm[g]), fl([a for a in A if gm[a] == g])] for g in GRAU], ["Grau mais restrito do artigo", "n", "% de N", "artigos"])
    print("Braço de comparação com LLM livre citado só na obs:", fl(BASELINE_LIVRE))
    livre_qualquer = [a for a in A if "livre" in gs[a] or a in BASELINE_LIVRE]
    print(f"Algum grupo com uso livre (valor ou obs): {len(livre_qualquer)} ({fl(livre_qualquer)})\n")

    # ------------------------------------------------ o que restou
    print("## O que restou ao aluno\n")
    cr = Counter(R[a] for a in A)
    table([[RESTOU[k], cr[k], pct(cr[k]), fl([a for a in A if R[a] == k])] for k in RESTOU], ["O que restou ao aluno", "n", "% de N", "artigos"])
    print("TODO com ressalva (LLM às vezes entregou código):", fl(TODO_RESSALVA))
    autor = [a for a in A if R[a] in ("TODO", "ESCDICA")]
    delega = [a for a in A if R[a] in ("REVISA", "SUPERV")]
    print(f"Aluno autor do código (TODO+ESCDICA): {len(autor)}; LLM autora (REVISA+SUPERV): {len(delega)}\n")

    # ------------------------------------------------ contato
    print("## Forma de contato\n")
    ck = Counter(K[a] for a in A)
    table([[CONTATO[k], ck[k], pct(ck[k]), fl([a for a in A if K[a] == k])] for k in CONTATO], ["Contato", "n", "% de N", "artigos"])

    # ------------------------------------------------ cruzamentos
    G3 = ["restrito", "orientado", "livre", "NÃO INFORMADO", "NÃO SE APLICA"]
    def nG(g): return sum(1 for a in A if gm[a] == g)
    print("## Grau × papel (grau mais restrito; papel múltiplo; célula = nº de artigos)\n")
    rows = []
    for k in PAPEL:
        rows.append([PAPEL[k].split(" (")[0]] + [sum(1 for a in A if gm[a] == g and k in P[a]) for g in G3] + [cp[k]])
    rows.append(["n de artigos no grau"] + [nG(g) for g in G3] + [N_TOTAL])
    table(rows, ["Papel"] + G3 + ["total"])
    for g in ["restrito", "orientado", "livre"]:
        aa = [a for a in A if gm[a] == g]
        print(f"  {g}: GERA em {fl([a for a in aa if 'GERA' in P[a]])}; DICA/SOCR em {fl([a for a in aa if {'DICA','SOCR'} & set(P[a])])}")
    print()

    print("## Grau × o que restou ao aluno\n")
    rows = [[RESTOU[k].split(";")[0].split(" (")[0]] + [sum(1 for a in A if gm[a] == g and R[a] == k) for g in G3] + [cr[k]] for k in RESTOU]
    rows.append(["n de artigos no grau"] + [nG(g) for g in G3] + [N_TOTAL])
    table(rows, ["O que restou"] + G3 + ["total"])
    for g in G3:
        print(f"  {g}: " + "; ".join(f"{k}={fl([a for a in A if gm[a]==g and R[a]==k])}" for k in RESTOU if any(gm[a]==g and R[a]==k for a in A)))
    print()

    print("## Atividade × grau (grau mais restrito; atividade múltipla)\n")
    rows = []
    for k in keys:
        lab = "NÃO INFORMADO" if k == "NI" else ATIV[k][1].split(" (")[0]
        r_ = [sum(1 for a in A if gm[a] == g and k in at[a]) for g in G3]
        rows.append([lab] + r_ + [ca[k]])
    rows.append(["n de artigos no grau"] + [nG(g) for g in G3] + [N_TOTAL])
    table(rows, ["Atividade"] + G3 + ["total"])
    for g in ["restrito", "orientado", "livre"]:
        aa = [a for a in A if gm[a] == g]
        print(f"  % com escrita de código mediada em {g}: {sum('ESC' in at[a] for a in aa)}/{len(aa)}; planejamento: {sum('PL' in at[a] for a in aa)}/{len(aa)}; reflexão: {sum('REF' in at[a] for a in aa)}/{len(aa)}")
    print()

    print("## Grau × forma de contato\n")
    rows = [[CONTATO[k].split(" (")[0]] + [sum(1 for a in A if gm[a] == g and K[a] == k) for g in G3] + [ck[k]] for k in CONTATO]
    table(rows, ["Contato"] + G3 + ["total"])

    print("## Grau × direção do resultado (QP4) — estudos com medida sem LLM (natureza (a) na QP4)\n")
    comA = [a for a in A if a in C4 and "A" in C4[a][5]]
    rows = []
    for g in G3:
        aa = [a for a in comA if gm[a] == g]
        cnt = Counter(C4[a][5]["A"] for a in aa)
        if aa: rows.append([g, len(aa)] + [cnt.get(d, 0) for d in DIR] + [fl(aa)])
    table(rows, ["Grau", "n"] + [DIR[d] for d in DIR] + ["artigos"])
    for a in comA:
        print(f"  {a}: grau={gs[a]} restou={R[a]} papel={P[a]} dir(a)={DIR[C4[a][5]['A']]} comp={C4[a][1]} N={C4[a][10]} | campo sem LLM: {arts[a]['Desempenho medido sem LLM']['valor'][:90]}")
    print()
    print("Mesmo cruzamento, por 'o que restou ao aluno'\n")
    rows = []
    for k in RESTOU:
        aa = [a for a in comA if R[a] == k]
        cnt = Counter(C4[a][5]["A"] for a in aa)
        if aa: rows.append([k, len(aa)] + [cnt.get(d, 0) for d in DIR] + [fl(aa)])
    table(rows, ["Restou", "n"] + [DIR[d] for d in DIR] + ["artigos"])

    print("## Grau × direção geral da aprendizagem (QP4, 55 com avaliação; contagem de votos, inclui medidas com LLM e autorrelato)\n")
    rows = []
    for g in G3:
        aa = [a for a in A if a in C4 and gm[a] == g]
        cnt = Counter(C4[a][4] for a in aa)
        if aa: rows.append([g, len(aa)] + [cnt.get(d, 0) for d in DIR] + [fl([a for a in aa if C4[a][4] in ('NEG','SEMDIF','MISTO')])])
    table(rows, ["Grau", "n"] + [DIR[d] for d in DIR] + ["não positivos"])

    print("## Comparações internas de grau (mesmo estudo, braços com graus diferentes)\n")
    for a in sorted(set(multi) | set(BASELINE_LIVRE) | set(BASELINE_SUBST)):
        d = C4.get(a)
        extra = ' + baseline livre' if a in BASELINE_LIVRE else (' + baseline com solução direta' if a in BASELINE_SUBST else '')
        print(f"  {a}: graus={gs[a]}{extra}; direção QP4={DIR[d[4]] if d else '-'}; natureza={d[5] if d else '-'}; comp={d[1] if d else '-'}")
    print()
    rv = [a for a in RESTRITO_VAZA if gm[a] == "restrito"]
    assert rv == RESTRITO_VAZA
    print(f"'Restrito' em que a LLM entrega ou pode entregar código: {len(rv)}/{nG('restrito')} ({fl(rv)})")
    ind_r = [a for a in A if K[a] == "IND" and gm[a] == "restrito"]
    print(f"LLM não usada pelo aluno (contato indireto) mas grau 'restrito': {fl(ind_r)}; com NÃO SE APLICA: {fl([a for a in A if gm[a]=='NÃO SE APLICA'])}; com NI: {fl([a for a in A if K[a]=='IND' and gm[a]=='NÃO INFORMADO'])}")
    print()

    print("## Tipo de estudo × uso não descrito\n")
    tipos = {a: qp4.tipo_norm(arts[a]["Tipo de estudo"]["valor"]) for a in A}
    rows = []
    for t, n in Counter(tipos.values()).most_common():
        aa = [a for a in A if tipos[a] == t]
        nd_ = [a for a in aa if a in sem_desc]
        rows.append([t, n, len(nd_), fl(nd_)])
    table(rows, ["Tipo de estudo", "n", "uso pouco descrito", "artigos"])
    print("Origem no uso relatado × grau:", Counter(gm[a] for a in ORIGEM_USO), "\n")
    print("## Tipo de estudo × grau (grau mais restrito)\n")
    rows = []
    for t, n in Counter(tipos.values()).most_common():
        rows.append([t, n] + [sum(1 for a in A if tipos[a] == t and gm[a] == g) for g in G3])
    table(rows, ["Tipo de estudo", "n"] + G3)

if __name__ == "__main__":
    main()
