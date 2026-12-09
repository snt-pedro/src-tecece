# -*- coding: utf-8 -*-
"""QP1 — Quais LLMs são utilizadas como ferramentas de apoio ao ensino de programação?

Lê os 64 JSONs de extracao, aplica a codificação manual definida abaixo
(família, nível de versão, modo de acesso por condição) e:
  - grava sintese/QP1-codificacao.csv
  - imprime as tabelas usadas em QP1-sintese.md

Uso (a partir da raiz do projeto):  python3 sintese/scripts/QP1.py
"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXT = os.path.join(ROOT, "extracao")
OUT = os.path.join(ROOT, "sintese")
MATRIZ = os.path.join(ROOT, "viabilidade", "_resumo-final.md")

# ---------------------------------------------------------------------------
# Codificação manual (feita lendo LLM utilizada, Versão, Grau de restrição,
# Tarefa pedagógica, Papel da LLM e os campos obs de cada JSON).
# ---------------------------------------------------------------------------
FAMILIAS = {
    "OpenAI": "Modelos da OpenAI (ChatGPT, GPT-3.5, GPT-4, GPT-4o, GPT-5...), por interface ou API",
    "Copilot": "GitHub Copilot ou Microsoft Copilot (produtos da Microsoft, sobre modelos da OpenAI)",
    "Google": "Gemini, Gemma, Bard",
    "Meta": "Llama",
    "Chinês": "Modelos de empresas chinesas (Qwen/Tongyi, Ernie, Doubao, DeepSeek, GLM)",
    "Próprio": "Modelo próprio dos autores, sem LLM comercial nomeada",
    "Outro": "Outra ferramenta nomeada (ex.: Codeium) ou 'outros' sem detalhe",
    "NÃO INFORMADO": "O artigo não nomeia a LLM/ferramenta usada no estudo",
}

# artigo -> lista de (família, modelo como aparece)
MODELOS = {
    "01": [("NÃO INFORMADO", "-")],
    "02": [("NÃO INFORMADO", "-")],
    "03": [("Chinês", "Doubao")],
    "04": [("Meta", "Llama 3 8B")],
    "05": [("OpenAI", "ChatGPT")],
    "06": [("OpenAI", "ChatGPT")],
    "07": [("OpenAI", "ChatGPT")],
    "08": [("NÃO INFORMADO", "-")],
    "09": [("OpenAI", "ChatGPT")],
    "12": [("OpenAI", "GPT-3.5")],
    "13": [("OpenAI", "ChatGPT")],
    "14": [("OpenAI", "ChatGPT")],
    "15": [("OpenAI", "GPT-4 (ChatGPT-4)")],
    "16": [("OpenAI", "GPT-3.5 (ChatGPT 3.5)")],
    "17": [("OpenAI", "GPT-4")],
    "18": [("OpenAI", "ChatGPT")],
    "19": [("OpenAI", "ChatGPT")],
    "20": [("OpenAI", "ChatGPT")],
    "21": [("OpenAI", "GPT-3.5")],
    "22": [("OpenAI", "GPT-4o"), ("OpenAI", "ChatGPT"), ("Copilot", "Copilot")],
    "23": [("Próprio", "modelo Transformer próprio")],
    "24": [("OpenAI", "GPT-4o"), ("OpenAI", "ChatGPT")],
    "25": [("NÃO INFORMADO", "-")],
    "26": [("OpenAI", "gpt-3.5-turbo")],
    "27": [("OpenAI", "ChatGPT")],
    "28": [("OpenAI", "ChatGPT 4.0 Mini")],
    "29": [("OpenAI", "ChatGPT")],
    "31": [("OpenAI", "GPT-4")],
    "32": [("OpenAI", "ChatGPT (API)")],
    "33": [("OpenAI", "ChatGPT")],
    "34": [("OpenAI", "ChatGPT")],
    "35": [("OpenAI", "gpt-3.5-turbo")],
    "36": [("Chinês", "Qwen (qwen-plus)")],
    "37": [("NÃO INFORMADO", "-")],
    "38": [("OpenAI", "ChatGPT")],
    "39": [("Chinês", "DeepSeek"), ("OpenAI", "ChatGPT"), ("Chinês", "Ernie"), ("Chinês", "Qwen"),
           ("Chinês", "Doubao"), ("Outro", "outros não especificados")],
    "40": [("Google", "gemini-2.5-flash")],
    "41": [("Google", "gemma3:27b")],
    "42": [("OpenAI", "GPT-4.1"), ("OpenAI", "GPT-5"), ("Google", "Gemini-2.5-Pro")],
    "43": [("OpenAI", "GPT-4")],
    "44": [("Copilot", "Microsoft Copilot")],
    "45": [("OpenAI", "ChatGPT")],
    "46": [("NÃO INFORMADO", "-")],
    "47": [("OpenAI", "GPT-3.5 (ChatGPT 3.5)")],
    "48": [("OpenAI", "GPT-4o")],
    "49": [("NÃO INFORMADO", "-")],
    "50": [("Chinês", "ChatGLM")],
    "51": [("OpenAI", "GPT-3.5")],
    "52": [("OpenAI", "gpt-4")],
    "53": [("OpenAI", "GPT-4 (ChatGPT-4)"), ("Copilot", "Microsoft Copilot")],
    "54": [("OpenAI", "ChatGPT")],
    "55": [("OpenAI", "ChatGPT (controle)"), ("NÃO INFORMADO", "modelo do GAIDCS")],
    "56": [("OpenAI", "gpt-4-0613"), ("OpenAI", "GPT-3.5-turbo fine-tuned")],
    "57": [("NÃO INFORMADO", "-")],
    "58": [("OpenAI", "gpt-5-mini"), ("OpenAI", "gpt-5"), ("OpenAI", "ChatGPT (baseline)")],
    "59": [("OpenAI", "ChatGPT")],
    "60": [("OpenAI", "GPT-3.5 (ChatGPT gratuito)"), ("Copilot", "Copilot"), ("Google", "Bard")],
    "61": [("OpenAI", "ChatGPT")],
    "62": [("OpenAI", "GPT fine-tuned")],
    "63": [("NÃO INFORMADO", "-")],
    "64": [("OpenAI", "ChatGPT"), ("Copilot", "GitHub Copilot"), ("Google", "Gemini"), ("Outro", "Codeium")],
    "65": [("Copilot", "GitHub Copilot")],
    "66": [("OpenAI", "GPT-3.5 Turbo fine-tuned"), ("OpenAI", "GPT-4"), ("OpenAI", "ChatGPT (controle)")],
    "67": [("OpenAI", "ChatGPT")],
}

# Nível de versão (o melhor nível informado no artigo).
NIVEIS = {
    "A": "Snapshot datado (ex.: gpt-4-0613)",
    "B": "Identificador de modelo sem data (ex.: gpt-4o, gpt-3.5-turbo, gemini-2.5-flash, Llama 3 8B)",
    "C": "Só geração/produto (ex.: GPT-4, GPT-3.5, 'ChatGPT 3.5 gratuito')",
    "D": "Ferramenta nomeada, sem versão (ex.: 'ChatGPT', 'Copilot', 'Doubao')",
    "E": "Nem a ferramenta é nomeada",
}
VERSAO = {a: "D" for a in MODELOS}
for a in ["01", "02", "08", "25", "37", "46", "49", "57", "63"]:
    VERSAO[a] = "E"
VERSAO["56"] = "A"
for a in ["04", "22", "24", "26", "35", "36", "40", "41", "42", "48", "58", "66"]:
    VERSAO[a] = "B"
for a in ["12", "15", "16", "17", "21", "28", "31", "43", "47", "51", "52", "53", "60"]:
    VERSAO[a] = "C"
# Estudos que informam versão para uma ferramenta e não para outra(s) usada(s) no mesmo estudo
VERSAO_PARCIAL = ["22", "24", "53", "58", "60", "66"]

MODOS = {
    "IntDef": "Interface pronta indicada pelo estudo (ex.: ChatGPT na web, Copilot na IDE)",
    "IntAluno": "Interface pronta de escolha do aluno (uso espontâneo, levantado por survey/log)",
    "Ferr": "Ferramenta dos autores com a LLM via API ou modelo local, usada pelo aluno",
    "Bast": "Bastidores: professor/equipe usa a LLM para gerar material ou feedback; aluno não interage",
    "NI": "Não dá para saber como a LLM chegou ao aluno",
}
# artigo -> lista de (modo, grau de restrição da condição)
COND = {
    "01": [("Ferr", "restrito")], "02": [("NI", "orientado")], "03": [("Ferr", "restrito")],
    "04": [("Ferr", "restrito")], "05": [("IntDef", "livre"), ("IntDef", "orientado")],
    "06": [("IntDef", "livre")], "07": [("IntDef", "orientado"), ("IntDef", "livre")],
    "08": [("NI", "NÃO INFORMADO")], "09": [("Bast", "NÃO INFORMADO"), ("IntAluno", "NÃO INFORMADO")],
    "12": [("IntDef", "orientado")], "13": [("IntDef", "NÃO INFORMADO")],
    "14": [("IntDef", "orientado"), ("IntDef", "livre")], "15": [("IntDef", "orientado")],
    "16": [("IntDef", "livre")], "17": [("Ferr", "restrito")], "18": [("Ferr", "restrito")],
    "19": [("Bast", "restrito")], "20": [("IntDef", "orientado")], "21": [("IntDef", "livre")],
    "22": [("Ferr", "restrito"), ("IntAluno", "livre")], "23": [("Ferr", "restrito")],
    "24": [("Ferr", "restrito"), ("IntAluno", "livre")], "25": [("IntAluno", "orientado")],
    "26": [("Ferr", "restrito")], "27": [("IntDef", "orientado"), ("IntDef", "livre")],
    "28": [("Ferr", "restrito")], "29": [("Bast", "restrito")], "31": [("Ferr", "restrito")],
    "32": [("Bast", "restrito")], "33": [("IntDef", "orientado")], "34": [("IntDef", "orientado")],
    "35": [("IntDef", "livre")], "36": [("Ferr", "restrito")], "37": [("NI", "NÃO INFORMADO")],
    "38": [("IntAluno", "orientado")], "39": [("IntAluno", "NÃO INFORMADO")],
    "40": [("Ferr", "restrito")], "41": [("Ferr", "restrito")], "42": [("Bast", "NÃO SE APLICA")],
    "43": [("Ferr", "restrito")], "44": [("IntDef", "orientado")], "45": [("Bast", "restrito")],
    "46": [("Ferr", "restrito"), ("Ferr", "orientado")], "47": [("IntDef", "orientado")],
    "48": [("Ferr", "restrito")], "49": [("Bast", "NÃO INFORMADO"), ("IntAluno", "NÃO INFORMADO")],
    "50": [("IntDef", "orientado")], "51": [("Ferr", "restrito")], "52": [("Ferr", "restrito")],
    "53": [("IntDef", "orientado")], "54": [("Ferr", "restrito")],
    "55": [("Ferr", "restrito"), ("IntDef", "livre")], "56": [("Ferr", "restrito")],
    "57": [("IntAluno", "NÃO INFORMADO")], "58": [("Ferr", "restrito"), ("IntDef", "livre")],
    "59": [("IntDef", "livre")], "60": [("IntDef", "orientado"), ("IntAluno", "orientado")],
    "61": [("IntDef", "orientado")], "62": [("Ferr", "restrito")], "63": [("NI", "orientado")],
    "64": [("IntAluno", "NÃO INFORMADO")], "65": [("IntDef", "orientado")],
    "66": [("Ferr", "restrito"), ("IntDef", "NÃO INFORMADO")], "67": [("IntDef", "NÃO INFORMADO")],
}
# Por que o estudo tem mais de uma LLM
MULTI_MOTIVO = {
    "22": "ferramenta + baseline comercial", "24": "ferramenta + baseline comercial",
    "55": "ferramenta + baseline comercial", "58": "ferramenta + baseline comercial; funções diferentes no sistema",
    "66": "ferramenta + baseline comercial; funções diferentes no sistema",
    "42": "funções diferentes (geração de conteúdo)", "56": "funções diferentes no sistema",
    "39": "escolha dos alunos (levantamento)", "60": "escolha dos alunos (levantamento)",
    "64": "escolha dos alunos (levantamento)", "53": "duas ferramentas comerciais lado a lado",
}

# ---------------------------------------------------------------------------
def carregar():
    dados = {}
    for f in sorted(glob.glob(os.path.join(EXT, "*-extracao.json"))):
        j = json.load(open(f, encoding="utf-8"))
        dados[j["artigo"]] = j["campos"]
    return dados


def pct(n, N):
    return f"{100 * n / N:.1f}"


def tabela(titulo, cont, membros, N, ordem=None, rotulos=None):
    print(f"\n### {titulo}\n")
    print("| Categoria | n | % de N | Artigos |\n|---|---:|---:|---|")
    chaves = ordem or sorted(cont, key=lambda k: -cont[k])
    for k in chaves:
        if cont.get(k, 0) == 0:
            continue
        r = rotulos[k] if rotulos else k
        print(f"| {r} | {cont[k]} | {pct(cont[k], N)} | {', '.join(sorted(membros[k]))} |")


def main():
    d = carregar()
    arts = sorted(d)
    N = len(arts)
    assert N == 64, N
    assert set(arts) == set(MODELOS) == set(COND), set(arts) ^ set(MODELOS)

    # --- estados dos campos
    print("## Estados dos campos (N = %d)" % N)
    for campo in ["LLM utilizada", "Versão ou variante", "Grau de restrição", "Tarefa pedagógica"]:
        c = Counter(d[a][campo]["estado"] for a in arts)
        rev = [a for a in arts if "revisao" in d[a][campo] and d[a][campo]["revisao"].get("estado_anterior")]
        ni = sorted(a for a in arts if d[a][campo]["estado"] == "NÃO INFORMADO")
        print(f"- {campo}: {dict(c)} | NÃO INFORMADO: {', '.join(ni)} | revisados à mão: {', '.join(rev)}")

    # --- matriz de viabilidade
    rpn = {}
    for linha in open(MATRIZ, encoding="utf-8"):
        m = re.match(r"\|\s*(\d\d)\s*\|\s*([RPN—-])\s*\|", linha)
        if m and m.group(1) not in rpn:
            rpn[m.group(1)] = m.group(2)
    c = Counter(rpn[a] for a in arts)
    print(f"\n## Matriz de viabilidade QP1: {dict(c)}")
    for k in "RPN":
        print(f"  {k}: {', '.join(a for a in arts if rpn[a] == k)}")
    ni_llm = {a for a in arts if d[a]["LLM utilizada"]["estado"] == "NÃO INFORMADO"}
    print("  N na matriz mas LLM nomeada na extração:", sorted({a for a in arts if rpn[a] == "N"} - ni_llm))
    print("  LLM NÃO INFORMADO mas não-N na matriz:", sorted(ni_llm - {a for a in arts if rpn[a] == "N"}))

    # --- famílias (por artigo)
    fam_art = defaultdict(set)
    for a in arts:
        for fam, _ in MODELOS[a]:
            fam_art[fam].add(a)
    cont = {f: len(s) for f, s in fam_art.items()}
    tabela("Família de LLM por artigo (um artigo pode ter várias famílias)", cont, fam_art, N,
           ordem=list(FAMILIAS))
    print(f"\nSoma = {sum(cont.values())} (> 64 porque há artigos com mais de uma família)")
    so_openai = sorted(a for a in arts if {f for f, _ in MODELOS[a]} == {"OpenAI"})
    print(f"Só OpenAI: {len(so_openai)} ({pct(len(so_openai), N)}%)")
    alguma_openai = fam_art["OpenAI"] | fam_art["Copilot"]
    print(f"OpenAI ou Copilot (modelos da OpenAI por trás): {len(alguma_openai)}")
    nomeada = [a for a in arts if any(f != "NÃO INFORMADO" for f, _ in MODELOS[a])]
    print(f"Artigos com ao menos uma LLM nomeada: {len(nomeada)}")

    # --- ChatGPT sem versão vs modelos OpenAI identificados
    chat_sem = sorted(a for a in arts if VERSAO[a] == "D" and any(f == "OpenAI" for f, _ in MODELOS[a]))
    print(f"OpenAI citado só como 'ChatGPT' sem versão: {len(chat_sem)}: {', '.join(chat_sem)}")

    # --- modelos específicos (contagem de menções)
    mods = Counter()
    mods_art = defaultdict(set)
    for a in arts:
        for fam, m in MODELOS[a]:
            if fam == "NÃO INFORMADO":
                continue
            base = m
            for pad, rot in [(r"^ChatGPT$|^ChatGPT \(", "ChatGPT (sem versão)"),
                             (r"gpt-5-mini", "GPT-5-mini"), (r"^GPT-5$|^gpt-5$", "GPT-5"),
                             (r"4o|4\.0 Mini", "GPT-4o / 4o-mini"), (r"4\.1", "GPT-4.1"),
                             (r"GPT-4|gpt-4", "GPT-4"), (r"3\.5", "GPT-3.5 / 3.5-turbo"),
                             (r"GPT fine", "GPT (sem versão), fine-tuned")]:
                if re.search(pad, m):
                    base = rot
                    break
            mods_art[base].add(a)
    print("\n### Modelos/ferramentas citados (artigos por modelo)\n")
    print("| Modelo | n | Artigos |\n|---|---:|---|")
    for k in sorted(mods_art, key=lambda k: -len(mods_art[k])):
        print(f"| {k} | {len(mods_art[k])} | {', '.join(sorted(mods_art[k]))} |")

    # --- nível de versão
    niv = defaultdict(set)
    for a in arts:
        niv[VERSAO[a]].add(a)
    tabela("Nível de identificação da versão (melhor nível do artigo)",
           {k: len(v) for k, v in niv.items()}, niv, N, ordem=list(NIVEIS), rotulos=NIVEIS)
    ok_json = sorted(a for a in arts if d[a]["Versão ou variante"]["estado"] == "OK")
    assert set(ok_json) == niv["A"] | niv["B"] | niv["C"], set(ok_json) ^ (niv["A"] | niv["B"] | niv["C"])
    print(f"\nVersão OK no JSON = {len(ok_json)} = A+B+C (conferido)")
    print(f"Com versão para uma ferramenta e não para outra: {len(VERSAO_PARCIAL)}: {', '.join(VERSAO_PARCIAL)}")
    temp = sorted(a for a in arts if re.search(r"temperat", (d[a]["Versão ou variante"]["valor"] + d[a]["Versão ou variante"]["obs"]), re.I))
    print(f"Informam parâmetros (temperatura etc.) no campo de versão: {', '.join(temp)}")

    # --- versão por família
    print("\n### Nível de versão × família (artigos)\n")
    print("| Família | A | B | C | D | E |\n|---|---:|---:|---:|---:|---:|")
    for fam in FAMILIAS:
        linha = [len([a for a in fam_art[fam] if VERSAO[a] == n]) for n in "ABCDE"]
        if sum(linha):
            print(f"| {fam} | " + " | ".join(map(str, linha)) + " |")

    # --- modo de acesso
    modo_art = defaultdict(set)
    for a in arts:
        for m, _ in COND[a]:
            modo_art[m].add(a)
    tabela("Modo de acesso (um artigo pode ter mais de um, ex.: ferramenta + baseline)",
           {k: len(v) for k, v in modo_art.items()}, modo_art, N, ordem=list(MODOS), rotulos=MODOS)
    print(f"\nSoma = {sum(len(v) for v in modo_art.values())}")
    print("Ferramenta dos autores: família:", Counter(f for a in modo_art["Ferr"] for f in {x for x, _ in MODELOS[a]}))
    print("Ferramenta dos autores: nível de versão:", Counter(VERSAO[a] for a in modo_art["Ferr"]))
    uniao = modo_art["IntDef"] | modo_art["IntAluno"]
    print(f"Interface pronta (IntDef ∪ IntAluno): {len(uniao)} artigos ({pct(len(uniao), N)}%)")
    print("Interface pronta (IntDef ou IntAluno): nível de versão:",
          Counter(VERSAO[a] for a in modo_art["IntDef"] | modo_art["IntAluno"]))
    print("Bastidores: nível de versão:", Counter(VERSAO[a] for a in modo_art["Bast"]))

    # --- modo × grau (por condição)
    graus = ["livre", "orientado", "restrito", "NÃO INFORMADO", "NÃO SE APLICA"]
    mg = defaultdict(set)
    for a in arts:
        for m, g in COND[a]:
            mg[(m, g)].add(a)
    print("\n### Modo de acesso × grau de restrição (por condição; artigos)\n")
    print("| Modo | " + " | ".join(graus) + " |\n|---|" + "---|" * len(graus))
    for m in MODOS:
        cel = []
        for g in graus:
            s = mg.get((m, g), set())
            cel.append(f"{len(s)} ({', '.join(sorted(s))})" if s else "0")
        print(f"| {m} | " + " | ".join(cel) + " |")
    # grau no JSON por artigo
    print("\nGrau de restrição no JSON:", Counter(d[a]["Grau de restrição"]["valor"] for a in arts))

    # --- família × ano
    anos = sorted({d[a]["Ano"]["valor"] for a in arts})
    print("\n### Família × ano (artigos)\n")
    print("| Família | " + " | ".join(anos) + " | Total |\n|---|" + "---:|" * (len(anos) + 1))
    for fam in FAMILIAS:
        linha = [len([a for a in fam_art[fam] if d[a]["Ano"]["valor"] == y]) for y in anos]
        if sum(linha):
            print(f"| {fam} | " + " | ".join(map(str, linha)) + f" | {sum(linha)} |")
    tot = [len([a for a in arts if d[a]["Ano"]["valor"] == y]) for y in anos]
    print("| Artigos no ano | " + " | ".join(map(str, tot)) + f" | {sum(tot)} |")
    for y in anos:
        print(f"  {y}: " + ", ".join(f"{a}:{'/'.join(sorted({f for f, _ in MODELOS[a]}))}" for a in arts if d[a]["Ano"]["valor"] == y))

    # --- modelos por ano (geração)
    print("\n### Nível de versão × ano\n")
    print("| Nível | " + " | ".join(anos) + " |\n|---|" + "---:|" * len(anos))
    for n in "ABCDE":
        print(f"| {n} | " + " | ".join(str(len([a for a in niv[n] if d[a]['Ano']['valor'] == y])) for y in anos) + " |")
    print("\n### Modo de acesso × ano\n")
    print("| Modo | " + " | ".join(anos) + " |\n|---|" + "---:|" * len(anos))
    for m in MODOS:
        print(f"| {m} | " + " | ".join(str(len([a for a in modo_art[m] if d[a]['Ano']['valor'] == y])) for y in anos) + " |")

    # --- estudos com mais de uma LLM
    multi = [a for a in arts if len([1 for f, _ in MODELOS[a] if f != "NÃO INFORMADO"]) > 1]
    print(f"\n### Estudos com mais de uma LLM nomeada: {len(multi)}\n")
    print("| Artigo | Modelos | Famílias | Motivo |\n|---|---|---|---|")
    for a in multi:
        print(f"| {a} | {'; '.join(m for _, m in MODELOS[a])} | {len({f for f, _ in MODELOS[a]})} | {MULTI_MOTIVO.get(a, '?')} |")
    multifam = [a for a in arts if len({f for f, _ in MODELOS[a] if f != "NÃO INFORMADO"}) > 1]
    print(f"Mais de uma família: {len(multifam)}: {', '.join(multifam)}")

    # --- tipo de estudo das NI
    print("\nTipo de estudo dos artigos sem LLM nomeada:",
          {a: d[a]["Tipo de estudo"]["valor"] for a in sorted(ni_llm)})
    print("Tarefa pedagógica dos Bastidores:", {a: d[a]["Tarefa pedagógica"]["valor"][:90] for a in sorted(modo_art["Bast"])})

    # --- CSV de codificação
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "QP1-codificacao.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["artigo", "campo", "valor_original", "categoria"])
        for a in arts:
            llm = d[a]["LLM utilizada"]["valor"]
            for fam, m in MODELOS[a]:
                w.writerow([a, "LLM utilizada", llm, f"{fam} [{m}]"])
            w.writerow([a, "Versão ou variante", d[a]["Versão ou variante"]["valor"],
                        f"{VERSAO[a]} - {NIVEIS[VERSAO[a]]}" + (" (versão parcial)" if a in VERSAO_PARCIAL else "")])
            for m, g in COND[a]:
                w.writerow([a, "Modo de acesso (derivado de LLM, Grau de restrição e Tarefa)",
                            d[a]["Grau de restrição"]["valor"], f"{m} - {MODOS[m]} | grau da condição: {g}"])
    print("\nGravado:", os.path.join(OUT, "QP1-codificacao.csv"))


if __name__ == "__main__":
    main()
