# -*- coding: utf-8 -*-
"""QP8 — Fatores do estudante.

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(feita lendo `Fatores do estudante analisados` e `Efeito diferencial reportado`, com
`obs` e blocos `revisao`), grava sintese/QP8-codificacao.csv e imprime as
tabelas usadas em QP8-sintese.md.

A natureza da medida de desempenho (com/sem LLM) vem da codificação de QP4.py
(dicionário C), importada sem rodar o main.

Uso (na raiz do projeto):  python sintese/scripts/QP8.py
"""
import csv, glob, importlib.util, json, os, re, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
VIAB = os.path.join(ROOT, "viabilidade", "_resumo-final.md")
OUT_CSV = os.path.join(ROOT, "sintese", "QP8-codificacao.csv")
N_TOTAL = 64
F1, F2 = "Fatores do estudante analisados", "Efeito diferencial reportado"

spec = importlib.util.spec_from_file_location("qp4", os.path.join(HERE, "QP4.py"))
qp4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(qp4)
C4, NAT = qp4.C, qp4.NAT

# ---------------------------------------------------------------- 1. fatores
FATOR = {
    "CONH":   "Conhecimento/proficiência prévia (pré-teste, nível declarado ou inferido)",
    "DESEMP": "Desempenho acadêmico anterior (GPA, notas)",
    "LEIT":   "Leitura e escrita / compreensão de texto",
    "MAT":    "Matemática",
    "EXPIA":  "Experiência prévia com IA/LLM",
    "GEN":    "Gênero",
    "IDADE":  "Idade",
    "MOT":    "Motivação, interesse, autoeficácia, engajamento (afetivos)",
    "ESTILO": "Estilo de aprendizagem",
    "OUTRO":  "Outros (ano/nível, curso, formação no ensino médio, região, linguagem preferida, experiência com simulação)",
}
# uso do fator: SEG = segmenta, compara grupos, correlaciona ou modera (testa interação);
#               COV = só covariável de controle (conta como analisado pela regra de categorias.md)
#               PAR = só pareamento/equivalência (pela regra deveria ser "Nenhum"; ver Pontos a conferir)
#               INTERP = citado como fator pelos autores, sem medida
# F[a] = [(fator, uso, nota)]
F = {
 "03": [("CONH", "COV", "pensamento computacional (CTt, Bebras)")],
 "04": [("CONH", "SEG", "proficiência em programação"), ("OUTRO", "SEG", "experiência com ferramentas de simulação")],
 "05": [("CONH", "SEG", "teste de 15 questões na semana 1")],
 "06": [("MOT", "SEG", "interesse e atitude"), ("MAT", "SEG", "nota de matemática")],
 "07": [("CONH", "COV", "HOTS e lógica de programação (pré-teste)")],
 "08": [("GEN", "SEG", ""), ("IDADE", "SEG", ""), ("OUTRO", "SEG", "nível acadêmico, stream do ensino médio, distrito, linguagem preferida")],
 "09": [("CONH", "SEG", "autoavaliação final (Post-SA), não prévia")],
 "15": [("CONH", "COV+INT", "pré-teste"), ("MOT", "COV+INT", "motivação, autoeficácia, engajamento")],
 "18": [("CONH", "COV", "HOTS (pré-teste)")],
 "19": [("CONH", "PAR", "pré-teste usado para parear grupos")],
 "29": [("CONH", "SEG", "pré-teste, divisão pela mediana")],
 "33": [("CONH", "SEG", "formação prévia (entry × in-depth)")],
 "35": [("CONH", "SEG", "iniciante × intermediário (desenho 2×2)"), ("EXPIA", "INTERP", "momento da exposição à GenAI, sem medida")],
 "37": [("DESEMP", "SEG", "GPA")],
 "38": [("CONH", "SEG", "proficiência em ler e escrever código (notas somativas)"), ("OUTRO", "SEG", "ano no curso; curso/programa")],
 "41": [("CONH", "SEG", "novatos × avançados em EDA")],
 "48": [("CONH", "SEG", "pré-teste como moderador (Johnson–Neyman)")],
 "50": [("ESTILO", "SEG", "Felder-Silverman ativo/reflexivo"), ("DESEMP", "PAR", "nota do último exame, só equivalência")],
 "51": [("CONH", "SEG", "inferida por curso/ano, não medida")],
 "52": [("CONH", "COV", "pré-teste")],
 "54": [("CONH", "COV", "proficiência; HOTS"), ("MOT", "COV", "autoeficácia (pré-teste)")],
 "57": [("CONH", "SEG", "experiência prévia em 4 níveis")],
 "59": [("CONH", "SEG", "iniciantes × intermediários")],
 "62": [("MOT", "SEG", "motivação autônoma e controlada (grupos alto/moderado/baixo)"), ("CONH", "COV", "habilidade de programação (pré-teste)")],
 "63": [("MOT", "COV", "engajamento (pré-teste SEI)")],
 "64": [("CONH", "SEG", "experiência autoclassificada")],
}
USO = {"SEG": "segmenta/compara/modera", "COV+INT": "covariável com teste de interação",
       "COV": "só covariável", "PAR": "só pareamento/equivalência", "INTERP": "citado sem medida"}

# ---------------------------------------------------------------- 2. "Nenhum": o que o artigo fez com as características
NENHUM = {
    "EQUIL": "Coletadas e usadas só para equilibrar grupos ou checar linha de base",
    "INCL":  "Usadas só como critério de inclusão/recrutamento (amostra homogênea)",
    "DESC":  "Coletadas só para descrever a amostra",
    "COVNC": "Usadas como covariável, mas registradas como 'Nenhum' (contradiz a regra)",
    "NADA":  "Nenhuma característica prévia coletada ou mencionada na análise",
}
NH = {
 "01": "COVNC", "02": "INCL", "12": "EQUIL", "13": "EQUIL", "14": "NADA", "16": "EQUIL", "17": "INCL",
 "20": "COVNC", "21": "EQUIL", "22": "INCL", "23": "INCL", "24": "DESC", "25": "DESC", "26": "DESC",
 "27": "EQUIL", "28": "EQUIL", "31": "EQUIL", "32": "NADA", "34": "NADA", "36": "DESC", "39": "NADA",
 "40": "NADA", "42": "EQUIL", "43": "EQUIL", "44": "DESC", "45": "NADA", "46": "EQUIL", "47": "DESC",
 "49": "DESC", "53": "DESC", "55": "INCL", "56": "DESC", "58": "DESC", "60": "DESC", "61": "COVNC",
 "65": "DESC", "66": "INCL", "67": "DESC",
}
# "Nenhum" em que o artigo segmenta por desempenho ou comportamento *durante* o estudo (não é fator prévio)
POS_HOC = {
 "14": "nota final × frequência de uso: notas altas usaram menos (p = 0,093)",
 "36": "clusters de desempenho final: baixo desempenho perguntou mais à GenAI (dependência passiva)",
 "39": "perfil de uso: AI-Reliant × Self-Sufficient",
 "40": "variabilidade do código durante o desafio",
 "55": "correlação entre prompts 'explain' e desempenho (r = 0,71)",
}
# "Nenhum" em que os autores só especulam sobre alunos fracos/iniciantes (sem dado)
ESPECULA = ["12", "16", "25", "49", "56"]
# experiência com IA coletada ou citada, mas não analisada (obs do campo de fatores)
EXPIA_NAO = ["13", "21", "26", "27", "33", "36", "37", "44", "49", "58", "59", "67"]

# ---------------------------------------------------------------- 3. efeito diferencial
# E[a] = [(fator, desfecho, direção, teste)]
# desfecho: GANHO (desempenho/aprendizagem), USO (como usa a LLM), PERC (percepção da LLM)
# teste: EST = teste estatístico do efeito diferencial; DESC = só descrito
# direção para CONH: INI+ (iniciantes/menos proficientes ganham mais ou usam mais/acham mais útil),
#   INI- (iniciantes ganham menos ou são prejudicados; experientes avaliam melhor),
#   IGUAL (sem diferença), USO≠ (usam de modo diferente)
E = {
 "04": [("CONH", "PERC", "INI-", "DESC"), ("OUTRO", "PERC", "INI-", "DESC")],
 "05": [("CONH", "USO", "USO≠", "EST")],
 "06": [("MOT", "GANHO", "IGUAL", "EST"), ("MAT", "GANHO", "IGUAL", "EST")],
 "08": [("GEN", "GANHO", "VARIA", "DESC"), ("IDADE", "GANHO", "VARIA", "DESC"), ("OUTRO", "GANHO", "VARIA", "DESC")],
 "09": [("CONH", "PERC", "INI+", "DESC")],
 "15": [("CONH", "GANHO", "IGUAL", "EST"), ("MOT", "GANHO", "IGUAL", "EST")],
 "29": [("CONH", "GANHO", "INI+", "EST")],
 "33": [("CONH", "GANHO", "IGUAL", "DESC"), ("CONH", "USO", "USO≠", "DESC"), ("CONH", "PERC", "INI+", "DESC")],
 "35": [("CONH", "GANHO", "INI+", "EST"), ("CONH", "GANHO", "INI-", "DESC"), ("CONH", "USO", "USO≠", "DESC")],
 "37": [("DESEMP", "GANHO", "IGUAL", "EST")],
 "38": [("CONH", "GANHO", "IGUAL", "EST"), ("CONH", "USO", "INI+", "EST"), ("OUTRO", "USO", "IGUAL", "EST")],
 "41": [("CONH", "GANHO", "INI+", "DESC"), ("CONH", "PERC", "INI-", "DESC")],
 "48": [("CONH", "GANHO", "INI-", "EST")],
 "50": [("ESTILO", "GANHO", "IGUAL", "EST"), ("ESTILO", "USO", "USO≠", "DESC")],
 "51": [("CONH", "USO", "USO≠", "DESC")],
 "57": [("CONH", "GANHO", "INI-", "DESC"), ("CONH", "USO", "USO≠", "DESC")],
 "59": [("CONH", "GANHO", "INI-", "DESC"), ("CONH", "PERC", "INI-", "EST")],
 "62": [("MOT", "GANHO", "MAIS+", "EST")],
 "64": [("CONH", "PERC", "INI+", "DESC")],
}
DIRL = {"INI+": "iniciantes ganham mais / usam mais / acham mais útil",
        "INI-": "iniciantes ganham menos ou são prejudicados / experientes avaliam melhor",
        "IGUAL": "sem diferença", "USO≠": "usam de modo diferente",
        "VARIA": "varia sem padrão (descritivo)", "MAIS+": "quem tem mais do fator ganha mais"}
DESF = {"GANHO": "desempenho/aprendizagem", "USO": "modo de uso da LLM", "PERC": "percepção da LLM"}
TESTE = {"EST": "testado estatisticamente", "DESC": "só descrito"}
# moderação testada formalmente (interação grupo × fator ou correlação com a diferença entre condições)
INTERACAO = ["15", "37", "38", "48", "62"]
# comparação iniciante×experiente sem grupo sem LLM dentro de cada nível (todos usam LLM): ganho não atribuível à LLM
SEM_CONTRASTE = ["33", "41", "57"]

# ---------------------------------------------------------------- utilidades
def load():
    arts = {}
    for p in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
        d = json.load(open(p, encoding="utf-8"))
        arts[d["artigo"]] = d["campos"]
    return arts
def fl(xs): return ", ".join(sorted(set(xs)))
def pct(n, d=N_TOTAL): return f"{100*n/d:.1f}%"
def table(rows, header):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join(["---"] * len(header)) + "|")
    for r in rows: print("| " + " | ".join(str(x) for x in r) + " |")
    print()

def main():
    arts = load(); A = sorted(arts)
    assert len(A) == N_TOTAL
    nenhum = [a for a in A if arts[a][F1]["valor"].strip().lower().startswith("nenhum")]
    com = [a for a in A if a not in nenhum]
    assert set(com) == set(F), (set(com) ^ set(F))
    assert set(nenhum) == set(NH), (set(nenhum) ^ set(NH))
    ok_ef = [a for a in A if arts[a][F2]["estado"] == "OK"]
    assert set(ok_ef) == set(E), (set(ok_ef) ^ set(E))
    for a in E:
        for f, *_ in E[a]: assert f in [x[0] for x in F[a]], (a, f)

    # ------------------------------------------------ CSV
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as fcsv:
        w = csv.writer(fcsv, delimiter=";")
        w.writerow(["artigo", "campo", "valor_original", "categoria"])
        for a in A:
            v1, v2 = arts[a][F1]["valor"], arts[a][F2]["valor"]
            if a in F:
                for f, u, n in F[a]:
                    w.writerow([a, F1, v1, f"{FATOR[f]} | uso: {USO[u]}" + (f" | {n}" if n else "")])
            else:
                w.writerow([a, F1, v1, "Nenhum | " + NENHUM[NH[a]]])
                if a in POS_HOC: w.writerow([a, F1 + " (obs)", arts[a][F1]["obs"], "segmentação por desempenho/uso durante o estudo (não é fator prévio): " + POS_HOC[a]])
            if a in E:
                for f, d, dr, t in E[a]:
                    w.writerow([a, F2, v2, f"{FATOR[f].split(' (')[0]} | {DESF[d]} | {DIRL[dr]} | {TESTE[t]}"])
            else:
                w.writerow([a, F2, v2, arts[a][F2]["estado"]])

    # ------------------------------------------------ cobertura
    print("## Cobertura\n")
    viab = {}
    for line in open(VIAB, encoding="utf-8"):
        m = re.match(r"\|\s*(\d\d)\s*\|(.*)\|\s*$", line)
        if m:
            cols = [x.strip() for x in m.group(2).split("|")]
            if len(cols) == 8 and cols[7] in "RPN": viab[m.group(1)] = cols[7]
    cv = Counter(viab[a] for a in A)
    table([[k, cv[k], pct(cv[k]), fl([a for a in A if viab[a] == k])] for k in "RPN"], ["Matriz QP8", "n", "% de N", "artigos"])
    print("R na matriz mas 'Nenhum' na extração:", fl([a for a in A if viab[a] == "R" and a in nenhum]))
    print("N na matriz mas com fator na extração:", fl([a for a in A if viab[a] == "N" and a in F]), "\n")
    for campo in [F1, F2]:
        e = Counter(arts[a][campo]["estado"] for a in A)
        rev = [a for a in A if "revisao" in arts[a][campo]]
        print(f"{campo}: {dict(e)}; revisados à mão: {len(rev)} ({fl(rev)})")
    print(f"\nFatores: Nenhum = {len(nenhum)} ({pct(len(nenhum))}); com algum fator = {len(com)} ({pct(len(com))})")
    ef = Counter(arts[a][F2]["estado"] for a in A)
    print(f"Efeito diferencial: OK {ef['OK']}, NÃO INFORMADO {ef['NÃO INFORMADO']} ({fl([a for a in A if arts[a][F2]['estado']=='NÃO INFORMADO'])}), NÃO SE APLICA {ef['NÃO SE APLICA']}\n")

    # ------------------------------------------------ uso do fator por artigo
    print("## Uso dos fatores (por artigo; nível mais forte)\n")
    ordem = ["SEG", "COV+INT", "COV", "PAR"]
    def uso_art(a): return next(u for u in ordem if u in [x[1] for x in F[a] if x[1] != "INTERP"])
    cu = Counter(uso_art(a) for a in com)
    table([[USO[u], cu[u], pct(cu[u]), fl([a for a in com if uso_art(a) == u])] for u in ordem], ["Uso mais forte", "n", "% de N", "artigos"])
    seg = [a for a in com if uso_art(a) in ("SEG", "COV+INT")]
    print(f"Fator usado para segmentar/comparar/moderar: {len(seg)} ({fl(seg)})\n")

    # ------------------------------------------------ fatores
    print("## Fatores (múltipla; artigo conta uma vez por fator)\n")
    rows = []
    for k in FATOR:
        aa = sorted({a for a in F for f, u, _ in F[a] if f == k and u != "INTERP"})
        s = sorted({a for a in F for f, u, _ in F[a] if f == k and u in ("SEG", "COV+INT")})
        c = sorted({a for a in F for f, u, _ in F[a] if f == k and u in ("COV", "PAR")})
        rows.append([FATOR[k], len(aa), pct(len(aa)), len(s), fl(s) or "—", len(c), fl(c) or "—"])
    rows.append(["Nenhum", len(nenhum), pct(len(nenhum)), "", "", "", ""])
    table(rows, ["Fator", "n", "% de N", "n segmenta", "artigos (segmenta/modera)", "n só controle", "artigos (só controle)"])
    nf = Counter(len({f for f, u, _ in F[a] if u != "INTERP"}) for a in com)
    print("Nº de fatores distintos por artigo:", dict(sorted(nf.items())))
    print("CONH medido como pensamento computacional/HOTS, não programação:", "03, 07, 18, 54")
    print("Experiência com IA citada sem medida:", fl([a for a in F for f, u, _ in F[a] if u == "INTERP"]))
    print(f"Experiência com IA coletada/citada mas não analisada: {len(EXPIA_NAO)} ({fl(EXPIA_NAO)})")
    gen = [a for a in A if re.search(r"g[êe]nero|sexo", arts[a][F1]["obs"] + " " + arts[a][F1]["valor"], re.I)]
    gen_nao = [a for a in gen if a not in [x for x in F if any(f == 'GEN' for f, *_ in F[x])]]
    print(f"Gênero mencionado no campo e não analisado: {len(gen_nao)} ({fl(gen_nao)})")
    idade = [a for a in A if re.search(r"\bidade\b", arts[a][F1]["obs"], re.I) and a != "08"]
    print(f"Idade mencionada e não analisada: {len(idade)} ({fl(idade)})\n")

    # ------------------------------------------------ Nenhum
    print("## O que os 'Nenhum' fizeram\n")
    cn = Counter(NH.values())
    table([[NENHUM[k], cn[k], pct(cn[k]), fl([a for a in NH if NH[a] == k])] for k in NENHUM], ["Subtipo de 'Nenhum'", "n", "% de N", "artigos"])
    print("Segmentação pós-hoc por desempenho/uso (Nenhum):")
    for a, t in POS_HOC.items(): print(f"  {a}: {t}")
    print("Autores especulam sobre alunos fracos sem dado:", fl(ESPECULA), "\n")

    # ------------------------------------------------ efeito diferencial
    print("## Efeito diferencial (linhas = fator × desfecho × direção)\n")
    linhas = [(a, f, d, dr, t) for a in E for f, d, dr, t in E[a]]
    rows = []
    for f in FATOR:
        for d in DESF:
            for dr in DIRL:
                aa = [x for x in linhas if x[1] == f and x[2] == d and x[3] == dr]
                if aa:
                    est = [x[0] for x in aa if x[4] == "EST"]; ds = [x[0] for x in aa if x[4] == "DESC"]
                    rows.append([FATOR[f].split(" (")[0], DESF[d], DIRL[dr], len({x[0] for x in aa}), fl(est) or "—", fl(ds) or "—"])
    table(rows, ["Fator", "Desfecho", "Direção", "n artigos", "testado", "só descrito"])
    ta = Counter();
    for a in E:
        ts = {t for *_, t in E[a]}
        ta["EST" if ts == {"EST"} else ("DESC" if ts == {"DESC"} else "MISTO")] += 1
    print("Teste por artigo (19 com efeito):", dict(ta))
    print("  só descrito:", fl([a for a in E if {t for *_, t in E[a]} == {"DESC"}]))
    print("  parte testada, parte descrita:", fl([a for a in E if len({t for *_, t in E[a]}) == 2]))
    print(f"Moderação testada formalmente (interação): {len(INTERACAO)} ({fl(INTERACAO)})")
    desf = Counter(d for a in E for d in {x[1] for x in E[a]})
    for d in DESF: print(f"  artigos com desfecho {DESF[d]}: {desf[d]} ({fl([a for a in E if d in {x[1] for x in E[a]}])})")
    print()

    # ------------------------------------------------ conhecimento prévio lado a lado
    print("## Conhecimento prévio × ganho, lado a lado\n")
    def info(a):
        c = arts[a]; nat = C4[a][5] if a in C4 else {}
        return (c["Tipo de estudo"]["valor"].split(" (")[0][:40], c["Nível de ensino"]["valor"][:45],
                C4[a][10] if a in C4 else "-", ",".join(sorted(nat)) or "-", c["Desempenho medido sem LLM"]["valor"][:60])
    rows = []
    for dr in ["INI+", "IGUAL", "INI-"]:
        for a in sorted({x[0] for x in linhas if x[1] == "CONH" and x[2] == "GANHO" and x[3] == dr}):
            t = [x[4] for x in linhas if x[0] == a and x[1] == "CONH" and x[2] == "GANHO" and x[3] == dr][0]
            tp, nv, n, nat, sem = info(a)
            rows.append([DIRL[dr].split(" /")[0], a, TESTE[t], tp, n, nat, sem])
    table(rows, ["Direção", "artigo", "teste", "tipo de estudo", "N", "natureza QP4", "Desempenho medido sem LLM"])
    print("Sem contraste com LLM dentro do nível (todos usam LLM):", fl(SEM_CONTRASTE))
    print("\nConhecimento prévio × uso e percepção\n")
    for d in ["USO", "PERC"]:
        for dr in DIRL:
            aa = sorted({x[0] for x in linhas if x[1] == "CONH" and x[2] == d and x[3] == dr})
            if aa: print(f"  {DESF[d]} | {DIRL[dr]}: {fl(aa)}")
    print()

    # ------------------------------------------------ fator × nível de ensino / tipo de estudo
    print("## Uso do fator × nível de ensino\n")
    def nivel(a):
        v = arts[a]["Nível de ensino"]["valor"].lower()
        if "pós" in v or "pos-grad" in v: return "superior (inclui pós)" if "gradua" in v else "pós"
        if "superior" in v or "gradua" in v: return "superior"
        if "médio" in v or "medio" in v: return "médio/técnico"
        if "fundamental" in v: return "fundamental"
        return "outro/NI"
    grp = {a: ("segmenta/modera" if a in seg else ("só controle" if a in F else "Nenhum")) for a in A}
    niveis = Counter(nivel(a) for a in A)
    rows = [[nv, niveis[nv]] + [sum(1 for a in A if nivel(a) == nv and grp[a] == g) for g in ["segmenta/modera", "só controle", "Nenhum"]] +
            [fl([a for a in A if nivel(a) == nv and grp[a] == "segmenta/modera"])] for nv in niveis]
    table(rows, ["Nível", "n", "segmenta/modera", "só controle", "Nenhum", "artigos que segmentam"])
    print("## Uso do fator × tipo de estudo\n")
    tipos = {a: qp4.tipo_norm(arts[a]["Tipo de estudo"]["valor"]) for a in A}
    rows = [[t, n] + [sum(1 for a in A if tipos[a] == t and grp[a] == g) for g in ["segmenta/modera", "só controle", "Nenhum"]]
            for t, n in Counter(tipos.values()).most_common()]
    table(rows, ["Tipo de estudo", "n", "segmenta/modera", "só controle", "Nenhum"])
    print("## N dos estudos que segmentam (de QP4)\n")
    for a in seg: print(f"  {a}: N={C4[a][10] if a in C4 else '-'}; nível={nivel(a)}; tipo={tipos[a]}")
    print()
    print("Leitura/escrita de texto analisada:", sum(1 for a in F for f, *_ in F[a] if f == "LEIT"), "| matemática:", fl([a for a in F for f, *_ in F[a] if f == "MAT"]))
    lm = [a for a in A if re.search(r"leitura|matem|reading|math", arts[a][F1]["obs"], re.I)]
    print("Menções a leitura/matemática no obs do campo de fatores:", fl(lm))

if __name__ == "__main__":
    main()
