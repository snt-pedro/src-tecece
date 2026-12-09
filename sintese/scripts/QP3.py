# -*- coding: utf-8 -*-
"""QP3 — Quais benefícios e limitações são reportados?

Lê os 64 JSONs de extracao, quebra `Benefícios reportados` e
`Limitações reportadas` em itens (separador ';' fora de parênteses), lê a
etiqueta do extrator de cada item, atribui temas por regras de palavras-chave
(com correções manuais em OVR_*), grava sintese/QP3-codificacao.csv
e imprime todas as tabelas usadas em QP3-sintese.md.

Uso (na raiz do projeto):  python sintese/scripts/QP3.py
"""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EXTR = os.path.join(ROOT, "extracao")
OUT_CSV = os.path.join(ROOT, "sintese", "QP3-codificacao.csv")
N = 64

# ------------------------------------------------------------------ leitura
ART = {}
for f in sorted(glob.glob(os.path.join(EXTR, "*-extracao.json"))):
    d = json.load(open(f, encoding="utf-8"))
    ART[d["artigo"]] = d["campos"]
assert len(ART) == N, len(ART)


def split_items(s):
    """Quebra em ';' fora de parênteses/colchetes."""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if ch == ";" and depth == 0:
            out.append(cur.strip()); cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return [x for x in out if x]


TAG = re.compile(r"^\[([^\]]+)\]\s*(.*)$", re.S)


def tagged(s):
    """Lista de (etiqueta, texto); item sem etiqueta herda a anterior."""
    res, last = [], ""
    for it in split_items(s):
        m = TAG.match(it)
        if m:
            last = m.group(1).strip()
            res.append((last, m.group(2).strip(), True))
        else:
            res.append((last, it, False))
    return res


# ------------------------------------------------------- natureza do benefício
NAT = {"MED": "[medido]", "PER": "[percebido] (participantes: alunos, professores, especialistas)",
       "AUT": "afirmado/interpretado pelos autores, sem dado próprio"}


def natureza(tag):
    t = tag.lower()
    if t.startswith("medido") or t == "observado":
        return "MED"
    if t.startswith("percebido"):
        if "autores" in t or "hipotético" in t or "interpretado" in t:
            return "AUT"
        return "PER"
    return "AUT"  # interpretação dos autores, declarado, conclusão, recomendação, técnico...


# --------------------------------------------------------- temas de benefício
BEN = {
    "DES": "Aprendizagem e desempenho (pós-teste, prova, nota, conhecimento, habilidades, HOTS/PC, compreensão)",
    "TAR": "Eficiência e êxito na tarefa feita com a LLM (tempo, conclusão, acertos, menos erros, qualidade do produto)",
    "MOT": "Motivação, engajamento, interesse e satisfação",
    "AEF": "Autoeficácia e confiança",
    "CAR": "Menos carga cognitiva, frustração, ansiedade ou medo de perguntar",
    "APO": "Qualidade do apoio: feedback/resposta imediata, disponível 24/7, explicações claras e personalizadas",
    "AUT": "Autonomia, autorregulação, metacognição e reflexão",
    "PRO": "Ganhos para o professor/instituição (menos carga docente, materiais, escalabilidade, custo)",
    "USO": "Utilidade, usabilidade, aceitação e intenção de uso; precisão técnica da ferramenta",
    "OUT": "Outros (criatividade, colaboração, equidade, perfis de uso, prompting)",
}
RB = [
    ("PRO", r"professor|instrutor|docente|monitores|carga do professor|carga docente|materiais curriculares|escalabil|baixo custo|custo|criação de (testes|questões|dicas)|economia de tempo na criação"),
    ("AEF", r"autoeficácia|confiança|confiante"),
    ("CAR", r"carga cognitiva|carga mental|esforço mental|frustra|ansiedade|medo|pressão|estress|sem julgamento|perguntas 'bobas'"),
    ("MOT", r"motiva|engaj|interesse|satisfa|entusiasmo|flow|fluxo|curiosidade|presença social|necessidades psicológicas"),
    ("AUT", r"autonomia|autônom|autodirigid|autorregula|\bsrl\b|metacogn|reflex|refletir|pensar mais|regulação|autoaprendizagem|perfis de interação|mudança significativa nos perfis"),
    ("APO", r"imediat|instant|tempo real|24/7|sempre disponível|disponibilidade 24|respostas rápidas|resposta rápida|rapidez|explicaç|feedback|dicas|exemplos|personaliza|esclarec|tutor|companheiro|aponta erros|identificação rápida de erros|correção de erros|corrigir erros|ponto de partida|ideias"),
    ("USO", r"usabilidade|utilidade|útil|úteis|facilidade|fácil|fáceis|intenção|continuar usando|usar no futuro|pretendem usar|preferiram|prefer|aceitação|precisão (das dicas|0)|acurácia|disponibilidade|alucinaç|sus\b|tam\b|confiável|percebido como mais engajante"),
    ("DES", r"pós-teste|pos-teste|pré.{0,4}pós|prova|exam|quiz|\bnotas?\b|conhecimento|ganho|aprendizagem|aprendizado|habilidade|proficiência|compreens|pensamento|hots|resolução de problemas|decomposição|lógica|desempenho|taxa (média )?de sucesso|aprovad|pc total|competênc|assimilar|ct |code smells|refatora|boas práticas|sintaxe|nomes de variáveis|legibilidade"),
    ("TAR", r"tempo|conclu|complet|submiss|erros|acerto|execut|eficiência|agiliz|rápid|tarefa|correção|corretas|projetos?|qualidade de código|qualidade do código|pontuação|resolv"),
    ("OUT", r"criativ|colabora|equidade|inclusiv|lacunas|prompt|perfis|comportament|originalidade|ordem superior|diversas|variedade|pares"),
]
# correções manuais: (artigo, campo, índice do item) -> lista de temas
OVR_B = {
    ("02", 0): ["TAR"], ("02", 3): ["CAR", "MOT"], ("02", 4): ["MOT"],
    ("03", 2): ["DES"], ("03", 4): ["AUT"], ("03", 5): ["CAR"], ("03", 6): ["CAR", "MOT"],
    ("04", 0): ["TAR"], ("04", 1): ["TAR"], ("04", 2): ["OUT"], ("04", 3): ["USO"], ("04", 4): ["APO"], ("04", 5): ["MOT", "AUT"], ("04", 6): ["PRO"],
    ("07", 2): ["DES"], ("08", 0): ["DES"], ("12", 0): ["DES"], ("28", 0): ["DES"], ("55", 3): ["DES"],
    ("60", 7): ["TAR"], ("60", 8): ["TAR"],
    ("05", 0): ["DES", "OUT"], ("05", 1): ["OUT"], ("05", 2): ["OUT"],
    ("06", 0): ["TAR", "OUT"], ("06", 1): ["TAR"], ("06", 2): ["TAR", "OUT"], ("06", 3): ["MOT", "OUT"],
    ("09", 0): ["DES"], ("09", 1): ["OUT"], ("09", 2): ["APO"],
    ("12", 2): ["TAR"], ("12", 5): ["USO"], ("12", 6): ["OUT"],
    ("13", 0): ["TAR"], ("13", 1): ["TAR"], ("13", 2): ["DES"], ("13", 3): ["USO"],
    ("14", 0): ["TAR"], ("14", 1): ["TAR"], ("14", 2): ["TAR"], ("14", 3): ["AEF", "APO"], ("14", 4): ["APO"], ("14", 5): ["USO"],
    ("16", 3): ["APO", "USO"], ("16", 4): ["APO"],
    ("17", 0): ["MOT"], ("17", 1): ["DES"], ("17", 2): ["USO"], ("17", 3): ["USO"], ("17", 4): ["AUT"], ("17", 5): ["APO"], ("17", 6): ["AUT", "APO"], ("17", 7): ["AEF"],
    ("19", 0): ["APO"], ("19", 1): ["APO"], ("19", 2): ["APO"], ("19", 3): ["AUT", "OUT"], ("19", 4): ["PRO"],
    ("21", 0): ["DES"], ("21", 1): ["APO"], ("21", 2): ["USO"], ("21", 3): ["APO"], ("21", 4): ["DES"], ("21", 5): ["APO"],
    ("22", 0): ["DES"], ("22", 1): ["DES", "AEF"], ("22", 2): ["MOT", "USO", "AUT"], ("22", 3): ["OUT"], ("22", 4): ["USO"],
    ("23", 0): ["TAR"], ("23", 1): ["DES"], ("23", 2): ["APO"], ("23", 3): ["MOT"], ("23", 4): ["CAR", "MOT"],
    ("24", 0): ["DES"], ("24", 1): ["TAR"], ("24", 2): ["APO"], ("24", 3): ["MOT"], ("24", 4): ["APO", "USO"], ("24", 5): ["MOT"], ("24", 6): ["CAR"], ("24", 7): ["USO"],
    ("25", 0): ["APO"], ("25", 1): ["APO"], ("25", 2): ["APO"], ("25", 3): ["APO"], ("25", 4): ["APO"], ("25", 5): ["APO", "CAR"], ("25", 6): ["USO"], ("25", 7): ["TAR", "MOT"], ("25", 8): ["AUT"],
    ("26", 2): ["APO", "MOT"], ("26", 3): ["DES"], ("26", 4): ["DES"], ("26", 5): ["MOT"], ("26", 6): ["CAR"],
    ("27", 1): ["TAR"], ("27", 2): ["TAR", "DES"], ("27", 4): ["USO"], ("27", 5): ["APO"], ("27", 6): ["AUT"], ("27", 7): ["APO", "MOT"], ("27", 8): ["OUT"],
    ("28", 1): ["DES"], ("28", 2): ["USO"], ("28", 3): ["USO"], ("28", 4): ["USO", "APO"], ("28", 5): ["DES"], ("28", 6): ["AUT"], ("28", 7): ["PRO"], ("28", 8): ["PRO"],
    ("29", 0): ["TAR"], ("29", 1): ["TAR"], ("29", 2): ["DES"], ("29", 3): ["USO"], ("29", 4): ["CAR", "MOT"], ("29", 5): ["PRO"],
    ("31", 0): ["TAR"], ("31", 1): ["TAR"], ("31", 2): ["TAR"], ("31", 3): ["TAR"], ("31", 4): ["USO"], ("31", 5): ["USO"], ("31", 6): ["APO"],
    ("32", 0): ["USO"], ("32", 1): ["PRO"], ("32", 2): ["USO"], ("32", 3): ["USO"], ("32", 4): ["USO"], ("32", 5): ["USO"], ("32", 6): ["TAR"], ("32", 7): ["TAR"], ("32", 8): ["TAR"], ("32", 9): ["USO"],
    ("33", 3): ["USO"], ("33", 4): ["DES"], ("33", 5): ["OUT"], ("33", 6): ["OUT"],
    ("34", 0): ["USO"], ("34", 1): ["APO"], ("34", 2): ["CAR"], ("34", 3): ["CAR"], ("34", 4): ["DES"],
    ("35", 0): ["TAR"], ("35", 1): ["TAR"], ("35", 2): ["DES"], ("35", 3): ["USO", "TAR"], ("35", 4): ["APO"], ("35", 5): ["USO"], ("35", 6): ["AEF"],
    ("36", 0): ["OUT"], ("36", 1): ["APO", "AUT"], ("36", 2): ["AUT"], ("36", 3): ["AUT"],
    ("37", 0): ["TAR"], ("37", 1): ["TAR", "AUT"], ("37", 2): ["USO"], ("37", 3): ["AEF"], ("37", 4): ["APO", "MOT"], ("37", 5): ["CAR"],
    ("38", 0): ["USO"], ("38", 1): ["APO"], ("38", 2): ["TAR"], ("38", 3): ["CAR", "OUT"],
    ("39", 0): ["TAR"], ("39", 1): ["TAR"], ("39", 2): ["TAR"], ("39", 3): ["USO"],
    ("40", 0): ["TAR"], ("40", 1): ["OUT"], ("40", 2): ["AUT"], ("40", 3): ["OUT"],
    ("41", 0): ["DES"], ("41", 1): ["DES"], ("41", 2): ["DES"], ("41", 3): ["MOT", "USO"], ("41", 4): ["USO"], ("41", 5): ["USO"], ("41", 6): ["PRO"],
    ("42", 3): ["USO"], ("42", 4): ["MOT"], ("42", 5): ["PRO"],
    ("43", 4): ["APO", "AEF"], ("43", 5): ["OUT"],
    ("44", 5): ["APO"], ("44", 6): ["APO"], ("44", 7): ["TAR"],
    ("45", 0): ["TAR"], ("45", 1): ["TAR"], ("45", 2): ["TAR"], ("45", 3): ["TAR"], ("45", 4): ["TAR"], ("45", 5): ["PRO", "AUT"], ("45", 6): ["OUT"],
    ("46", 2): ["DES"], ("46", 3): ["DES"], ("46", 4): ["AEF"], ("46", 5): ["MOT"], ("46", 6): ["OUT"], ("46", 7): ["PRO"],
    ("47", 0): ["TAR"], ("47", 1): ["APO"], ("47", 2): ["APO"], ("47", 3): ["APO"], ("47", 4): ["USO"],
    ("48", 2): ["USO"], ("48", 3): ["MOT"], ("48", 4): ["PRO"], ("48", 5): ["PRO"],
    ("49", 0): ["USO"], ("49", 1): ["DES"], ("49", 2): ["OUT"], ("49", 3): ["USO"], ("49", 4): ["OUT"],
    ("50", 0): ["TAR"], ("50", 1): ["TAR"], ("50", 2): ["APO"], ("50", 3): ["MOT", "AUT"], ("50", 4): ["OUT"],
    ("51", 0): ["TAR"], ("51", 1): ["USO"], ("51", 2): ["OUT"], ("51", 3): ["MOT"], ("51", 4): ["PRO"], ("51", 5): ["APO"],
    ("52", 1): ["TAR"], ("52", 3): ["AUT"], ("52", 4): ["DES"], ("52", 5): ["AUT"],
    ("53", 0): ["TAR"], ("53", 1): ["TAR"], ("53", 2): ["TAR", "DES"], ("53", 3): ["APO"], ("53", 4): ["APO"], ("53", 5): ["APO"],
    ("54", 0): ["AEF"], ("54", 1): ["DES"], ("54", 2): ["TAR"], ("54", 3): ["APO"],
    ("55", 4): ["AUT"], ("55", 5): ["DES", "OUT"], ("55", 6): ["AUT"],
    ("56", 0): ["TAR"], ("56", 1): ["TAR", "OUT"], ("56", 2): ["TAR"], ("56", 3): ["TAR"], ("56", 4): ["USO", "OUT"], ("56", 5): ["DES"], ("56", 6): ["APO"], ("56", 7): ["USO", "CAR", "PRO"],
    ("57", 0): ["USO"], ("57", 1): ["DES"],
    ("58", 0): ["MOT"], ("58", 1): ["USO"], ("58", 2): ["DES"], ("58", 3): ["USO"], ("58", 4): ["OUT"],
    ("59", 0): ["TAR"], ("59", 1): ["DES"], ("59", 2): ["TAR"], ("59", 3): ["USO"],
    ("60", 0): ["DES"], ("60", 1): ["APO"], ("60", 2): ["TAR"], ("60", 3): ["TAR"], ("60", 4): ["DES"], ("60", 5): ["AUT"], ("60", 6): ["TAR"],
    ("61", 0): ["APO"], ("61", 1): ["USO"], ("61", 2): ["USO"],
    ("62", 0): ["DES"], ("62", 1): ["MOT"], ("62", 2): ["MOT", "AUT"], ("62", 3): ["DES"], ("62", 4): ["MOT", "OUT"], ("62", 5): ["AEF"], ("62", 6): ["AUT"], ("62", 7): ["CAR"], ("62", 8): ["MOT"],
    ("63", 0): ["MOT"], ("63", 1): ["CAR", "AEF"], ("63", 2): ["OUT", "AUT"], ("63", 3): ["OUT"], ("63", 4): ["DES"],
    ("64", 0): ["DES"], ("64", 1): ["USO"], ("64", 2): ["AUT"], ("64", 3): ["APO"], ("64", 4): ["OUT"],
    ("65", 0): ["TAR"], ("65", 1): ["TAR"], ("65", 2): ["USO", "TAR"], ("65", 3): ["TAR"], ("65", 4): ["OUT"],
    ("66", 0): ["TAR"], ("66", 1): ["TAR"], ("66", 2): ["TAR"], ("66", 3): ["TAR"], ("66", 4): ["DES"], ("66", 5): ["USO", "MOT"], ("66", 6): ["AEF", "DES"], ("66", 7): ["PRO"], ("66", 8): ["USO"],
    ("67", 0): ["DES"], ("67", 1): ["TAR"], ("67", 2): ["APO"], ("67", 3): ["APO"], ("67", 4): ["APO"], ("67", 5): ["DES"],
    ("01", 3): ["APO", "CAR"],
    ("07", 3): ["MOT", "AUT"], ("07", 4): ["APO", "OUT"],
    ("08", 3): ["DES"],
    ("15", 3): ["MOT", "CAR"], ("15", 4): ["AUT"],
    ("16", 0): ["DES"], ("16", 1): ["DES"], ("16", 2): ["USO", "MOT"],
    ("18", 1): ["APO"],
    ("20", 1): ["AUT"], ("20", 2): ["DES"],
    ("42", 0): ["DES"], ("42", 1): ["DES"], ("42", 2): ["DES"],
    ("43", 0): ["DES"], ("43", 1): ["DES", "OUT"], ("43", 2): ["DES"], ("43", 3): ["AEF"],
    ("44", 0): ["CAR"], ("44", 1): ["CAR"], ("44", 2): ["CAR"], ("44", 3): ["AEF"], ("44", 4): ["CAR", "AEF"],
}
# itens sem etiqueta própria que herdariam [percebido], mas o texto diz que é afirmação dos autores
OVR_N = {("02", 3): "AUT", ("02", 4): "AUT", ("37", 5): "AUT"}

# ------------------------------------------------------- temas de limitação
LIM = {
    "LLM": {
        "ERR": "Erros, imprecisão, alucinação, código incorreto ou com bugs",
        "CPX": "Falha em tarefas complexas, avançadas ou de domínio específico",
        "INA": "Resposta pedagogicamente inadequada: solução pronta, além do nível/conteúdo do curso, longa ou confusa demais",
        "CTX": "Inconsistência, falta de contexto/memória, não se adapta ao aluno",
        "INF": "Custo, latência, recursos, dependência de modelo pago ou de plataforma",
        "ETI": "Vieses, privacidade, ética e transparência",
        "OUT": "Outras",
    },
    "estudantes": {
        "DEP": "Dependência excessiva, uso passivo/acrítico, menos esforço ou pensamento crítico",
        "VER": "Dificuldade de entender, verificar ou corrigir o código/resposta da LLM",
        "HAB": "Falta de habilidade para usar a LLM (prompts, digitação, precisa de treino)",
        "NEG": "Efeito negativo observado no desempenho ou na aprendizagem (prova pior, iniciantes piores, sem compreensão)",
        "INT": "Integridade acadêmica: cola, plágio, mau uso",
        "AFE": "Carga, esforço, frustração, ansiedade ou confiança menor",
        "SOC": "Menos colaboração, comunicação, criatividade ou contato humano",
        "OUT": "Outras",
    },
    "estudo": {
        "AMO": "Amostra pequena ou de conveniência",
        "GEN": "Contexto único: uma instituição, curso, linguagem, país ou ferramenta (generalização)",
        "DUR": "Curta duração; sem efeito de longo prazo, retenção ou transferência",
        "DES": "Desenho fraco: sem grupo controle, sem randomização, sem pré-teste, causalidade não estabelecida, confundidores",
        "MED": "Medida fraca: autorrelato, instrumento pouco confiável ou pouco sensível, avaliação limitada",
        "VAR": "Variáveis não controladas ou não analisadas (conhecimento prévio, demografia, gênero, uso real da LLM)",
        "PRE": "Resultados preliminares, parciais ou não significativos",
        "NOV": "Efeito novidade",
        "OUT": "Outras",
    },
}
RL = {
    "LLM": [
        ("INF", r"custo|pag[oa]s?\b|latência|lentidão|instabilidade|instável|recursos computacionais|servidor|proprietário|open source|velocidade|colab|plataforma|compatibilidade|esperar resposta"),
        ("ETI", r"vies|viés|vieses|privacidade|étic|black-box|transparência|desonestidade"),
        ("CPX", r"complex|avançad|incomu|domínio|especializ|fsp|icpc|paradigma|abstrat|algoritmos avançados|blocos|imagens|capturas|uml|não textuais|percepção visual|caminho mínimo"),
        ("INA", r"solu(ção|ções) diret|respostas? diret|reescreve o código|dicas excessiv|longa|detalhad|além do|fora do|não visto|excesso de informação|confus|difíceis de|difícil|simplificad|objetivo|convergente|nível do aluno|ao nível|complicad|implementação direta|resolver quase todas"),
        ("CTX", r"inconsist|aleatori|reprodut|consistência|contexto|memória|stateless|ajust|mudam quando|genéric|irrelevant|não entende|compreensão contextual|depende das capacidades"),
        ("ERR", r"erro|incorret|imprecis|impreci|alucin|ilus|bug|errad|confiável|confiabilidade|precisão|não execut|enganos|desinforma|falhou|falha|não atende|desalinhad|plausível|insuficientes"),
    ],
    "estudantes": [
        ("INT", r"plágio|cola\b|cheating|trapaça|integridade|mau uso|enganar|malicioso|uso inadequado em avaliações"),
        ("NEG", r"desempenho (significativamente )?(pior|menor)|pior desempenho|desempenho pior|compreensão (fraca|pior)|sem compreender|sem compreensão|não melhor|não melhora|competency hollowing|reprova|menor experiência de fluxo|prejudicaram|não se benefici|correlacionada a menor desempenho|ganhos conceituais não uniformes"),
        ("DEP", r"dependên|depend|over-?reliance|overtrust|passiv|acrític|sem verifica|sem crítica|pensamento crítico|esforço cognitivo|pensamento independente|copiar|answer getting|preguiça|atalho|pular|procrastina|tiram o processo|exploração|sem compreens|aceita|acreditar em tudo|reduzir habilidades|superficial|uso da ia antes"),
        ("VER", r"verific|entender o código|entender ou integrar|avaliar se|avaliar e corrigir|corrigir equívocos|validação|não entender|não conseguir"),
        ("HAB", r"prompt|digita|treinamento|habilidade para usar|habilidade de usar|ajuda para usar|orientação|estratégias de uso|descrever a tarefa|pedir ajuda|ensino explícito|experiência com a linguagem|habilidades básicas"),
        ("AFE", r"carga|esforço|frustra|ansiedade|confiança|autoconfiança|insegurança|confusão|pressão|desistiu|perda de interesse|autoeficácia|estigma|atribuição do sucesso|distração"),
        ("SOC", r"criativ|colabora|comunicação|interação física|orientação humana|soft skills|pares|equipe"),
    ],
    "estudo": [
        ("NOV", r"novidade"),
        ("DUR", r"duração|curto prazo|longo prazo|longitudinal|retenção|transfer|semanas|sessão|semestre|curta exposição|um só semestre|ao longo do tempo|janela de observação|dois pontos"),
        ("AMO", r"amostra|n ?= ?\d|participantes|entrevistados|grupos experimentais pequenos|pequena escala|conveniência|escala"),
        ("GEN", r"única|único|uma universidade|um curso|generaliz|contexto|escopo|apenas (um|dois|python|java)|foco em|restrit|python|java|c\+\+|scratch|país|apenas llms|resultados restritos|só suporta|faixa etária|uma faculdade|chatgpt|tipo de problema|tarefa"),
        ("DES", r"controle|randomiz|aleatória|causal|pré/pós|pré e pós|confund|isola|turmas intactas|coorte|efeito do professor|teaching-effect|comparação|baseline|autosseleção|não isolando|definicional|reatividade|mesmos itens|transferência de aprendizagem"),
        ("MED", r"autorrelat|autorrelato|questionário|instrumento|confiabilidade|alfa|rubrica|escala|múltipla escolha|medir|captar|sensível|critérios|proxies|codificação|subjetiv|survey|enquadramento|teto|validade|avaliação|avaliações|tradu"),
        ("VAR", r"gênero|demogr|experiência prévia|conhecimento prévio|habilidade|variáveis|outros recursos|uso de gpt-4|controlad|não controlaram|características|diferenças culturais|background|socioecon|prompts|logs|dados de processo|interação"),
        ("PRE", r"preliminar|parcia|andamento|piloto|significativ|tentativa inicial|não se traduzem|exploratório|iniciais"),
    ],
}
# correções manuais de limitações: (artigo, índice) -> (grupo, [temas])
OVR_L = {
    ("01", 0): ("estudo", ["NOV"]), ("01", 1): ("estudo", ["GEN"]), ("01", 2): ("estudo", ["DUR"]),
    ("02", 0): ("estudo", ["GEN", "DES", "PRE"]), ("02", 1): ("estudo", ["DES"]), ("02", 2): ("estudo", ["DUR"]), ("02", 3): ("estudo", ["MED"]),
    ("03", 2): ("estudo", ["MED"]), ("03", 3): ("estudo", ["OUT"]), ("03", 5): ("estudo", ["PRE"]), ("03", 6): ("estudo", ["PRE"]),
    ("04", 4): ("estudantes", ["SOC"]), ("04", 5): ("estudo", ["MED"]), ("04", 6): ("estudo", ["MED"]),
    ("05", 0): ("estudo", ["VAR"]), ("05", 1): ("estudo", ["MED"]), ("05", 2): ("estudo", ["GEN"]),
    ("06", 1): ("LLM", ["CPX"]), ("06", 5): ("estudo", ["GEN"]), ("06", 6): ("estudo", ["VAR"]), ("06", 7): ("estudo", ["AMO"]), ("06", 8): ("estudo", ["DES"]), ("06", 9): ("estudo", ["VAR"]), ("06", 10): ("estudo", ["DUR"]),
    ("07", 0): ("estudo", ["MED"]), ("07", 1): ("estudo", ["GEN"]), ("07", 2): ("estudo", ["MED"]), ("07", 3): ("estudo", ["DUR"]), ("07", 4): ("LLM", ["ERR", "ETI"]), ("07", 5): ("estudo", ["PRE"]),
    ("08", 0): ("estudo", ["AMO", "GEN"]), ("08", 1): ("estudo", ["VAR"]), ("08", 2): ("estudo", ["MED"]),
    ("09", 4): ("estudo", ["VAR"]), ("09", 5): ("estudo", ["MED"]),
    ("12", 0): ("estudo", ["GEN"]), ("12", 4): ("LLM", ["OUT"]), ("12", 7): ("estudantes", ["OUT"]), ("12", 8): ("estudantes", ["INT"]), ("12", 9): ("LLM", ["OUT"]),
    ("13", 2): ("estudantes", ["NEG"]), ("13", 3): ("estudo", ["DES", "VAR"]), ("13", 6): ("estudo", ["OUT"]), ("13", 7): ("estudo", ["DUR"]),
    ("14", 1): ("estudantes", ["DEP", "VER"]), ("14", 3): ("estudantes", ["VER", "AFE"]), ("14", 4): ("LLM", ["INA"]), ("14", 5): ("LLM", ["INA"]),
    ("14", 9): ("estudo", ["VAR"]), ("14", 10): ("estudo", ["GEN"]), ("14", 11): ("estudo", ["OUT"]), ("14", 12): ("estudo", ["DES"]), ("14", 13): ("estudo", ["GEN"]),
    ("15", 3): ("estudo", ["PRE"]), ("15", 4): ("estudo", ["VAR"]), ("15", 5): ("estudo", ["GEN", "DES"]), ("15", 6): ("estudo", ["VAR"]), ("15", 7): ("estudo", ["MED"]), ("15", 8): ("estudo", ["DUR"]),
    ("16", 1): ("LLM", ["ERR"]), ("16", 2): ("estudo", ["AMO", "GEN"]), ("16", 3): ("estudo", ["OUT"]), ("16", 4): ("estudo", ["DES"]), ("16", 5): ("estudo", ["GEN"]),
    ("17", 4): ("LLM", ["OUT"]), ("17", 5): ("estudantes", ["VER"]), ("17", 6): ("estudantes", ["AFE"]), ("17", 7): ("estudo", ["AMO", "GEN"]), ("17", 9): ("estudo", ["DES"]),
    ("18", 3): ("estudo", ["PRE"]),
    ("19", 2): ("LLM", ["INA"]), ("19", 3): ("LLM", ["OUT"]), ("19", 4): ("estudo", ["OUT"]), ("19", 5): ("estudo", ["VAR"]), ("19", 6): ("estudo", ["OUT"]), ("19", 7): ("estudo", ["GEN"]),
    ("20", 0): ("estudo", ["AMO", "GEN"]), ("20", 2): ("estudo", ["MED"]), ("20", 3): ("LLM", ["CTX"]), ("20", 4): ("estudantes", ["SOC"]),
    ("21", 0): ("estudo", ["DES"]), ("21", 1): ("estudo", ["MED"]), ("21", 2): ("estudo", ["GEN"]), ("21", 3): ("estudo", ["VAR"]), ("21", 4): ("estudo", ["OUT"]), ("21", 5): ("estudo", ["VAR"]), ("21", 6): ("estudo", ["MED"]), ("21", 7): ("estudo", ["OUT"]), ("21", 8): ("LLM", ["INA"]), ("21", 9): ("LLM", ["CPX"]), ("21", 10): ("estudantes", ["DEP"]),
    ("22", 0): ("LLM", ["ERR"]), ("22", 1): ("LLM", ["ERR"]), ("22", 2): ("LLM", ["CTX"]), ("22", 3): ("LLM", ["ERR"]), ("22", 4): ("estudantes", ["AFE"]), ("22", 5): ("estudo", ["GEN"]), ("22", 6): ("estudo", ["DUR"]), ("22", 7): ("estudo", ["DES"]), ("22", 8): ("estudo", ["MED"]),
    ("23", 0): ("LLM", ["INF"]), ("23", 1): ("LLM", ["OUT"]), ("23", 2): ("LLM", ["CPX"]),
    ("24", 0): ("LLM", ["INA"]), ("24", 1): ("LLM", ["ERR", "CPX"]), ("24", 2): ("estudantes", ["DEP"]), ("24", 3): ("estudantes", ["VER"]), ("24", 4): ("estudantes", ["SOC"]), ("24", 5): ("estudo", ["AMO", "GEN"]), ("24", 6): ("estudo", ["GEN"]), ("24", 7): ("estudo", ["MED"]), ("24", 8): ("estudo", ["DUR"]), ("24", 9): ("estudo", ["MED"]),
    ("25", 2): ("LLM", ["CTX"]), ("25", 3): ("LLM", ["INA"]), ("25", 4): ("LLM", ["INF"]), ("25", 5): ("LLM", ["INF"]), ("25", 9): ("estudantes", ["NEG"]), ("25", 10): ("estudantes", ["DEP"]), ("25", 11): ("estudantes", ["AFE"]), ("25", 12): ("estudo", ["GEN"]), ("25", 13): ("estudo", ["VAR"]), ("25", 14): ("estudo", ["AMO"]), ("25", 15): ("estudo", ["MED"]), ("25", 16): ("estudo", ["MED"]),
    ("26", 0): ("LLM", ["CTX", "ERR"]), ("26", 1): ("LLM", ["INA"]), ("26", 2): ("estudantes", ["DEP"]), ("26", 3): ("estudantes", ["HAB"]), ("26", 4): ("LLM", ["INF", "INA"]), ("26", 5): ("estudo", ["VAR"]), ("26", 9): ("estudo", ["GEN"]), ("26", 10): ("estudo", ["PRE"]),
    ("27", 0): ("estudo", ["VAR"]), ("27", 1): ("estudo", ["VAR"]), ("27", 3): ("estudo", ["VAR"]), ("27", 4): ("estudo", ["MED"]), ("27", 6): ("LLM", ["CTX"]), ("27", 7): ("estudantes", ["HAB"]),
    ("28", 0): ("estudo", ["AMO"]), ("28", 1): ("estudo", ["PRE"]), ("28", 2): ("estudo", ["MED"]), ("28", 3): ("estudo", ["VAR"]), ("28", 4): ("estudo", ["VAR"]), ("28", 5): ("LLM", ["CTX"]), ("28", 6): ("LLM", ["ERR"]), ("28", 7): ("LLM", ["INF"]), ("28", 8): ("estudo", ["OUT"]),
    ("29", 0): ("LLM", ["CTX"]), ("29", 1): ("LLM", ["INA"]), ("29", 2): ("estudantes", ["DEP"]), ("29", 3): ("estudo", ["GEN", "AMO"]), ("29", 4): ("estudo", ["MED"]), ("29", 5): ("estudo", ["OUT"]), ("29", 6): ("estudo", ["PRE"]),
    ("31", 0): ("LLM", ["CTX"]), ("31", 1): ("LLM", ["CTX"]), ("31", 2): ("estudo", ["VAR"]), ("31", 3): ("estudo", ["AMO"]), ("31", 4): ("estudo", ["MED"]), ("31", 5): ("estudantes", ["AFE"]),
    ("32", 1): ("LLM", ["CPX"]), ("32", 2): ("LLM", ["ETI"]), ("32", 3): ("estudo", ["PRE"]),
    ("33", 0): ("estudo", ["AMO"]), ("33", 1): ("estudo", ["PRE"]), ("33", 2): ("estudo", ["DES"]), ("33", 3): ("estudo", ["OUT"]), ("33", 4): ("estudo", ["AMO"]), ("33", 5): ("LLM", ["ERR"]), ("33", 6): ("estudantes", ["HAB"]), ("33", 7): ("estudantes", ["HAB"]), ("33", 8): ("estudantes", ["INT"]),
    ("34", 0): ("estudantes", ["DEP"]), ("34", 1): ("estudantes", ["DEP"]), ("34", 2): ("estudo", ["PRE"]), ("34", 3): ("estudo", ["PRE"]), ("34", 4): ("estudo", ["AMO", "DUR"]),
    ("35", 0): ("estudantes", ["DEP", "NEG"]), ("35", 1): ("estudantes", ["NEG"]), ("35", 2): ("estudantes", ["NEG"]), ("35", 3): ("estudantes", ["NEG", "HAB"]), ("35", 4): ("estudantes", ["HAB"]), ("35", 5): ("estudantes", ["HAB"]), ("35", 6): ("LLM", ["ERR"]), ("35", 7): ("LLM", ["ERR"]), ("35", 8): ("estudo", ["GEN"]),
    ("36", 0): ("estudantes", ["DEP", "VER"]), ("36", 1): ("estudantes", ["DEP"]), ("36", 2): ("estudantes", ["HAB"]), ("36", 3): ("estudantes", ["AFE"]), ("36", 4): ("LLM", ["OUT"]), ("36", 5): ("estudo", ["AMO", "GEN"]), ("36", 6): ("estudo", ["VAR"]), ("36", 7): ("estudo", ["MED"]), ("36", 8): ("estudo", ["OUT"]),
    ("37", 0): ("LLM", ["ERR", "CPX"]), ("37", 1): ("LLM", ["ERR"]), ("37", 2): ("estudo", ["AMO", "GEN"]), ("37", 3): ("estudo", ["MED"]), ("37", 4): ("estudo", ["VAR"]), ("37", 5): ("estudo", ["DUR"]), ("37", 6): ("estudo", ["DES"]), ("37", 7): ("estudo", ["MED"]), ("37", 8): ("estudo", ["DES"]),
    ("38", 0): ("LLM", ["ERR", "INA"]), ("38", 1): ("LLM", ["CTX"]), ("38", 2): ("estudantes", ["VER"]), ("38", 3): ("estudantes", ["DEP"]), ("38", 4): ("estudantes", ["DEP"]), ("38", 5): ("estudo", ["DUR"]), ("38", 6): ("estudo", ["MED"]), ("38", 7): ("estudo", ["MED"]),
    ("39", 0): ("LLM", ["ERR"]), ("39", 1): ("LLM", ["ERR"]), ("39", 2): ("estudantes", ["HAB"]), ("39", 3): ("estudantes", ["DEP"]), ("39", 4): ("estudantes", ["NEG"]), ("39", 5): ("estudantes", ["VER"]), ("39", 6): ("estudantes", ["DEP"]), ("39", 7): ("estudantes", ["DEP"]),
    ("40", 0): ("estudantes", ["OUT"]), ("40", 1): ("LLM", ["OUT"]), ("40", 2): ("LLM", ["OUT"]), ("40", 3): ("estudo", ["VAR", "DES"]), ("40", 4): ("estudo", ["MED"]), ("40", 5): ("estudo", ["AMO"]), ("40", 6): ("estudo", ["DUR"]), ("40", 7): ("estudo", ["DUR"]), ("40", 8): ("estudo", ["GEN"]), ("40", 9): ("estudo", ["MED"]), ("40", 10): ("estudo", ["MED"]),
    ("41", 0): ("estudo", ["DES"]), ("41", 1): ("estudo", ["DES"]), ("41", 2): ("estudo", ["PRE", "AMO"]), ("41", 3): ("estudo", ["GEN"]), ("41", 4): ("estudo", ["MED"]), ("41", 5): ("estudantes", ["AFE"]), ("41", 6): ("LLM", ["ERR", "CPX"]),
    ("42", 0): ("LLM", ["ERR"]), ("42", 1): ("LLM", ["ETI"]), ("42", 2): ("LLM", ["OUT"]), ("42", 3): ("LLM", ["OUT"]), ("42", 4): ("estudantes", ["DEP"]), ("42", 5): ("estudo", ["VAR"]), ("42", 6): ("estudo", ["MED"]), ("42", 7): ("estudo", ["DUR", "GEN"]), ("42", 8): ("estudo", ["DES"]), ("42", 9): ("estudo", ["OUT"]),
    ("43", 0): ("estudo", ["DUR"]), ("43", 1): ("estudo", ["AMO"]), ("43", 2): ("estudo", ["MED"]), ("43", 3): ("estudantes", ["DEP"]), ("43", 4): ("estudantes", ["DEP", "SOC"]),
    ("44", 0): ("estudo", ["AMO", "GEN"]), ("44", 1): ("estudo", ["DUR"]), ("44", 2): ("LLM", ["CPX"]), ("44", 3): ("LLM", ["INF"]), ("44", 4): ("estudo", ["PRE"]), ("44", 5): ("estudo", ["DES"]),
    ("45", 0): ("LLM", ["OUT"]), ("45", 1): ("LLM", ["CPX"]), ("45", 2): ("estudantes", ["AFE"]), ("45", 3): ("estudantes", ["OUT"]), ("45", 4): ("estudo", ["VAR"]), ("45", 5): ("estudo", ["DES"]), ("45", 6): ("estudo", ["MED"]),
    ("46", 0): ("LLM", ["INA"]), ("46", 1): ("LLM", ["OUT"]), ("46", 2): ("LLM", ["ERR"]), ("46", 3): ("estudantes", ["DEP"]), ("46", 4): ("estudantes", ["INT"]), ("46", 5): ("estudo", ["AMO", "GEN"]), ("46", 6): ("estudo", ["MED"]),
    ("47", 0): ("LLM", ["CPX"]), ("47", 1): ("LLM", ["ERR"]), ("47", 2): ("LLM", ["ERR"]), ("47", 3): ("LLM", ["CTX"]), ("47", 4): ("estudantes", ["HAB"]), ("47", 5): ("estudantes", ["OUT"]), ("47", 6): ("estudo", ["DES"]), ("47", 7): ("LLM", ["ETI"]),
    ("48", 0): ("LLM", ["ERR", "INA"]), ("48", 1): ("LLM", ["CTX"]), ("48", 2): ("estudantes", ["AFE"]), ("48", 3): ("estudo", ["DES"]), ("48", 4): ("estudo", ["DES", "VAR"]), ("48", 5): ("estudo", ["AMO"]), ("48", 6): ("estudo", ["MED"]), ("48", 7): ("estudo", ["VAR"]), ("48", 8): ("estudo", ["DUR", "NOV"]),
    ("49", 0): ("estudantes", ["NEG", "VER"]), ("49", 1): ("estudantes", ["DEP"]), ("49", 2): ("estudantes", ["HAB"]), ("49", 3): ("LLM", ["ERR"]), ("49", 4): ("estudo", ["GEN"]), ("49", 5): ("estudo", ["DES"]), ("49", 6): ("estudo", ["DUR"]), ("49", 7): ("estudo", ["OUT"]), ("49", 8): ("estudo", ["OUT"]), ("49", 9): ("estudo", ["MED"]),
    ("50", 0): ("LLM", ["ERR"]), ("50", 1): ("estudantes", ["DEP"]), ("50", 2): ("estudantes", ["DEP"]), ("50", 3): ("estudantes", ["DEP"]), ("50", 4): ("LLM", ["INF"]), ("50", 5): ("estudo", ["AMO", "PRE"]),
    ("51", 0): ("LLM", ["ERR"]), ("51", 1): ("LLM", ["CTX"]), ("51", 2): ("LLM", ["OUT"]), ("51", 3): ("LLM", ["CPX"]), ("51", 4): ("LLM", ["INA"]), ("51", 5): ("LLM", ["OUT"]), ("51", 6): ("LLM", ["OUT"]), ("51", 7): ("LLM", ["INF"]), ("51", 8): ("estudantes", ["OUT"]), ("51", 9): ("estudantes", ["OUT"]), ("51", 10): ("estudo", ["PRE"]), ("51", 11): ("estudo", ["DES"]),
    ("52", 0): ("estudo", ["AMO"]), ("52", 1): ("estudo", ["DUR"]), ("52", 2): ("estudo", ["VAR"]), ("52", 3): ("estudo", ["MED"]), ("52", 4): ("estudo", ["OUT"]), ("52", 5): ("estudo", ["OUT"]), ("52", 6): ("estudo", ["DES"]), ("52", 7): ("LLM", ["OUT"]), ("52", 8): ("LLM", ["ERR"]), ("52", 9): ("LLM", ["CTX"]), ("52", 10): ("LLM", ["ETI"]), ("52", 11): ("LLM", ["OUT"]), ("52", 12): ("estudantes", ["VER"]), ("52", 13): ("estudantes", ["DEP", "SOC"]), ("52", 14): ("estudantes", ["INT"]),
    ("53", 0): ("LLM", ["INA"]), ("53", 1): ("LLM", ["ERR"]), ("53", 2): ("LLM", ["ERR"]), ("53", 3): ("LLM", ["INA"]), ("53", 4): ("LLM", ["OUT"]), ("53", 5): ("estudo", ["OUT"]), ("53", 6): ("estudo", ["AMO"]), ("53", 7): ("estudo", ["DES"]),
    ("54", 0): ("estudo", ["GEN"]), ("54", 1): ("estudo", ["DUR", "DES"]), ("54", 2): ("estudo", ["VAR"]), ("54", 3): ("estudo", ["MED"]), ("54", 4): ("estudo", ["DES"]), ("54", 5): ("estudo", ["AMO"]), ("54", 6): ("estudo", ["PRE"]), ("54", 7): ("estudo", ["PRE"]), ("54", 8): ("LLM", ["ERR", "INA"]), ("54", 9): ("LLM", ["INA"]), ("54", 10): ("estudantes", ["DEP"]), ("54", 11): ("estudantes", ["OUT"]),
    ("55", 0): ("estudantes", ["DEP"]), ("55", 1): ("estudantes", ["NEG"]), ("55", 2): ("estudantes", ["INT"]), ("55", 3): ("estudo", ["DUR"]),
    ("56", 6): ("estudantes", ["DEP"]),
    ("56", 0): ("LLM", ["ERR"]), ("56", 1): ("LLM", ["CPX"]), ("56", 2): ("LLM", ["OUT"]), ("56", 3): ("LLM", ["ETI"]), ("56", 4): ("estudantes", ["DEP"]), ("56", 5): ("estudantes", ["INT"]), ("56", 6): ("estudantes", ["OUT"]), ("56", 7): ("estudo", ["GEN"]), ("56", 8): ("estudo", ["OUT"]), ("56", 9): ("estudo", ["PRE"]), ("56", 10): ("estudo", ["OUT"]), ("56", 11): ("estudo", ["OUT"]),
    ("57", 0): ("estudantes", ["NEG", "DEP"]), ("57", 1): ("estudantes", ["NEG"]), ("57", 2): ("estudantes", ["DEP"]), ("57", 3): ("estudo", ["PRE"]),
    ("58", 0): ("estudo", ["AMO"]), ("58", 1): ("estudo", ["DUR"]), ("58", 2): ("estudo", ["GEN"]), ("58", 3): ("estudo", ["MED"]), ("58", 4): ("estudo", ["NOV"]), ("58", 5): ("estudo", ["DES"]), ("58", 6): ("estudo", ["PRE"]), ("58", 7): ("LLM", ["ERR"]), ("58", 8): ("estudantes", ["DEP"]), ("58", 9): ("LLM", ["ETI"]),
    ("59", 0): ("LLM", ["ERR"]), ("59", 1): ("LLM", ["INA"]), ("59", 2): ("estudantes", ["NEG"]), ("59", 3): ("estudantes", ["NEG"]), ("59", 4): ("estudantes", ["DEP"]), ("59", 5): ("estudantes", ["AFE"]), ("59", 6): ("estudantes", ["OUT"]), ("59", 7): ("estudo", ["GEN"]), ("59", 8): ("estudo", ["VAR"]), ("59", 9): ("estudo", ["OUT"]), ("59", 10): ("estudo", ["AMO"]), ("59", 11): ("estudo", ["VAR"]),
    ("60", 0): ("LLM", ["ERR"]), ("60", 1): ("LLM", ["ERR"]), ("60", 2): ("LLM", ["ERR"]), ("60", 3): ("estudantes", ["HAB"]), ("60", 4): ("estudantes", ["HAB"]), ("60", 5): ("estudo", ["AMO"]), ("60", 6): ("estudo", ["PRE"]), ("60", 7): ("estudo", ["MED"]), ("60", 8): ("estudo", ["OUT"]),
    ("61", 0): ("LLM", ["ERR", "CTX"]), ("61", 1): ("LLM", ["CPX"]), ("61", 2): ("LLM", ["INA"]), ("61", 3): ("LLM", ["CTX"]), ("61", 4): ("estudantes", ["NEG", "AFE"]), ("61", 5): ("estudantes", ["DEP"]), ("61", 6): ("estudantes", ["AFE"]), ("61", 7): ("estudantes", ["AFE"]), ("61", 8): ("estudo", ["MED"]), ("61", 9): ("estudo", ["MED"]), ("61", 10): ("estudo", ["MED"]), ("61", 11): ("estudo", ["VAR"]),
    ("62", 0): ("LLM", ["ERR"]), ("62", 1): ("LLM", ["INA", "CTX"]), ("62", 2): ("LLM", ["OUT"]), ("62", 3): ("LLM", ["ERR"]), ("62", 4): ("estudantes", ["HAB"]), ("62", 5): ("estudantes", ["NEG"]), ("62", 6): ("estudantes", ["DEP"]), ("62", 7): ("estudo", ["MED"]), ("62", 8): ("estudo", ["AMO"]), ("62", 9): ("estudo", ["GEN"]), ("62", 10): ("estudo", ["DUR"]), ("62", 11): ("estudo", ["OUT"]),
    ("63", 0): ("estudantes", ["DEP", "AFE"]), ("63", 1): ("estudo", ["DUR", "NOV"]), ("63", 2): ("estudo", ["GEN"]), ("63", 3): ("estudo", ["MED"]), ("63", 4): ("estudo", ["PRE", "DUR"]),
    ("64", 0): ("estudantes", ["DEP"]), ("64", 1): ("estudantes", ["VER"]), ("64", 2): ("estudantes", ["DEP"]), ("64", 3): ("estudantes", ["INT"]), ("64", 4): ("LLM", ["ERR"]), ("64", 5): ("estudo", ["DES"]), ("64", 6): ("estudo", ["AMO"]), ("64", 7): ("estudo", ["OUT"]),
    ("65", 0): ("estudo", ["AMO"]), ("65", 1): ("estudo", ["GEN"]), ("65", 2): ("estudo", ["GEN"]), ("65", 3): ("estudo", ["MED"]), ("65", 4): ("LLM", ["CPX"]), ("65", 5): ("LLM", ["ERR"]), ("65", 6): ("LLM", ["ERR"]), ("65", 7): ("estudantes", ["HAB"]), ("65", 8): ("estudantes", ["OUT"]),
    ("66", 0): ("estudo", ["AMO"]), ("66", 1): ("estudo", ["DUR"]), ("66", 2): ("LLM", ["CPX", "ERR"]), ("66", 3): ("LLM", ["CPX"]), ("66", 4): ("LLM", ["CPX"]), ("66", 5): ("LLM", ["INF"]), ("66", 6): ("LLM", ["OUT"]), ("66", 7): ("LLM", ["INF"]), ("66", 8): ("LLM", ["INA"]),
    ("67", 0): ("LLM", ["CPX"]), ("67", 1): ("LLM", ["INA"]), ("67", 2): ("estudantes", ["INT"]), ("67", 3): ("estudantes", ["INT"]), ("67", 4): ("estudo", ["AMO"]), ("67", 5): ("estudo", ["VAR"]), ("67", 6): ("estudo", ["DUR"]),
}
# itens de [estudantes] que são risco/preocupação, não fato observado no estudo
RISCO = re.compile(r"risco|pode |podem |possível|potencial|citad|literatura|trabalhos anteriores|preocupa|receio|direção futura|motivação\)|não investigado", re.I)


def norm_group(tag):
    t = tag.lower()
    if t.startswith("llm"):
        return "LLM"  # inclui [LLM/estudantes] (20) — ver Pontos a conferir
    if t.startswith("estudant"):
        return "estudantes"
    if t.startswith("estudo"):
        return "estudo"
    if t.startswith("ferramenta"):
        return "LLM"  # 66 usa [ferramenta]; tratado como limitação da ferramenta/LLM
    return "?"


def themes(text, rules):
    t = text.lower()
    out = [k for k, rx in rules if re.search(rx, t)]
    return out or ["OUT"]


# ------------------------------------------------------------------- codifica
rows = []
ben_items = []   # (art, idx, nat, temas, texto)
lim_items = []   # (art, idx, grupo, temas, texto, risco?)
anom = []
for a, c in ART.items():
    b = c["Benefícios reportados"]
    if b["estado"] != "OK":
        anom.append((a, "Benefícios reportados", f"estado {b['estado']}"))
    for i, (tag, txt, has) in enumerate(tagged(b["valor"])):
        nat = OVR_N.get((a, i)) or natureza(tag)
        th = OVR_B.get((a, i)) or [x for x in themes(txt, RB)][:3]
        ben_items.append((a, i, nat, th, txt))
        for t in th:
            rows.append((a, "Benefícios reportados", f"[{tag}] {txt}", f"{nat}:{t}"))
    l = c["Limitações reportadas"]
    if l["estado"] != "OK":
        anom.append((a, "Limitações reportadas", f"estado {l['estado']}"))
    for i, (tag, txt, has) in enumerate(tagged(l["valor"])):
        g0 = norm_group(tag)
        if tag.lower() not in ("llm", "estudantes", "estudo"):
            anom.append((a, "Limitações reportadas", f"etiqueta fora do padrão: [{tag}]"))
        if (a, i) in OVR_L:
            g, th = OVR_L[(a, i)]
        else:
            g = g0
            th = themes(txt, RL.get(g, []))[:2]
        if g != g0:
            anom.append((a, "Limitações reportadas", f"item {i} etiquetado [{tag}] recodificado como [{g}]: {txt[:70]}"))
        risco = g == "estudantes" and bool(RISCO.search(txt))
        lim_items.append((a, i, g, th, txt, risco))
        for t in th:
            rows.append((a, "Limitações reportadas", f"[{tag}] {txt}", f"{g}:{t}" + (":risco" if risco else "")))
    dep = c["Dependência investigada"]["valor"]
    cat = "analisada (QP7)" if "[analisada]" in dep else ("citada" if "[citada]" in dep else "não menciona")
    rows.append((a, "Dependência investigada", dep, cat))

with open(OUT_CSV, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh, delimiter=";")
    w.writerow(["artigo", "campo", "valor_original", "categoria"])
    w.writerows(rows)


# ---------------------------------------------------------------- utilitários
def pct(n, d=N):
    return f"{100*n/d:.0f}%"


def lst(s):
    return ", ".join(sorted(s))


def table(title, counts, labels, d=N, extra=None):
    print(f"\n### {title}")
    print("| Categoria | n | % de N | Artigos |")
    print("|---|---:|---:|---|")
    for k, arts in sorted(counts.items(), key=lambda kv: -len(kv[1])):
        print(f"| {labels.get(k, k)} | {len(arts)} | {pct(len(arts), d)} | {lst(arts)} |")


def field(a, k):
    return ART[a][k]["valor"]


# ------------------------------------------------------------------ cobertura
print("## COBERTURA")
for k in ["Benefícios reportados", "Limitações reportadas", "Dependência investigada"]:
    est = Counter(ART[a][k]["estado"] for a in ART)
    rev = [a for a in ART if "revisao" in ART[a][k]]
    print(f"{k}: estados {dict(est)}; com bloco revisao: {len(rev)} ({lst(rev)})")
print(f"itens de benefício: {len(ben_items)}; itens de limitação: {len(lim_items)}")
print("anomalias:")
for x in anom:
    print("  ", x)

# ------------------------------------------------------------ benefícios
print("\n## BENEFÍCIOS")
nat_art = defaultdict(set)
for a, i, nat, th, txt in ben_items:
    nat_art[nat].add(a)
for k in NAT:
    print(f"artigos com ao menos um item {k}: {len(nat_art[k])} ({lst(nat_art[k])})")
only = {
    "só MED": {a for a in ART if a in nat_art["MED"] and a not in nat_art["PER"]},
    "só PER/AUT (nenhum medido)": {a for a in ART if a not in nat_art["MED"]},
    "MED e PER": nat_art["MED"] & nat_art["PER"],
}
for k, v in only.items():
    print(f"{k}: {len(v)} ({lst(v)})")
icnt = Counter(nat for _, _, nat, _, _ in ben_items)
print("itens por natureza:", dict(icnt))

theme_nat = defaultdict(lambda: defaultdict(set))
for a, i, nat, th, txt in ben_items:
    for t in th:
        theme_nat[t][nat].add(a)
print("\n### Benefícios: tema × natureza (artigos)")
print("| Tema | Medido n | Percebido n | Autores n | Algum (n, % de N) | Medido: artigos | Só percebido/autores: artigos |")
print("|---|---:|---:|---:|---:|---|---|")
for t in sorted(BEN, key=lambda t: -len(set().union(*theme_nat[t].values()) if theme_nat[t] else set())):
    m, p, au = theme_nat[t]["MED"], theme_nat[t]["PER"], theme_nat[t]["AUT"]
    anyy = m | p | au
    print(f"| {BEN[t]} | {len(m)} | {len(p)} | {len(au)} | {len(anyy)} ({pct(len(anyy))}) | {lst(m)} | {lst(anyy - m)} |")

# ------------------------------------------------------------ limitações
print("\n## LIMITAÇÕES")
g_art = defaultdict(set)
g_items = Counter()
for a, i, g, th, txt, r in lim_items:
    g_art[g].add(a); g_items[g] += 1
for g in ["LLM", "estudantes", "estudo"]:
    print(f"[{g}]: {len(g_art[g])} artigos ({pct(len(g_art[g]))}), {g_items[g]} itens; sem nenhum item: {lst(set(ART) - g_art[g])}")
for g in ["LLM", "estudantes", "estudo"]:
    tc = defaultdict(set)
    for a, i, gg, th, txt, r in lim_items:
        if gg == g:
            for t in th:
                tc[t].add(a)
    table(f"Limitações [{g}] por tema", tc, LIM[g])

# [estudantes]: observado × risco
print("\n### [estudantes]: tema × (observado no estudo / risco-preocupação)")
obs_r = defaultdict(lambda: {"obs": set(), "risco": set()})
for a, i, g, th, txt, r in lim_items:
    if g == "estudantes":
        for t in th:
            obs_r[t]["risco" if r else "obs"].add(a)
print("| Tema | Observado n | Risco n | Observado: artigos | Só risco: artigos |")
print("|---|---:|---:|---|---|")
for t, v in sorted(obs_r.items(), key=lambda kv: -len(kv[1]["obs"] | kv[1]["risco"])):
    print(f"| {LIM['estudantes'][t]} | {len(v['obs'])} | {len(v['risco'])} | {lst(v['obs'])} | {lst(v['risco'] - v['obs'])} |")

# --------------------------------------------------------- dependência citada
print("\n## DEPENDÊNCIA")
dep = defaultdict(set)
for a in ART:
    v = field(a, "Dependência investigada")
    dep["analisada" if "[analisada]" in v else "citada" if "[citada]" in v else "não"].add(a)
for k, v in dep.items():
    print(f"{k}: {len(v)} ({lst(v)})")
dep_lim = {a for a, i, g, th, txt, r in lim_items if g == "estudantes" and "DEP" in th}
print(f"artigos com dependência entre as limitações [estudantes]: {len(dep_lim)} ({lst(dep_lim)})")
for k in ["citada", "analisada", "não"]:
    s = dep[k]
    print(f"  {k}: {len(s & dep_lim)} de {len(s)} trazem DEP nas limitações; sem: {lst(s - dep_lim)}")

# ------------------------------------------------------------- cruzamentos
print("\n## CRUZAMENTOS")
semllm = {a: field(a, "Desempenho medido sem LLM").split(" ")[0].split("—")[0].strip() for a in ART}
semllm = {a: ("Sim" if v.startswith("Sim") else "Não" if v.startswith("Não") else "NI") for a, v in semllm.items()}
imp = {a: ("Sim" if field(a, "Avaliação de impacto").startswith("Sim") else "Não") for a in ART}
des_med = theme_nat["DES"]["MED"]
print(f"DES medido: {len(des_med)}; por 'Desempenho medido sem LLM': " +
      str({k: lst({a for a in des_med if semllm[a] == k}) for k in ["Sim", "Não", "NI"]}))
tar_med = theme_nat["TAR"]["MED"]
print(f"TAR medido: {len(tar_med)}; por sem LLM: " + str({k: lst({a for a in tar_med if semllm[a] == k}) for k in ["Sim", "Não", "NI"]}))
print("Tipo de estudo dos artigos sem nenhum benefício medido:")
for a in sorted(only["só PER/AUT (nenhum medido)"]):
    print(f"  {a}: {field(a, 'Tipo de estudo')} | impacto {imp[a]}")
tipo = Counter(field(a, "Tipo de estudo") for a in ART)
print("tipos:", dict(tipo))

# limitação [estudo] × tipo de estudo: estudos que reconhecem falta de controle
desen = {a for a, i, g, th, txt, r in lim_items if g == "estudo" and "DES" in th}
print("[estudo] DES por tipo:", dict(Counter(field(a, "Tipo de estudo") for a in desen)))
# itens por artigo
nb = Counter(a for a, *_ in ben_items); nl = Counter(a for a, *_ in lim_items)
print("benefícios por artigo: min", min(nb.values()), "máx", max(nb.values()), "mediana", sorted(nb.values())[32])
print("limitações por artigo: min", min(nl.values()), "máx", max(nl.values()), "mediana", sorted(nl.values())[32])
ns = Counter(a for a, i, g, *_ in lim_items if g == "estudo")
print("itens [estudo] por artigo: 0 em", lst(set(ART) - set(ns)), "; ≥5 em", lst({a for a, n in ns.items() if n >= 5}))

# --------------------------------------- benefícios em artigos com efeito negativo
neg = {a for a, i, g, th, txt, r in lim_items if g == "estudantes" and "NEG" in th}
print("\nNEG (efeito negativo observado):", len(neg), lst(neg))
for a in sorted(neg):
    print(f"  {a} | {field(a, 'Tipo de estudo')} | sem LLM {semllm[a]} | RES: {field(a, 'Resultados reportados')[:220]}")

if "--itens" in sys.argv:
    print("\n## ITENS")
    for a, i, nat, th, txt in ben_items:
        print(f"B {a}.{i} {nat} {th} {txt[:90]}")
    for a, i, g, th, txt, r in lim_items:
        print(f"L {a}.{i} {g} {th} {'R' if r else ''} {txt[:90]}")
