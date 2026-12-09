# -*- coding: utf-8 -*-
"""QP6 — Competência-alvo e mudanças em conteúdo e avaliação.

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(feita lendo `Competência-alvo`, `Mudança de conteúdo declarada` e `Mudança de
avaliação declarada`, com `obs` e blocos `revisao`), grava
sintese/QP6-codificacao.csv e imprime todas as tabelas usadas em
QP6-sintese.md.

Uso (na raiz do projeto):  python sintese/scripts/QP6.py
"""
import csv, glob, json, os, re, sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
VIAB = os.path.join(ROOT, "viabilidade", "_resumo-final.md")
OUT_CSV = os.path.join(ROOT, "sintese", "QP6-codificacao.csv")
N_TOTAL = 64
F_COMP, F_CONT, F_AVAL = "Competência-alvo", "Mudança de conteúdo declarada", "Mudança de avaliação declarada"

# ---------------------------------------------------------------- categorias
COMP = {
    "SINT": "Sintaxe, lógica e conceitos básicos (habilidade/desempenho em programação, conhecimento conceitual)",
    "RPPC": "Resolução de problemas e pensamento computacional (decomposição, pensamento algorítmico, abstração)",
    "DEPUR": "Depuração, leitura e avaliação crítica de código (inclui corrigir código gerado por IA)",
    "PROJ": "Projeto e engenharia (ciclo de desenvolvimento, modelagem, refatoração/qualidade, projetos)",
    "IA": "Colaboração com IA e prompting (engenharia de prompts, letramento e uso ético de IA)",
    "META": "Metacognição e autorregulação (planejar, monitorar, refletir)",
    "HOTS": "Pensamento de ordem superior (pensamento crítico, criatividade, comunicação)",
    "AFET": "Afetivas e de engajamento (autoeficácia, motivação, interesse, confiança, fluxo, engajamento, carga cognitiva)",
    "OUTRA": "Outra (colaboração entre pessoas/trabalho em equipe, eficiência)",
}
# Só os 35 artigos com Competência-alvo = OK. Os demais são NÃO INFORMADO (regra de categorias.md).
C_COMP = {
 "01": ["SINT", "AFET"],
 "02": ["RPPC", "IA", "HOTS", "AFET"],
 "03": ["RPPC", "META"],
 "04": ["PROJ", "DEPUR", "RPPC", "META"],
 "07": ["SINT", "RPPC", "IA", "META", "HOTS"],
 "14": ["SINT", "HOTS", "AFET", "OUTRA"],
 "15": ["SINT", "META", "AFET"],
 "18": ["RPPC", "HOTS"],
 "19": ["SINT", "META", "OUTRA"],
 "20": ["RPPC", "HOTS"],
 "22": ["RPPC", "HOTS", "AFET"],
 "24": ["PROJ", "OUTRA"],
 "26": ["SINT", "RPPC", "AFET"],
 "27": ["SINT", "IA"],
 "28": ["RPPC"],
 "35": ["SINT", "RPPC"],
 "36": ["SINT", "RPPC", "META"],
 "38": ["RPPC"],
 "41": ["RPPC", "DEPUR"],
 "43": ["SINT", "RPPC", "HOTS", "AFET", "OUTRA"],
 "44": ["AFET"],
 "45": ["DEPUR"],
 "46": ["SINT"],
 "47": ["PROJ"],
 "49": ["DEPUR", "IA", "RPPC"],
 "52": ["SINT", "META", "AFET"],
 "54": ["RPPC", "PROJ", "META", "HOTS", "AFET"],
 "55": ["RPPC", "DEPUR", "META"],
 "56": ["RPPC", "HOTS"],
 "58": ["PROJ"],
 "60": ["PROJ", "RPPC", "META"],
 "61": ["SINT", "AFET"],
 "62": ["SINT", "AFET"],
 "63": ["AFET"],
 "66": ["DEPUR", "SINT"],
}
# "cognitivas" = categorias de habilidade de programar ou pensar (exclui AFET)
COGN = {"SINT", "RPPC", "DEPUR", "PROJ", "IA", "META", "HOTS", "OUTRA"}

CONT = {
    "IALIT": "Ensinar a usar/colaborar com IA (prompting, letramento, limites, vieses, ética)",
    "CRIT": "Avaliar, verificar e corrigir código ou respostas geradas por IA (papel de 'navigator')",
    "ABSTR": "Subir o nível: menos escrita de código/sintaxe, mais problemas complexos, projeto, conceitos",
    "DECOMP": "Decomposição de problemas / pensamento computacional como conteúdo explícito",
    "SEQ": "Sequenciar: fundamentos sem IA antes, integração gradual, alternar com e sem IA",
    "META": "Metacognição, autorregulação e reflexão como conteúdo",
}
# artigo: {tema: "E" efetivada | "R" recomendada}
C_CONT = {
 "02": {"ABSTR": "E", "IALIT": "R", "DECOMP": "R"},
 "06": {"IALIT": "R", "DECOMP": "R", "CRIT": "R"},
 "09": {"ABSTR": "R"},
 "14": {"ABSTR": "R", "SEQ": "R"},
 "15": {"IALIT": "R", "META": "R"},
 "25": {"CRIT": "R", "IALIT": "R"},
 "26": {"IALIT": "R", "CRIT": "R"},
 "27": {"IALIT": "R", "DECOMP": "R", "ABSTR": "R"},
 "36": {"META": "R"},
 "38": {"DECOMP": "E", "IALIT": "E"},
 "39": {"SEQ": "R", "CRIT": "R", "ABSTR": "R"},
 "49": {"IALIT": "R", "CRIT": "R", "SEQ": "R", "META": "R"},
 "51": {"IALIT": "R"},
 "53": {"IALIT": "R", "CRIT": "R", "ABSTR": "R"},
 "59": {"SEQ": "R", "IALIT": "R", "CRIT": "R"},
 "61": {"IALIT": "R", "DECOMP": "R", "META": "R"},
}

AVAL = {
    "SEMIA": "Prova ou avaliação sem IA (presencial, em papel, assistente desligado, refazer sem LLM)",
    "ORAL": "Defesa oral ou verificação oral do código",
    "PROC": "Foco no processo (log de interação/prompts, histórico Git, evidência de raciocínio)",
    "CODIA": "Tarefas com código gerado por IA (corrigir, comparar, engenharia reversa)",
    "RESIST": "Questões resistentes à IA (novas a cada ano, personalizadas, localizadas, aleatorizadas, mais difíceis)",
    "DECL": "Declaração ou política de uso de IA (citar uso, definir uso aceitável)",
    "IAAVAL": "IA como instrumento do professor para avaliar (gerar testes, feedback, analytics)",
    "OUTRA": "Outra (sequência de suporte, avaliação por componentes de conhecimento, aula invertida)",
}
C_AVAL = {
 "02": {"PROC": "R", "ORAL": "R"},
 "03": {"PROC": "R", "OUTRA": "R"},
 "04": {"SEMIA": "E"},
 "06": {"PROC": "R", "ORAL": "R", "DECL": "R"},
 "09": {"RESIST": "R", "OUTRA": "R"},
 "12": {"SEMIA": "E"},
 "19": {"IAAVAL": "R"},
 "21": {"SEMIA": "E", "ORAL": "E", "RESIST": "E"},
 "25": {"CODIA": "R"},
 "32": {"IAAVAL": "E", "RESIST": "E"},
 "36": {"IAAVAL": "R"},
 "38": {"SEMIA": "E", "DECL": "E"},
 "39": {"PROC": "R", "ORAL": "R", "CODIA": "R"},
 "49": {"CODIA": "E"},
 "64": {"SEMIA": "E", "RESIST": "E", "PROC": "E", "DECL": "E"},
 "67": {"RESIST": "R"},
}
# 32: também recomenda testes adaptativos (IAAVAL R); 21: também recomenda manter defesas (ORAL R).
EXTRA_R = {"32": ["IAAVAL"], "21": ["ORAL"]}

# ---------------------------------------------------------------- utilitários
def load():
    arts = {}
    for p in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
        d = json.load(open(p, encoding="utf-8"))
        arts[d["artigo"]] = d["campos"]
    return arts

def fl(xs):
    return ", ".join(sorted(xs)) if xs else "—"

def pct(n, d=N_TOTAL):
    return f"{100*n/d:.1f}%".replace(".", ",")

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

def niveis(v):
    out = set()
    for p in v.split(";"):
        p = p.strip().lower()
        if "anos iniciais" in p: out.add("EF anos iniciais")
        elif "anos finais" in p: out.add("EF anos finais")
        elif "médio" in p: out.add("Ensino Médio")
        elif "graduação" in p and "pós" not in p: out.add("Graduação")
        elif "pós-graduação" in p: out.add("Pós-graduação")
        elif "outro" in p: out.add("Outro/formação livre")
        elif "não informado" in p: out.add("NÃO INFORMADO")
        else: out.add(p)
    return out

NIV_ORD = ["EF anos iniciais", "EF anos finais", "Ensino Médio", "Graduação", "Pós-graduação", "Outro/formação livre", "NÃO INFORMADO"]

def main():
    arts = load()
    assert len(arts) == N_TOTAL, len(arts)
    A = sorted(arts)

    # ---------------- checagens de consistência entre codificação e JSON
    for a in A:
        c = arts[a]
        assert (c[F_COMP]["estado"] == "OK") == (a in C_COMP), ("comp", a)
        assert (c[F_CONT]["estado"] == "OK") == (a in C_CONT), ("cont", a)
        assert (c[F_AVAL]["estado"] == "OK") == (a in C_AVAL), ("aval", a)
        v = c[F_AVAL]["valor"]
        if a in C_AVAL:
            assert ("[efetivada]" in v) == any(x == "E" for x in C_AVAL[a].values()), ("aval E", a)
        v = c[F_CONT]["valor"]
        if a in C_CONT and "[efetivada]" in v:
            assert any(x == "E" for x in C_CONT[a].values()), ("cont E", a)

    # ---------------- CSV de codificação
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["artigo", "campo", "valor_original", "categoria"])
        for a in A:
            c = arts[a]
            v = c[F_COMP]["valor"]
            for k in C_COMP.get(a, ["NI"]):
                w.writerow([a, F_COMP, v, COMP.get(k, "NÃO INFORMADO")])
            v = c[F_CONT]["valor"]
            if a in C_CONT:
                for k, e in C_CONT[a].items():
                    w.writerow([a, F_CONT, v, f"[{'efetivada' if e == 'E' else 'recomendada'}] {CONT[k]}"])
            else:
                w.writerow([a, F_CONT, v, "NÃO INFORMADO"])
            v = c[F_AVAL]["valor"]
            if a in C_AVAL:
                for k, e in C_AVAL[a].items():
                    w.writerow([a, F_AVAL, v, f"[{'efetivada' if e == 'E' else 'recomendada'}] {AVAL[k]}"])
                for k in EXTRA_R.get(a, []):
                    w.writerow([a, F_AVAL, v, f"[recomendada] {AVAL[k]}"])
            else:
                w.writerow([a, F_AVAL, v, "NÃO INFORMADO"])

    # ---------------- cobertura
    print("## Cobertura\n")
    viab = {}
    for line in open(VIAB, encoding="utf-8"):
        m = re.match(r"\|\s*(\d\d)\s*\|(.*)\|\s*$", line)
        if m:
            cols = [x.strip() for x in m.group(2).split("|")]
            if len(cols) == 8 and cols[5] in "RPN":
                viab[m.group(1)] = cols[5]
    cv = Counter(viab[a] for a in A)
    table([[k, cv[k], pct(cv[k]), fl([a for a in A if viab[a] == k])] for k in "RPN"], ["Matriz QP6", "n", "% de N", "artigos"])

    def algum(a):
        return a in C_COMP or a in C_CONT or a in C_AVAL
    def mudanca(a):
        return a in C_CONT or a in C_AVAL
    rows = []
    for k in "RPN":
        aa = [a for a in A if viab[a] == k]
        rows.append([k, len(aa), sum(1 for a in aa if a in C_COMP), sum(1 for a in aa if mudanca(a)),
                     sum(1 for a in aa if not algum(a)), fl([a for a in aa if not algum(a)])])
    table(rows, ["Matriz", "n", "competência OK", "alguma mudança OK", "nada nos 3 campos", "artigos sem nada"])
    print("R na matriz mas sem nenhuma mudança OK:", fl([a for a in A if viab[a] == "R" and not mudanca(a)]))
    print("N na matriz mas com alguma mudança OK:", fl([a for a in A if viab[a] == "N" and mudanca(a)]), "\n")

    rows = []
    for campo in (F_COMP, F_CONT, F_AVAL):
        e = Counter(arts[a][campo]["estado"] for a in A)
        rev = [a for a in A if "revisao" in arts[a][campo]]
        rev_ni = [a for a in rev if arts[a][campo]["estado"] == "NÃO INFORMADO"]
        rows.append([campo, e.get("OK", 0), e.get("NÃO INFORMADO", 0), pct(e.get("NÃO INFORMADO", 0)), len(rev), len(rev_ni)])
    table(rows, ["Campo", "OK", "NÃO INFORMADO", "% NI", "revisados à mão", "revisão → NI"])
    for campo in (F_COMP, F_CONT, F_AVAL):
        rev_ni = [a for a in A if "revisao" in arts[a][campo] and arts[a][campo]["estado"] == "NÃO INFORMADO"]
        print(f"  {campo}: revisão → NI em {fl(rev_ni)}")
    print()
    sem_nada = [a for a in A if not algum(a)]
    print(f"Artigos sem nada nos três campos: {len(sem_nada)} ({fl(sem_nada)})")
    sem_mud = [a for a in A if not mudanca(a)]
    print(f"Artigos sem nenhuma mudança (conteúdo nem avaliação): {len(sem_mud)}\n")

    # rebaixamentos de [efetivada] pela revisão
    print("Revisão que retirou um [efetivada]:")
    for campo in (F_CONT, F_AVAL):
        for a in A:
            r = arts[a][campo].get("revisao")
            if r and "[efetivada]" in (r.get("valor_anterior") or "") and "[efetivada]" not in arts[a][campo]["valor"]:
                print(f"  {a} {campo}: agora '{arts[a][campo]['valor'][:70]}'")
    print()

    # ---------------- competência
    print("## Competência-alvo\n")
    ni = [a for a in A if a not in C_COMP]
    cc = Counter(k for a in C_COMP for k in C_COMP[a])
    rows = [[COMP[k], cc[k], pct(cc[k]), pct(cc[k], len(C_COMP)), fl([a for a in C_COMP if k in C_COMP[a]])]
            for k, _ in sorted(cc.items(), key=lambda x: -x[1])]
    rows.append(["NÃO INFORMADO (competência genérica ou não declarada)", len(ni), pct(len(ni)), "—", fl(ni)])
    table(rows, ["Categoria", "n", "% de N", "% dos 35 com competência", "artigos"])
    print(f"Soma das categorias = {sum(cc.values())} (multirrótulo) + {len(ni)} NI\n")
    nc = Counter(len(C_COMP[a]) for a in C_COMP)
    print("Nº de categorias por artigo (35):", dict(sorted(nc.items())))
    so_afet = [a for a in C_COMP if set(C_COMP[a]) == {"AFET"}]
    so_sint = [a for a in C_COMP if set(C_COMP[a]) <= {"SINT", "AFET"}]
    alem_basico = [a for a in C_COMP if set(C_COMP[a]) - {"SINT", "AFET"}]
    print("Só afetiva:", fl(so_afet))
    print("Só sintaxe/conceitos (± afetiva):", fl(so_sint), len(so_sint))
    print("Alguma competência além de sintaxe/afetiva:", len(alem_basico), pct(len(alem_basico)))
    acima = [a for a in C_COMP if set(C_COMP[a]) & {"PROJ", "IA", "DEPUR"}]
    print("Nível acima da escrita (PROJ, IA ou DEPUR):", len(acima), pct(len(acima)), fl(acima))
    print("IA/prompting como competência:", fl([a for a in C_COMP if "IA" in C_COMP[a]]))
    print()

    # ---------------- conteúdo
    print("## Mudança de conteúdo\n")
    ce = [a for a in C_CONT if "E" in C_CONT[a].values()]
    cr_only = [a for a in C_CONT if "E" not in C_CONT[a].values()]
    cni = [a for a in A if a not in C_CONT]
    table([["Efetivada (ao menos uma)", len(ce), pct(len(ce)), fl(ce)],
           ["Só recomendada", len(cr_only), pct(len(cr_only)), fl(cr_only)],
           ["NÃO INFORMADO", len(cni), pct(len(cni)), fl(cni)]],
          ["Mudança de conteúdo", "n", "% de N", "artigos"])
    rows = []
    for k in CONT:
        e = [a for a in C_CONT if C_CONT[a].get(k) == "E"]
        r = [a for a in C_CONT if C_CONT[a].get(k) == "R"]
        rows.append([CONT[k], len(e) + len(r), pct(len(e) + len(r)), len(e), fl(e), len(r), fl(r)])
    rows.sort(key=lambda x: -x[1])
    table(rows, ["Tema", "n", "% de N", "efetivada", "artigos E", "recomendada", "artigos R"])

    # ---------------- avaliação
    print("## Mudança de avaliação\n")
    ae = [a for a in C_AVAL if "E" in C_AVAL[a].values()]
    ar_only = [a for a in C_AVAL if "E" not in C_AVAL[a].values()]
    ani = [a for a in A if a not in C_AVAL]
    table([["Efetivada (ao menos uma)", len(ae), pct(len(ae)), fl(ae)],
           ["Só recomendada", len(ar_only), pct(len(ar_only)), fl(ar_only)],
           ["NÃO INFORMADO", len(ani), pct(len(ani)), fl(ani)]],
          ["Mudança de avaliação", "n", "% de N", "artigos"])
    rows = []
    for k in AVAL:
        e = [a for a in C_AVAL if C_AVAL[a].get(k) == "E"]
        r = [a for a in C_AVAL if C_AVAL[a].get(k) == "R" or k in EXTRA_R.get(a, [])]
        tot = set(e) | set(r)
        rows.append([AVAL[k], len(tot), pct(len(tot)), len(e), fl(e), len(r), fl(r)])
    rows.sort(key=lambda x: -x[1])
    table(rows, ["Tipo", "n", "% de N", "efetivada", "artigos E", "recomendada", "artigos R"])

    # ---------------- combinação conteúdo × avaliação
    print("## Conteúdo × avaliação\n")
    ambos = sorted(set(C_CONT) & set(C_AVAL))
    print("Declaram mudança nos dois campos:", fl(ambos))
    qualquer = sorted(set(C_CONT) | set(C_AVAL))
    print(f"Declaram alguma mudança (E ou R): {len(qualquer)} ({pct(len(qualquer))})")
    qe = sorted(set(ce) | set(ae))
    print(f"Alguma mudança efetivada: {len(qe)} ({pct(len(qe))}) {fl(qe)}\n")

    # ---------------- cruzamentos
    nivel = {a: niveis(arts[a]["Nível de ensino"]["valor"]) for a in A}
    tipos = {a: tipo_norm(arts[a]["Tipo de estudo"]["valor"]) for a in A}
    ano = {a: arts[a]["Ano"]["valor"][:4] for a in A}

    print("## Competência × nível de ensino (artigo conta em cada nível que cobre)\n")
    cats = list(COMP) + ["NI"]
    rows = []
    for nv in NIV_ORD:
        aa = [a for a in A if nv in nivel[a]]
        if not aa: continue
        cnt = Counter(k for a in aa for k in C_COMP.get(a, ["NI"]))
        rows.append([nv, len(aa)] + [cnt.get(k, 0) for k in cats])
    table(rows, ["Nível", "n artigos"] + [k for k in cats])
    for nv in NIV_ORD:
        aa = [a for a in A if nv in nivel[a]]
        if aa:
            nii = [a for a in aa if a not in C_COMP]
            print(f"  {nv}: {len(aa)} artigos; NI {len(nii)} ({100*len(nii)/len(aa):.0f}%) {fl(nii)}")
    basica = [a for a in A if nivel[a] & {"EF anos iniciais", "EF anos finais", "Ensino Médio"}]
    print(f"  Educação básica: {len(basica)} artigos ({fl(basica)}); NI {len([a for a in basica if a not in C_COMP])}")
    for nv in ["EF anos iniciais", "EF anos finais", "Ensino Médio"]:
        print(f"    {nv}: " + "; ".join(f"{a}={'+'.join(C_COMP.get(a, ['NI']))}" for a in A if nv in nivel[a]))
    print()

    print("## Mudanças × tipo de estudo\n")
    ordem = [t for t, _ in Counter(tipos.values()).most_common()]
    rows = []
    for t in ordem:
        aa = [a for a in A if tipos[a] == t]
        rows.append([t, len(aa),
                     len([a for a in aa if a in ce]), len([a for a in aa if a in cr_only]),
                     len([a for a in aa if a in ae]), len([a for a in aa if a in ar_only]),
                     fl([a for a in aa if a in qe])])
    table(rows, ["Tipo de estudo", "n", "conteúdo E", "conteúdo só R", "avaliação E", "avaliação só R", "artigos com algo efetivado"])

    print("## Mudanças × nível de ensino\n")
    rows = []
    for nv in NIV_ORD:
        aa = [a for a in A if nv in nivel[a]]
        if not aa: continue
        rows.append([nv, len(aa), len([a for a in aa if a in C_CONT]), len([a for a in aa if a in C_AVAL]),
                     fl([a for a in aa if a in qe])])
    table(rows, ["Nível", "n", "conteúdo (E/R)", "avaliação (E/R)", "efetivada"])

    print("## Competência declarada × mudança declarada\n")
    rows = []
    for lab, grp in (("competência OK", [a for a in A if a in C_COMP]), ("competência NI", [a for a in A if a not in C_COMP])):
        rows.append([lab, len(grp), len([a for a in grp if mudanca(a)]), len([a for a in grp if a in qe])])
    table(rows, ["Grupo", "n", "com alguma mudança (E/R)", "com mudança efetivada"])

    print("## Competência IA/prompting × mudança\n")
    ia_comp = [a for a in C_COMP if "IA" in C_COMP[a]]
    ia_cont = [a for a in C_CONT if "IALIT" in C_CONT[a] or "CRIT" in C_CONT[a]]
    print("Competência IA:", fl(ia_comp))
    print("Conteúdo IA (IALIT ou CRIT):", fl(ia_cont))
    print("Interseção:", fl(set(ia_comp) & set(ia_cont)))
    print()

    print("## Ano\n")
    rows = []
    for y in sorted(set(ano.values())):
        aa = [a for a in A if ano[a] == y]
        rows.append([y, len(aa), len([a for a in aa if a in C_COMP]), len([a for a in aa if mudanca(a)]), len([a for a in aa if a in qe])])
    table(rows, ["Ano", "n", "competência OK", "alguma mudança", "mudança efetivada"])

    print("## Medida da competência (avaliação de impacto) — competência declarada mas mensurada?\n")
    for a in sorted(C_COMP):
        o = arts[a][F_COMP]["obs"]
        if re.search(r"não (é |são )?(medid|avaliad)|sem medi|não mede|mas a avaliação mede|só como percepção|mas não", o):
            print(f"  {a}: {o[:160]}")
    print()

if __name__ == "__main__":
    main()
