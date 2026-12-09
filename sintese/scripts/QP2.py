# -*- coding: utf-8 -*-
"""QP2 — Quais tarefas pedagógicas são apoiadas por LLMs e em quais níveis de ensino?

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(feita lendo todos os valores de `Tarefa pedagógica`, `Nível de ensino` e
`Disciplina ou contexto`, mais `obs`), grava sintese/QP2-codificacao.csv
e imprime todas as tabelas usadas em QP2-sintese.md.

Uso (na raiz do projeto):  python sintese/scripts/QP2.py
"""
import csv, glob, json, os, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
OUT_CSV = os.path.join(ROOT, "sintese", "QP2-codificacao.csv")

# ---------------------------------------------------------------- categorias
TAREFAS = {
    "TUT": "Tutoria e perguntas e respostas (dúvidas, conceitos, sintaxe, par virtual, diálogo guiado/socrático)",
    "EXP": "Explicação de código (pronto, gerado pela LLM ou do aluno)",
    "DEP": "Apoio à depuração (localizar/corrigir erros, explicar mensagens de erro)",
    "FBK": "Feedback sobre o código do aluno (avaliação formativa do código submetido, relatórios de erros, revisão)",
    "DIC": "Dicas e andaime para resolver o problema (hints graduais, decomposição, planejamento, andaime metacognitivo)",
    "GEN": "Geração ou melhoria de código (solução, exemplos, completação, código corrigido, refatoração/otimização)",
    "EXE": "Geração de exercícios, questões e materiais didáticos",
    "AVA": "Apoio à avaliação somativa (provas/testes gerados, avaliação do código para aprovação)",
    "ASSIST": "Assistente geral de uso aberto (LLM disponível para o aluno fazer as tarefas da disciplina, sem função pedagógica específica)",
    "OUT": "Outras (agente ensinável, simulação de equipe, ensino de prompts, tradução de enunciado, materiais de apoio, relatórios ao professor)",
    "NI": "NÃO INFORMADO",
}
MODOS = {
    "D": "Aluno usa direto uma LLM de uso geral (ChatGPT, Copilot, Gemini... na interface pronta)",
    "F": "Aluno interage com ferramenta/sistema construído pelos autores sobre uma LLM",
    "S": "Saída da LLM entregue ao aluno sem conversa (feedback, dicas ou questões geradas automática ou previamente)",
    "P": "Professor/pesquisador usa a LLM para produzir material ou avaliação; aluno não interage",
    "NI": "NÃO INFORMADO (ferramenta ou forma de uso não descrita)",
}
TIPOS = {
    "INT": "Programação introdutória (CS1, fundamentos, iniciantes declarados)",
    "POO": "Orientação a objetos / segunda disciplina de programação",
    "ALG": "Algoritmos e estruturas de dados (inclui problemas estilo LeetCode)",
    "ES": "Engenharia de software (SDLC, refatoração, métodos formais)",
    "DADOS": "Ciência de dados, análise de dados, big data, ML",
    "APL": "Programação aplicada a outra área (robótica, IoT, web, engenharia, pesquisa operacional/criptografia)",
    "BLOCOS": "Programação visual em blocos (Scratch)",
    "PG": "Disciplina de programação sem tipo especificado",
}

# codificação: artigo -> (tarefas, modo, tipos de disciplina, linguagem, N, duração(faixa), país, avulsa?)
# avulsa = intervenção fora de disciplina regular (sessão de laboratório/estudo de usuário)
C = {
 "01": (["TUT","DEP","EXP"], "NI", ["PG"], "C", 80, "5–8 sem", "China", False),
 "02": (["TUT","GEN"], "NI", ["INT"], "Python", 60, "≤4 sem", "NI", False),
 "03": (["TUT","DIC","FBK"], "F", ["BLOCOS"], "Scratch", 74, "5–8 sem", "China", False),
 "04": (["DEP","TUT","DIC","FBK"], "F", ["APL"], "NI", 202, "9–16 sem", "China", False),
 "05": (["ASSIST","GEN","DEP","EXP","TUT","FBK"], "D", ["INT"], "Python", 158, "9–16 sem", "NI", False),
 "06": (["ASSIST","GEN","DEP","DIC","TUT"], "D", ["PG"], "Python", 64, "sessão única", "Austrália", False),
 "07": (["ASSIST","TUT","DEP"], "D", ["INT"], "Java", 124, "5–8 sem", "Nigéria", True),
 "08": (["NI"], "NI", ["POO"], "Java", 57, "NI", "Sri Lanka", False),
 "09": (["NI"], "NI", ["INT"], "NI", 53, "9–16 sem", "Reino Unido", False),
 "12": (["TUT"], "D", ["INT"], "NI", 160, "NI", "Brasil", False),
 "13": (["ASSIST"], "D", ["INT"], "C", 27, "NI", "NI", False),
 "14": (["ASSIST","GEN","EXP","TUT","DEP","DIC"], "D", ["POO"], "C++/C#", 65, "9–16 sem", "Bulgária", False),
 "15": (["DEP","TUT","OUT"], "D", ["INT"], "Java", 83, "5–8 sem", "Hong Kong", False),
 "16": (["ASSIST","TUT","GEN"], "D", ["DADOS"], "R", 343, "≤4 sem", "Coreia do Sul", False),
 "17": (["GEN","EXE","FBK","DIC"], "F", ["INT"], "Python", 18, "sessão única", "NI", True),
 "18": (["FBK","DIC"], "S", ["PG"], "Python", 49, "5–8 sem", "Taiwan", False),
 "19": (["FBK","GEN"], "S", ["APL"], "MATLAB", 55, "5–8 sem", "China", False),
 "20": (["DIC","GEN","TUT","DEP"], "D", ["APL"], "HTML/CSS", 61, "5–8 sem", "Líbia", False),
 "21": (["ASSIST","GEN","TUT"], "D", ["POO"], "C++", 182, "9–16 sem", "Eslovênia", False),
 "22": (["FBK","DIC"], "F", ["ALG"], "NI", 24, "sessão única", "NI", True),
 "23": (["EXE","FBK","DEP","GEN"], "F", ["PG"], "NI", 100, "5–8 sem", "NI", False),
 "24": (["OUT","DIC","FBK","TUT"], "F", ["ES"], "Python", 20, "sessão única", "NI", True),
 "25": (["ASSIST","EXP","DEP","TUT","DIC","GEN"], "D", ["POO"], "Java", 231, "9–16 sem", "Estônia", False),
 "26": (["DEP","EXP","FBK","TUT"], "F", ["INT"], "Python", 71, "9–16 sem", "China", False),
 "27": (["ASSIST","GEN","EXP","OUT"], "D", ["DADOS"], "Python", 157, "sessão única", "Índia", True),
 "28": (["DIC","FBK","TUT","EXE"], "F", ["INT"], "Python", 18, "NI", "Grécia", False),
 "29": (["DIC","GEN","TUT"], "S", ["INT"], "Python", 71, "9–16 sem", "NI", False),
 "31": (["FBK","GEN","OUT"], "S", ["PG"], "NI", 87, "≤4 sem", "Tailândia", False),
 "32": (["EXE","AVA"], "P", ["PG"], "Java", 140, "NI", "NI", False),
 "33": (["EXP","ASSIST"], "D", ["DADOS"], "Python", 31, "sessão única", "Espanha", False),
 "34": (["ASSIST","TUT","GEN","DIC","DEP"], "D", ["INT"], "Java", 60, "≤4 sem", "México", False),
 "35": (["ASSIST","GEN","EXP","TUT","DEP"], "D", ["ALG"], "NI", 24, "sessão única", "NI", True),
 "36": (["TUT","DIC","EXP","DEP"], "F", ["PG"], "NI", 36, "5–8 sem", "China", False),
 "37": (["ASSIST","TUT","OUT"], "NI", ["POO"], "C#", 30, "≤4 sem", "Tailândia", False),
 "38": (["ASSIST","GEN","DEP","EXP","DIC","TUT"], "D", ["INT"], "Java", 86, "NI", "Canadá", False),
 "39": (["ASSIST","GEN","OUT"], "D", ["DADOS","PG"], "Python", 412, ">1 semestre", "China", False),
 "40": (["EXE","TUT","AVA"], "F", ["INT"], "NI", 366, "9–16 sem", "Taiwan", False),
 "41": (["TUT","DIC","DEP","GEN"], "F", ["ALG"], "Python", 19, "sessão única", "NI", True),
 "42": (["EXE"], "P", ["INT"], "Java", 147, "9–16 sem", "México", False),
 "43": (["TUT","DIC","DEP"], "F", ["INT"], "Python", 111, "5–8 sem", "China", False),
 "44": (["TUT","EXE","OUT"], "D", ["BLOCOS"], "Scratch", 20, "≤4 sem", "Macau", False),
 "45": (["FBK","DEP"], "S", ["PG"], "C/C++", 94, "5–8 sem", "Taiwan", False),
 "46": (["TUT","DIC","FBK","OUT","ASSIST"], "F", ["INT"], "Python", 80, "9–16 sem", "Hong Kong", False),
 "47": (["DIC","FBK","DEP"], "D", ["ES"], "Java", 27, "NI", "EUA", False),
 "48": (["EXE","FBK"], "S", ["INT"], "C", 68, "5–8 sem", "Taiwan", False),
 "49": (["AVA","ASSIST"], "P", ["APL"], "Java", 211, ">1 semestre", "Israel; Alemanha", False),
 "50": (["ASSIST","DIC","TUT","FBK","DEP"], "D", ["PG"], "C++", 37, "sessão única", "China", True),
 "51": (["DEP","TUT","GEN","EXP"], "F", ["INT","DADOS"], "Python", 127, "≤4 sem", "Japão", False),
 "52": (["OUT"], "F", ["ALG"], "C++", 41, "sessão única", "China", True),
 "53": (["ASSIST","GEN","EXP","DEP"], "D", ["INT"], "MATLAB", 148, "9–16 sem", "Malásia", False),
 "54": (["FBK","DIC"], "S", ["APL"], "Python", 79, "9–16 sem", "Taiwan", False),
 "55": (["TUT","DIC","DEP","GEN","FBK"], "F", ["INT"], "Python", 120, "9–16 sem", "NI", False),
 "56": (["DIC","GEN","EXP","OUT"], "F", ["BLOCOS"], "Scratch", 24, "≤4 sem", "China", False),
 "57": (["ASSIST","GEN","FBK","TUT"], "D", ["INT"], "C#", 166, "9–16 sem", "Alemanha", False),
 "58": (["TUT"], "F", ["ES"], "NI", 24, "sessão única", "EUA", True),
 "59": (["ASSIST"], "D", ["INT","DADOS"], "Python", 140, "9–16 sem", "Coreia do Sul", False),
 "60": (["GEN","FBK"], "D", ["ES"], "Java", 23, "5–8 sem", "Brasil", False),
 "61": (["ASSIST","TUT","DEP","FBK"], "D", ["PG"], "C++", 153, "≤4 sem", "Taiwan", False),
 "62": (["FBK","TUT","DEP"], "F", ["INT"], "Python", 215, "5–8 sem", "Coreia do Sul", False),
 "63": (["ASSIST","DEP","GEN","TUT"], "NI", ["PG"], "Python", 70, "≤4 sem", "China", False),
 "64": (["ASSIST","TUT","GEN","DEP"], "D", ["INT"], "NI", 68, "sem intervenção", "Brasil", False),
 "65": (["ASSIST","GEN"], "D", ["POO"], "Java", 20, "sessão única", "NI", True),
 "66": (["DEP","FBK","EXP","TUT","GEN"], "F", ["PG"], "NI", 60, "≤4 sem", "NI", False),
 "67": (["ASSIST","EXP","TUT","DEP","DIC"], "D", ["PG"], "C#/VB.NET", 26, "5–8 sem", "Omã", False),
}

# nível normalizado (valor original vem do JSON)
NIV_MAP = {
    "Ensino Fundamental – anos iniciais": "Fund. anos iniciais",
    "Ensino Fundamental – anos finais": "Fund. anos finais",
    "Ensino Médio": "Ensino médio",
    "Educação Superior – graduação": "Graduação",
    "Educação Superior – pós-graduação": "Pós-graduação",
    "Outro / formação livre": "Outro (pré-universitário)",
    "NÃO INFORMADO": "NÃO INFORMADO",
}
NIV_ORDER = list(NIV_MAP.values())

def grupo_nivel(niveis, art):
    if any(n in ("Fund. anos iniciais", "Fund. anos finais", "Ensino médio") for n in niveis) or art == "50":
        return "Educação básica"
    if any(n in ("Graduação", "Pós-graduação") for n in niveis):
        return "Educação superior"
    if "Outro (pré-universitário)" in niveis:
        return "Outro"
    return "NÃO INFORMADO"
GRUPOS = ["Educação básica", "Educação superior", "Outro", "NÃO INFORMADO"]

def faixa_n(n):
    if n is None: return "NI"
    if n <= 30: return "≤30"
    if n <= 60: return "31–60"
    if n <= 100: return "61–100"
    if n <= 200: return "101–200"
    return ">200"
FAIXAS_N = ["≤30", "31–60", "61–100", "101–200", ">200"]
FAIXAS_D = ["sessão única", "≤4 sem", "5–8 sem", "9–16 sem", ">1 semestre", "sem intervenção", "NI"]

# ---------------------------------------------------------------- leitura
docs = {}
for f in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
    d = json.load(open(f, encoding="utf-8"))
    docs[d["artigo"]] = d["campos"]
assert len(docs) == 64 and set(docs) == set(C), (len(docs), set(docs) ^ set(C))
N = len(docs)
for a, (t, *_r) in C.items():
    for x in t: assert x in TAREFAS, (a, x)

niveis = {}
for a, c in docs.items():
    v = c["Nível de ensino"]["valor"]
    niveis[a] = [NIV_MAP[p.strip()] for p in v.split(";")]

# ---------------------------------------------------------------- CSV
rows = []
for a in sorted(C):
    c = docs[a]
    tar, modo, tipos, ling, n, dur, pais, avulsa = C[a]
    vt = c["Tarefa pedagógica"]["valor"]
    for x in tar: rows.append([a, "Tarefa pedagógica", vt, f"{x} — {TAREFAS[x]}"])
    rows.append([a, "Tarefa pedagógica [modo de uso]", vt, f"{modo} — {MODOS[modo]}"])
    vn = c["Nível de ensino"]["valor"]
    for x in niveis[a]: rows.append([a, "Nível de ensino", vn, x])
    rows.append([a, "Nível de ensino [grupo]", vn, grupo_nivel(niveis[a], a)])
    vc = c["Disciplina ou contexto"]["valor"]
    for x in tipos: rows.append([a, "Disciplina ou contexto [tipo]", vc, f"{x} — {TIPOS[x]}"])
    rows.append([a, "Disciplina ou contexto [fora de disciplina regular]", vc, "Sim" if avulsa else "Não"])
    rows.append([a, "Disciplina ou contexto [linguagem]", vc, ling if ling != "NI" else "NÃO INFORMADO"])
    rows.append([a, "Disciplina ou contexto [N]", vc, f"{n} ({faixa_n(n)})"])
    rows.append([a, "Disciplina ou contexto [duração]", vc, dur if dur != "NI" else "NÃO INFORMADO"])
    rows.append([a, "Disciplina ou contexto [país]", vc, pais if pais != "NI" else "NÃO INFORMADO"])
os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
with open(OUT_CSV, "w", encoding="utf-8-sig", newline="") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["artigo", "campo", "valor_original", "categoria"])
    w.writerows(rows)

# ---------------------------------------------------------------- tabelas
def pct(k, d=N): return f"{100*k/d:.1f}%"
def tabela(titulo, cont, ordem=None, desc=None, denom=N):
    print(f"\n### {titulo}\n")
    print("| Categoria | n | % de N | Artigos |\n|---|---:|---:|---|")
    keys = ordem or sorted(cont, key=lambda k: -len(cont[k]))
    for k in keys:
        arts = sorted(cont.get(k, []))
        lab = f"{k} — {desc[k]}" if desc else k
        print(f"| {lab} | {len(arts)} | {pct(len(arts), denom)} | {', '.join(arts)} |")

estados = Counter(docs[a][f]["estado"] for a in docs for f in ["Tarefa pedagógica"])
print("# Saída do script QP2\n")
print("N =", N)
for f in ["Tarefa pedagógica", "Nível de ensino", "Disciplina ou contexto"]:
    e = Counter(docs[a][f]["estado"] for a in docs)
    rev = sorted(a for a in docs if "revisao" in docs[a][f])
    print(f"- {f}: estados {dict(e)}; com bloco revisao: {rev}")

# tarefas
tar = defaultdict(set)
for a, v in C.items():
    for x in v[0]: tar[x].add(a)
tabela("Tarefas (múltipla; soma > 64)", tar, desc=TAREFAS)
ncat = Counter(len([x for x in v[0] if x != "NI"]) for v in C.values())
print("\nNº de categorias de tarefa por artigo:", dict(sorted(ncat.items())))
print("Média de categorias por artigo (sem NI):", round(sum(len([x for x in v[0] if x!='NI']) for v in C.values())/N, 2))
sem_assist = {k: s - tar["ASSIST"] for k, s in tar.items()}
print("\nTarefas entre artigos SEM a categoria ASSIST (n=%d):" % (N - len(tar["ASSIST"])))
for k in sorted(sem_assist, key=lambda k: -len(sem_assist[k])): print(f"  {k}: {len(sem_assist[k])}")

# modo
modo = defaultdict(set)
for a, v in C.items(): modo[v[1]].add(a)
tabela("Modo de uso da LLM", modo, ordem=list(MODOS), desc=MODOS)

# tarefas x modo
print("\n### Tarefa × modo de uso (n de artigos)\n")
print("| Tarefa | " + " | ".join(MODOS) + " |\n|---|" + "---:|" * len(MODOS))
for k in TAREFAS:
    print(f"| {k} | " + " | ".join(str(len(tar[k] & modo[m])) for m in MODOS) + " |")

# níveis
niv = defaultdict(set)
for a, ls in niveis.items():
    for x in ls: niv[x].add(a)
tabela("Nível de ensino (múltipla; 5 artigos com graduação + pós)", niv, ordem=NIV_ORDER)
grp = defaultdict(set)
for a in docs: grp[grupo_nivel(niveis[a], a)].add(a)
tabela("Nível agrupado (exclusivo; 50 = 'middle school' indeterminado entra em básica)", grp, ordem=GRUPOS)
multi = sorted(a for a in niveis if len(niveis[a]) > 1)
print("\nArtigos com mais de um nível:", multi)

# tarefa x nível (matriz)
cols = ["Fund. anos iniciais", "Fund. anos finais", "Ensino médio", "Graduação", "Pós-graduação", "Outro (pré-universitário)", "NÃO INFORMADO"]
print("\n### Tarefa × nível (n de artigos; artigo conta em cada nível e tarefa)\n")
print("| Tarefa | " + " | ".join(cols) + " | Básica (agrup.) | Superior (agrup.) |\n|---|" + "---:|" * (len(cols) + 2))
for k in TAREFAS:
    cells = [len(tar[k] & niv[c]) for c in cols]
    print(f"| {k} | " + " | ".join(map(str, cells)) + f" | {len(tar[k] & grp['Educação básica'])} | {len(tar[k] & grp['Educação superior'])} |")
print("| total de artigos | " + " | ".join(str(len(niv[c])) for c in cols) + f" | {len(grp['Educação básica'])} | {len(grp['Educação superior'])} |")
print("\nTarefas na educação básica (artigos):")
for k in TAREFAS:
    s = sorted(tar[k] & grp["Educação básica"])
    if s: print(f"  {k}: {s}")

# modo x grupo
print("\n### Modo de uso × nível agrupado\n")
print("| Modo | " + " | ".join(GRUPOS) + " |\n|---|" + "---:|" * len(GRUPOS))
for m in MODOS:
    print(f"| {m} | " + " | ".join(str(len(modo[m] & grp[g])) for g in GRUPOS) + " |")

# tipos de disciplina
tip = defaultdict(set)
for a, v in C.items():
    for x in v[2]: tip[x].add(a)
tabela("Tipo de disciplina (múltipla; 39, 51, 59 em dois tipos)", tip, desc=TIPOS)
avul = sorted(a for a, v in C.items() if v[7])
print(f"\nFora de disciplina regular (sessão/estudo de usuário): {len(avul)} {avul}")

print("\n### Tipo de disciplina × tarefa (n)\n")
tk = list(TIPOS)
print("| Tarefa | " + " | ".join(tk) + " |\n|---|" + "---:|" * len(tk))
for k in TAREFAS:
    print(f"| {k} | " + " | ".join(str(len(tar[k] & tip[t])) for t in tk) + " |")
print("| total | " + " | ".join(str(len(tip[t])) for t in tk) + " |")

print("\n### Tipo de disciplina × nível agrupado\n")
print("| Tipo | " + " | ".join(GRUPOS) + " |\n|---|" + "---:|" * len(GRUPOS))
for t in tk:
    print(f"| {t} | " + " | ".join(str(len(tip[t] & grp[g])) for g in GRUPOS) + " |")

# linguagem
lg = defaultdict(set)
for a, v in C.items():
    for x in v[3].split("/"):
        x = {"C#": "C#", "VB.NET": "VB.NET", "CSS": "HTML/CSS", "HTML": "HTML/CSS"}.get(x, x)
        lg["NÃO INFORMADO" if x == "NI" else x].add(a)
tabela("Linguagem (múltipla em 14, 45, 67)", lg)

# N
ns = {a: v[4] for a, v in C.items()}
fn = defaultdict(set)
for a, n in ns.items(): fn[faixa_n(n)].add(a)
tabela("Tamanho de amostra (faixas)", fn, ordem=FAIXAS_N)
vals = sorted(ns.values())
med = (vals[31] + vals[32]) / 2
print(f"\nN: mínimo {vals[0]}, mediana {med}, máximo {vals[-1]}")

print("\n### Faixa de N × nível agrupado\n")
print("| Faixa | " + " | ".join(GRUPOS) + " |\n|---|" + "---:|" * len(GRUPOS))
for f in FAIXAS_N:
    print(f"| {f} | " + " | ".join(str(len(fn[f] & grp[g])) for g in GRUPOS) + " |")
for g in GRUPOS:
    v = sorted(ns[a] for a in grp[g])
    if v:
        m = v[len(v)//2] if len(v) % 2 else (v[len(v)//2 - 1] + v[len(v)//2]) / 2
        print(f"  mediana de N em {g}: {m} (n={len(v)})")

# duração
du = defaultdict(set)
for a, v in C.items(): du[v[5]].add(a)
tabela("Duração da intervenção (faixas)", du, ordem=FAIXAS_D)
print("\n### Duração × nível agrupado\n")
print("| Duração | " + " | ".join(GRUPOS) + " |\n|---|" + "---:|" * len(GRUPOS))
for f in FAIXAS_D:
    print(f"| {f} | " + " | ".join(str(len(du[f] & grp[g])) for g in GRUPOS) + " |")
print(f"\nSessão única entre os 'fora de disciplina': {len(du['sessão única'] & set(avul))} de {len(avul)}")

# país
pa = defaultdict(set)
for a, v in C.items():
    for x in v[6].split("; "): pa["NÃO INFORMADO" if x == "NI" else x].add(a)
tabela("País (do valor ou de obs; múltiplo em 49)", pa)
gc = pa["China"] | pa["Taiwan"] | pa["Hong Kong"] | pa["Macau"]
print(f"\nChina + Taiwan + Hong Kong + Macau: {len(gc)} {sorted(gc)}")
print("País × nível agrupado (básica):", {p: sorted(s & grp['Educação básica']) for p, s in pa.items() if s & grp['Educação básica']})

# ano x grupo
print("\n### Ano × nível agrupado\n")
anos = sorted({docs[a]['Ano']['valor'] for a in docs})
print("| Ano | " + " | ".join(GRUPOS) + " | total |\n|---|" + "---:|" * (len(GRUPOS) + 1))
for y in anos:
    s = {a for a in docs if docs[a]['Ano']['valor'] == y}
    print(f"| {y} | " + " | ".join(str(len(s & grp[g])) for g in GRUPOS) + f" | {len(s)} |")

# tipo de estudo e impacto por grupo (contexto)
print("\n### Tipo de estudo × nível agrupado\n")
te = defaultdict(set)
for a in docs: te[docs[a]['Tipo de estudo']['valor']].add(a)
print("| Tipo de estudo | " + " | ".join(GRUPOS) + " |\n|---|" + "---:|" * len(GRUPOS))
for t in sorted(te, key=lambda t: -len(te[t])):
    print(f"| {t} | " + " | ".join(str(len(te[t] & grp[g])) for g in GRUPOS) + " |")

print("\n### Grau de restrição (valor bruto) × nível agrupado\n")
gr = defaultdict(set)
for a in docs:
    v = docs[a]['Grau de restrição']['valor'].lower()
    k = "NÃO INFORMADO" if "não informado" in v else ("NÃO SE APLICA" if "não se aplica" in v else
        ("misto (livre/orientado/restrito por grupo ou sessão)" if ";" in v else v.split(" ")[0]))
    gr[k].add(a)
print("| Grau | " + " | ".join(GRUPOS) + " | total |\n|---|" + "---:|" * (len(GRUPOS) + 1))
for k in sorted(gr, key=lambda k: -len(gr[k])):
    print(f"| {k} | " + " | ".join(str(len(gr[k] & grp[g])) for g in GRUPOS) + f" | {len(gr[k])} |")

print("\nCSV gravado em", OUT_CSV, "com", len(rows), "linhas")
