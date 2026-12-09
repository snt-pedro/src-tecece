# QP2 — Quais tarefas pedagógicas são apoiadas por LLMs e em quais níveis de ensino?

Fontes: `extracao/NN-extracao.json` (N = 64), campos `Tarefa pedagógica`, `Nível de ensino` e `Disciplina ou contexto`. Contagens refeitas por `sintese/scripts/QP2.py`; codificação artigo a artigo em `sintese/QP2-codificacao.csv`.

## Resposta curta

As LLMs são postas nas disciplinas sobretudo para **tirar dúvidas e explicar conceitos** (tutoria: 39/64, 61%), **ajudar a depurar** (29/64, 45%) e **gerar ou melhorar código** (29/64, 45%). Em 26/64 (41%) a LLM não tem função pedagógica definida: fica aberta ao aluno como assistente geral para fazer as tarefas. Usos do lado do professor são raros: gerar exercícios ou materiais aparece em 8/64 (12,5%) e apoiar a avaliação somativa em 3/64 (5%). Quanto ao nível, o corpus é quase todo de **ensino superior** (49/64, 77%; graduação em 47). A **educação básica** tem 13/64 (20%), todos de 2025–2026, e 7 deles são da China. Há 3 estudos brasileiros (12, 60, 64), todos na graduação.

## Cobertura

- **Matriz de viabilidade (QP2):** R = 50, P = 13, N = 1 (09). Os parciais são 02, 06, 07, 08, 12, 13, 23, 24, 41, 50, 52, 53, 59.
- **O que a extração mostra:**

| Campo | OK | NÃO INFORMADO | Artigos NI | Com bloco `revisao` |
|---|---:|---:|---|---|
| Tarefa pedagógica | 62 | 2 (3,1%) | 08, 09 | 02, 08, 09, 13, 37, 59 |
| Nível de ensino | 62 | 2 (3,1%) | 23, 50 | 09, 12, 13, 26, 36, 50, 52, 53, 55, 59 |
| Disciplina ou contexto | 64 | 0 | — | 08, 09, 12, 13, 28, 29, 31, 32, 38, 47, 51, 59, 61, 66 |

O campo `Tarefa pedagógica` é quase sempre preenchido, mas muitas vezes de forma pobre. Em 13 e 59 a revisão humana tirou as tarefas que o extrator tinha inferido; sobrou só "apoio de uso livre". Nesses dois casos a tarefa existe, mas não está descrita (regra "Uso da LLM pouco descrito", `categorias.md`). Dentro de `Disciplina ou contexto`, o que mais falta é a linguagem (12/64 sem linguagem), a duração (7/64) e o país (14/64).

## Resultados

### 1. Tarefas pedagógicas

Codificação múltipla: um artigo pode cair em várias categorias, por isso a soma passa de 64. Em média, cada artigo tem 3,2 categorias. Distribuição: 0 categorias = 2 artigos; 1 = 6; 2 = 12; 3 = 15; 4 = 17; 5 = 8; 6 = 4.

| Categoria | Definição | n | % de N | Artigos |
|---|---|---:|---:|---|
| TUT | Tutoria e perguntas e respostas (dúvidas, conceitos, sintaxe, par virtual, diálogo guiado/socrático) | 39 | 60,9% | 01, 02, 03, 04, 05, 06, 07, 12, 14, 15, 16, 20, 21, 24, 25, 26, 28, 29, 34, 35, 36, 37, 38, 40, 41, 43, 44, 46, 50, 51, 55, 57, 58, 61, 62, 63, 64, 66, 67 |
| DEP | Apoio à depuração (localizar/corrigir erros, explicar mensagens de erro) | 29 | 45,3% | 01, 04, 05, 06, 07, 14, 15, 20, 23, 25, 26, 34, 35, 36, 38, 41, 43, 45, 47, 50, 51, 53, 55, 61, 62, 63, 64, 66, 67 |
| GEN | Geração ou melhoria de código (solução, exemplos, completação, código corrigido, refatoração) | 29 | 45,3% | 02, 05, 06, 14, 16, 17, 19, 20, 21, 23, 25, 27, 29, 31, 34, 35, 38, 39, 41, 51, 53, 55, 56, 57, 60, 63, 64, 65, 66 |
| ASSIST | Assistente geral de uso aberto (LLM disponível para fazer as tarefas, sem função pedagógica específica) | 26 | 40,6% | 05, 06, 07, 13, 14, 16, 21, 25, 27, 33, 34, 35, 37, 38, 39, 46, 49, 50, 53, 57, 59, 61, 63, 64, 65, 67 |
| DIC | Dicas e andaime para resolver o problema (dicas graduais, decomposição, planejamento, andaime metacognitivo) | 24 | 37,5% | 03, 04, 06, 14, 17, 18, 20, 22, 24, 25, 28, 29, 34, 36, 38, 41, 43, 46, 47, 50, 54, 55, 56, 67 |
| FBK | Feedback sobre o código do aluno (avaliação formativa do código submetido, relatórios de erros, revisão) | 24 | 37,5% | 03, 04, 05, 17, 18, 19, 22, 23, 24, 26, 28, 31, 45, 46, 47, 48, 50, 54, 55, 57, 60, 61, 62, 66 |
| EXP | Explicação de código (pronto, gerado pela LLM ou do aluno) | 15 | 23,4% | 01, 05, 14, 25, 26, 27, 33, 35, 36, 38, 51, 53, 56, 66, 67 |
| OUT | Outras (agente ensinável, simulação de equipe, ensino de prompts, tradução de enunciado, relatórios ao professor) | 10 | 15,6% | 15, 24, 27, 31, 37, 39, 44, 46, 52, 56 |
| EXE | Geração de exercícios, questões e materiais didáticos | 8 | 12,5% | 17, 23, 28, 32, 40, 42, 44, 48 |
| AVA | Apoio à avaliação somativa (provas/testes gerados, avaliação do código para aprovação) | 3 | 4,7% | 32, 40, 49 |
| NI | NÃO INFORMADO | 2 | 3,1% | 08, 09 |

O núcleo é o apoio ao aluno *durante* a resolução: tirar dúvidas, depurar, gerar código e dar dicas. Feedback sobre o código e dicas graduais (24 cada) aparecem quase sempre em ferramentas feitas pelos autores. Esses estudos tentam fazer a LLM ajudar sem entregar a resposta: 17 (Parsons personalizados), 22 (co-decomposição), 29 (dicas em níveis), 41 (tutoria socrática), 55 (código revelado aos poucos).

A categoria ASSIST pesa: em 26 artigos (41%) a LLM é dada ao aluno, quase sempre ChatGPT, e o estudo descreve depois o que ele fez com ela. A maioria das tarefas listadas nesses artigos vem do autorrelato ou da análise dos logs (ex.: 25, 35, 38), não de um desenho do professor. Uma leitura possível: boa parte do corpus estuda o *uso* da LLM, não uma *tarefa pedagógica* posta pelo professor. Se tirarmos os 26 ASSIST, sobram 38 artigos, e a ordem muda: TUT 21, FBK 19, DIC 16, DEP 15, GEN 13. Nos estudos com tarefa desenhada, o feedback sobe e a geração de código cai.

O lado do professor quase não aparece. Gerar exercícios, questões ou materiais (EXE) aparece em 8 artigos, e só em 42 essa é a única função. Apoiar a avaliação somativa (AVA) aparece em 3: 32 (gera provas Java), 40 (avaliação inicial do código no *mastery learning*) e 49 (código com erros gerado por LLM usado em prova). Nenhum artigo usa a LLM para corrigir e dar nota final sem revisão humana. Em 32, 40, 42 e 45 os autores dizem que um professor ou monitor revisa o que a LLM produz.

### 2. Modo de uso (como a LLM chega ao aluno)

Dimensão auxiliar, criada para separar "a LLM foi posta na disciplina" de "a LLM estava disponível". Categoria única por artigo.

| Modo | Definição | n | % de N | Artigos |
|---|---|---:|---:|---|
| D | Aluno usa direto uma LLM de uso geral, na interface pronta | 28 | 43,8% | 05, 06, 07, 12, 13, 14, 15, 16, 20, 21, 25, 27, 33, 34, 35, 38, 39, 44, 47, 50, 53, 57, 59, 60, 61, 64, 65, 67 |
| F | Aluno interage com ferramenta construída pelos autores sobre uma LLM | 20 | 31,2% | 03, 04, 17, 22, 23, 24, 26, 28, 36, 40, 41, 43, 46, 51, 52, 55, 56, 58, 62, 66 |
| S | Saída da LLM entregue ao aluno sem conversa (feedback, dicas ou questões geradas) | 7 | 10,9% | 18, 19, 29, 31, 45, 48, 54 |
| P | Professor usa a LLM para produzir material ou avaliação; aluno não interage | 3 | 4,7% | 32, 42, 49 |
| NI | Ferramenta ou forma de uso não descrita | 6 | 9,4% | 01, 02, 08, 09, 37, 63 |

Ferramentas próprias (F) e saídas sem conversa (S) somam 27 artigos (42%). É nesse grupo que estão quase todos os estudos de feedback (18/24) e de dicas (15/24). O uso direto (D) concentra geração de código (17/29) e assistente geral (22/26). Em 6 artigos não dá para saber como a LLM chegou ao aluno.

### 3. Níveis de ensino

| Nível (LDB) | n | % de N | Artigos |
|---|---:|---:|---|
| Ensino Fundamental – anos iniciais | 3 | 4,7% | 03, 44, 56 |
| Ensino Fundamental – anos finais | 4 | 6,2% | 26, 36, 43, 63 |
| Ensino Médio | 5 | 7,8% | 06, 20, 28, 61, 62 |
| Educação Superior – graduação | 47 | 73,4% | 01, 02, 04, 05, 07, 08, 09, 12, 13, 14, 15, 16, 17, 18, 21, 22, 24, 25, 27, 29, 31, 33, 34, 35, 37, 38, 39, 40, 41, 42, 45, 46, 47, 48, 49, 51, 52, 54, 55, 57, 58, 59, 60, 64, 65, 66, 67 |
| Educação Superior – pós-graduação | 7 | 10,9% | 17, 19, 22, 32, 41, 47, 59 |
| Outro (pré-universitário) | 1 | 1,6% | 53 |
| NÃO INFORMADO | 2 | 3,1% | 23, 50 |

Cinco artigos misturam graduação e pós (17, 22, 41, 47, 59), por isso a soma passa de 64. Agrupando de forma exclusiva:

| Grupo | n | % de N | Artigos |
|---|---:|---:|---|
| Educação básica | 13 | 20,3% | 03, 06, 20, 26, 28, 36, 43, 44, 50, 56, 61, 62, 63 |
| Educação superior | 49 | 76,6% | (todos os de graduação e/ou pós) |
| Outro (pré-universitário) | 1 | 1,6% | 53 |
| NÃO INFORMADO | 1 | 1,6% | 23 |

O artigo 50 ("middle school" chinesa, sem série nem idade) está como NÃO INFORMADO no JSON. Entrou em "básica" no agrupamento porque, em qualquer leitura, é Fundamental II ou Médio.

A graduação domina: 47/64. Só 2 artigos são exclusivamente de pós-graduação (19, 32). A educação básica tem 13 estudos: 3 nos anos iniciais (todos com Scratch), 4 nos anos finais e 5 no médio. Nenhum estudo da educação básica é anterior a 2025 (0 em 2023–2024; 7 em 2025; 6 em 2026). Na educação básica, 7 dos 13 são da China continental e 1 de Macau.

### 4. Disciplina ou contexto

**Tipo de disciplina** (múltipla em 39, 51 e 59):

| Tipo | n | % de N | Artigos |
|---|---:|---:|---|
| Programação introdutória (CS1, fundamentos, iniciantes declarados) | 25 | 39,1% | 02, 05, 07, 09, 12, 13, 15, 17, 26, 28, 29, 34, 38, 40, 42, 43, 46, 48, 51, 53, 55, 57, 59, 62, 64 |
| Programação sem tipo especificado | 14 | 21,9% | 01, 06, 18, 23, 31, 32, 36, 39, 45, 50, 61, 63, 66, 67 |
| Orientação a objetos / segunda disciplina | 6 | 9,4% | 08, 14, 21, 25, 37, 65 |
| Ciência/análise de dados, big data, ML | 6 | 9,4% | 16, 27, 33, 39, 51, 59 |
| Programação aplicada (robótica, IoT, web, engenharia, criptografia) | 5 | 7,8% | 04, 19, 20, 49, 54 |
| Algoritmos e estruturas de dados | 4 | 6,2% | 22, 35, 41, 52 |
| Engenharia de software | 4 | 6,2% | 24, 47, 58, 60 |
| Programação visual em blocos (Scratch) | 3 | 4,7% | 03, 44, 56 |

Só contei como "introdutória" quando o artigo diz que é CS1, fundamentos ou turma de iniciantes. Mesmo assim, ela é o contexto mais comum (25/64). Os 14 "sem tipo" são, na maioria, cursos de programação descritos só pela linguagem. Disciplinas avançadas (algoritmos, engenharia de software) somam 8, e 6 delas são sessões avulsas ou estudos de usuário. 11 artigos não acontecem dentro de uma disciplina regular (07, 17, 22, 24, 27, 35, 41, 50, 52, 58, 65); 10 deles são sessão única.

**Linguagem:** Python 21 (32,8%); Java 12 (18,8%); C++ 6; C 4; C# 4; Scratch 3; MATLAB 2; R, HTML/CSS e VB.NET 1 cada; NÃO INFORMADO 12 (18,8%: 04, 09, 12, 22, 23, 31, 35, 36, 40, 58, 64, 66). Três artigos têm mais de uma linguagem (14, 45, 67).

**Tamanho de amostra (N de participantes do estudo principal):**

| Faixa | n | % de N | Artigos |
|---|---:|---:|---|
| ≤30 | 15 | 23,4% | 13, 17, 22, 24, 28, 35, 37, 41, 44, 47, 56, 58, 60, 65, 67 |
| 31–60 | 11 | 17,2% | 02, 08, 09, 18, 19, 33, 34, 36, 50, 52, 66 |
| 61–100 | 17 | 26,6% | 01, 03, 06, 14, 15, 20, 23, 26, 29, 31, 38, 45, 46, 48, 54, 63, 64 |
| 101–200 | 14 | 21,9% | 05, 07, 12, 21, 27, 32, 42, 43, 51, 53, 55, 57, 59, 61 |
| >200 | 7 | 10,9% | 04, 16, 25, 39, 40, 49, 62 |

Mínimo 18 (17, 28), mediana 70,5, máximo 412 (39). Quatro em cada dez estudos têm até 60 participantes.

**Duração da intervenção:**

| Faixa | n | % de N | Artigos |
|---|---:|---:|---|
| Sessão única (≤ 1 dia) | 12 | 18,8% | 06, 17, 22, 24, 27, 33, 35, 41, 50, 52, 58, 65 |
| ≤ 4 semanas | 11 | 17,2% | 02, 16, 31, 34, 37, 44, 51, 56, 61, 63, 66 |
| 5–8 semanas | 15 | 23,4% | 01, 03, 07, 15, 18, 19, 20, 23, 36, 43, 45, 48, 60, 62, 67 |
| 9–16 semanas (um semestre) | 16 | 25,0% | 04, 05, 09, 14, 21, 25, 26, 29, 40, 42, 46, 53, 54, 55, 57, 59 |
| Mais de um semestre | 2 | 3,1% | 39, 49 |
| Sem intervenção (transversal) | 1 | 1,6% | 64 |
| NÃO INFORMADO | 7 | 10,9% | 08, 12, 13, 28, 32, 38, 47 |

23/64 (36%) duram no máximo 4 semanas. Só 2 passam de um semestre, e os dois são observacionais (coleta em vários semestres, não intervenção contínua). Quando o artigo separa a duração da intervenção com LLM da duração total do estudo, usei a da intervenção (ex.: 43 = 6 semanas; 61 = 3 semanas).

**País** (só quando aparece no valor ou em `obs`): China 12, Taiwan 6, Hong Kong 2, Macau 1 (juntos 21/64, 33%); Brasil 3; Coreia do Sul 3; Tailândia, México, EUA e Alemanha 2 cada; outros 13 países com 1 cada; NÃO INFORMADO 14 (21,9%). O artigo 49 tem dois países (Israel e Alemanha).

**Estudos no Brasil:**
- **12**: UFES, disciplina inicial de Ciência da Computação, N = 160, ChatGPT como par virtual em *peer instruction*, quase-experimento; duração não informada.
- **60**: universidade pública brasileira, engenharia de software avançada (refatoração e *code smells* em Java), N = 23, 8 semanas, relato de experiência.
- **64**: UFC Quixadá, Fundamentos de Programação e Introdução à Programação para Design (CS1), survey com N = 68 e entrevistas com 4 professores, estudo transversal sem intervenção.
- **65** está em português (problemas do HumanEval traduzidos, alunos de Ciência da Computação), mas o país não aparece na extração. Ficou NÃO INFORMADO (ver Pontos a conferir).

Nenhum estudo brasileiro é da educação básica.

## Cruzamentos

### Tarefa × nível de ensino

Um artigo conta em cada nível e em cada tarefa que tiver.

| Tarefa | Fund. iniciais (3) | Fund. finais (4) | Médio (5) | Graduação (47) | Pós (7) | Pré-univ. (1) | NI (2) | **Básica (13)** | **Superior (49)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TUT | 2 | 4 | 5 | 27 | 1 | 0 | 1 | **12** | **27** |
| DEP | 0 | 4 | 4 | 18 | 2 | 1 | 2 | **9** | **18** |
| GEN | 1 | 1 | 2 | 22 | 3 | 1 | 1 | **4** | **23** |
| ASSIST | 0 | 1 | 2 | 21 | 1 | 1 | 1 | **4** | **21** |
| DIC | 2 | 2 | 3 | 16 | 4 | 0 | 1 | **8** | **16** |
| FBK | 1 | 1 | 3 | 16 | 4 | 0 | 2 | **6** | **17** |
| EXP | 1 | 2 | 0 | 11 | 0 | 1 | 0 | **3** | **11** |
| EXE | 1 | 0 | 1 | 4 | 2 | 0 | 1 | **2** | **5** |
| AVA | 0 | 0 | 0 | 2 | 1 | 0 | 0 | **0** | **3** |
| OUT | 2 | 0 | 0 | 8 | 0 | 0 | 0 | **2** | **8** |
| NI | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 2 |

**Leitura.** Na educação básica, a tutoria está em quase todos (12/13; só falta em 56) e as dicas/andaime em 8/13. Geração de código e assistente geral aparecem em 4/13 cada (06, 20, 56, 63 e 06, 50, 61, 63). No superior, geração de código (23/49) e assistente geral (21/49) ficam perto da tutoria (27/49). Uma leitura possível: na escola, a LLM chega mais controlada, como tutor que não entrega a resposta. Na universidade, chega mais como ferramenta de produção de código. Isso bate com o modo de uso e o grau de restrição (abaixo). Nenhum estudo da educação básica usa LLM para avaliação somativa.

### Modo de uso e grau de restrição × nível agrupado

| Modo | Básica (13) | Superior (49) | Outro (1) | NI (1) |
|---|---:|---:|---:|---:|
| D — LLM de uso geral, direto | 5 | 22 | 1 | 0 |
| F — ferramenta própria | 7 | 12 | 0 | 1 |
| S — saída sem conversa | 0 | 7 | 0 | 0 |
| P — uso pelo professor | 0 | 3 | 0 | 0 |
| NI | 1 | 5 | 0 | 0 |

| Grau de restrição (campo da QP5) | Básica | Superior | Outro | NI | Total |
|---|---:|---:|---:|---:|---:|
| restrito | 7 | 20 | 0 | 1 | 28 |
| orientado | 5 | 10 | 1 | 0 | 16 |
| livre | 1 | 4 | 0 | 0 | 5 |
| misto (por grupo ou sessão) | 0 | 5 | 0 | 0 | 5 |
| NÃO INFORMADO | 0 | 9 | 0 | 0 | 9 |
| NÃO SE APLICA | 0 | 1 | 0 | 0 | 1 |

**Leitura.** Na básica, mais da metade usa ferramenta própria (7/13) e só um estudo dá uso livre (06, uma sessão de 50 min numa escola privada australiana). Nenhum estudo da básica deixou o grau de restrição sem informar; no superior, 9 deixaram. Toda a entrega de feedback "sem conversa" (S) e todo uso pelo professor (P) estão no superior.

### Tamanho de amostra e duração × nível agrupado

| Faixa de N | Básica | Superior | Outro | NI |
|---|---:|---:|---:|---:|
| ≤30 | 3 | 12 | 0 | 0 |
| 31–60 | 2 | 9 | 0 | 0 |
| 61–100 | 5 | 11 | 0 | 1 |
| 101–200 | 2 | 11 | 1 | 0 |
| >200 | 1 | 6 | 0 | 0 |
| **Mediana de N** | **64** | **71** | 148 | 100 |

| Duração | Básica | Superior | Outro | NI |
|---|---:|---:|---:|---:|
| sessão única | 2 | 10 | 0 | 0 |
| ≤4 semanas | 4 | 7 | 0 | 0 |
| 5–8 semanas | 5 | 9 | 0 | 1 |
| 9–16 semanas | 1 | 14 | 1 | 0 |
| >1 semestre | 0 | 2 | 0 | 0 |
| sem intervenção | 0 | 1 | 0 | 0 |
| NÃO INFORMADO | 1 | 6 | 0 | 0 |

**Leitura.** As amostras são parecidas nos dois níveis (medianas 64 e 71). A duração muda: na básica, 11/13 duram até 8 semanas e só 1 chega a um semestre (26, 10 semanas). No superior, 16/49 duram um semestre ou mais. As intervenções da básica tendem a ser blocos curtos dentro de uma disciplina escolar (4 a 8 semanas, uma aula por semana: 43, 62, 63). As sessões únicas do superior são, na maioria, estudos de usuário de ferramentas (17, 22, 24, 41, 58) ou experimentos de laboratório (27, 35, 52, 65).

Contexto adicional: na básica, 9/13 são quase-experimentos e nenhum é experimento randomizado. No superior há 13 experimentos e 11 quase-experimentos (campo `Tipo de estudo`, autodeclarado).

### Tipo de disciplina × tarefa

| Tarefa | Introd. (25) | POO (6) | Algor. (4) | Eng. SW (4) | Dados (6) | Aplicada (5) | Blocos (3) | Sem tipo (14) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TUT | 18 | 4 | 2 | 2 | 2 | 2 | 2 | 8 |
| DEP | 12 | 2 | 2 | 1 | 1 | 2 | 0 | 10 |
| GEN | 11 | 4 | 2 | 1 | 4 | 2 | 1 | 6 |
| ASSIST | 10 | 5 | 1 | 0 | 5 | 1 | 0 | 6 |
| DIC | 8 | 2 | 2 | 2 | 0 | 3 | 2 | 5 |
| FBK | 9 | 0 | 1 | 3 | 0 | 3 | 1 | 7 |
| EXP | 5 | 2 | 1 | 0 | 3 | 0 | 1 | 4 |
| EXE | 5 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| AVA | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| OUT | 2 | 1 | 1 | 1 | 2 | 0 | 2 | 2 |

**Leitura.** A disciplina introdutória concentra tutoria (18/25), depuração (12/25) e quase toda a geração de exercícios (5 dos 8 EXE). Em POO e ciência de dados predomina o assistente geral (5/6 em cada): a LLM entra para escrever código numa linguagem ou biblioteca (Java, C#, pandas, R), sem feedback desenhado (0 FBK nos dois tipos). Em engenharia de software o foco é feedback sobre artefatos: modelos FSP (47), entregáveis e UML (24), *code smells* (60). Os números por tipo são pequenos; a matriz serve para descrever, não para comparar.

## Achados principais

1. **A LLM é posta para apoiar o aluno durante a resolução, não para apoiar o professor.** Tutoria (39/64), depuração (29/64), geração de código (29/64), dicas (24/64) e feedback (24/64) dominam. Geração de exercícios/materiais (8/64) e apoio à avaliação somativa (3/64) são raros (EXE: 17, 23, 28, 32, 40, 42, 44, 48; AVA: 32, 40, 49).
2. **Em 4 de cada 10 estudos a LLM não tem tarefa pedagógica definida.** Em 26/64 ela fica aberta ao aluno como assistente geral (ex.: 05, 21, 25, 38, 59), e as tarefas são descobertas depois, por survey ou logs. Em 2 (08, 09) não há tarefa descrita. Em 6 (01, 02, 08, 09, 37, 63) não se sabe como a LLM chegou ao aluno.
3. **Quem desenha a tarefa constrói uma ferramenta.** 27/64 usam ferramenta própria ou entregam a saída sem conversa (modos F e S). Esse grupo reúne 18 dos 24 estudos de feedback e 15 dos 24 de dicas, muitos deles feitos para não entregar a resposta pronta (17, 22, 29, 41, 55).
4. **O corpus é de ensino superior, e de graduação.** 49/64 (77%) são do superior; graduação em 47/64. Pós-graduação exclusiva: só 2 (19, 32). Contexto mais comum: disciplina introdutória (25/64), em Python (21/64) ou Java (12/64).
5. **A educação básica é pequena, recente e concentrada.** São 13/64 (20%), todos de 2025–2026: anos iniciais 3 (03, 44, 56, todos Scratch), anos finais 4 (26, 36, 43, 63) e médio 5 (06, 20, 28, 61, 62); 8/13 vêm da China ou de Macau. Nenhum é experimento randomizado (9/13 quase-experimentos).
6. **Na escola, a LLM chega mais controlada.** Na básica, tutoria em 12/13 e ferramenta própria em 7/13. Só 1/13 dá uso livre (06). No superior, geração de código (23/49) e assistente geral (21/49) chegam perto da tutoria (27/49).
7. **As intervenções são curtas e pequenas.** 23/64 (36%) duram no máximo 4 semanas, 12 delas sessão única; 26/64 (41%) têm até 60 participantes (mediana 70,5). Só 2 estudos passam de um semestre, ambos observacionais (39, 49).
8. **O Brasil aparece pouco e só na graduação.** 3 estudos (12, 60, 64) e um provável (65, em português, país não informado). Nenhum da educação básica brasileira.

## Casos que destoam

- **09**: o único N na matriz de viabilidade. O ChatGPT é avaliado *resolvendo* as tarefas e como recurso percebido pelos alunos; não há tarefa pedagógica posta. A revisão marcou NÃO INFORMADO.
- **52**: inverte o papel. A LLM faz o aluno que não sabe (agente ensinável), e o estudante aprende ensinando. É o único caso no corpus.
- **42, 32, 49**: o aluno nunca fala com a LLM. Ela produz vídeos e exercícios (42), provas (32) ou código com erros para a prova (49). Mostram um uso do lado do professor que quase não é estudado.
- **45, 29**: a LLM gerou o conteúdo *antes* da aula. O professor revisou e o sistema entregou as mensagens de erro (45) ou as dicas (29). Do ponto de vista do aluno não há LLM em tempo real, embora os títulos falem em "ChatGPT".
- **24**: a LLM simula uma equipe de desenvolvimento inteira (multiagente) para ensinar o ciclo de vida do software. É tarefa de engenharia, não de código.
- **27**: a tarefa estudada é *ensinar a fazer prompts* (1 h de treino) e ver o efeito numa tarefa de análise de dados. É o único caso em que *prompting* é o conteúdo da intervenção.
- **06**: o único estudo da educação básica com uso livre. É uma sessão de 50 min numa escola privada masculina, durante uma avaliação de laboratório.
- **67**: a LLM foi liberada inclusive durante provas em sala ("apoio à resolução de provas em sala"). Destoa de 39 e 49, em que as provas eram sem ferramenta.
- **15**: o arcabouço propõe a LLM como andaime metacognitivo nas três fases da autorregulação. Na execução, o ChatGPT só traduziu enunciados, consultou sintaxe e ajudou a depurar. Tarefa anunciada ≠ tarefa executada.

## Lacunas

- **Uso pelo professor quase não é estudado.** Só 8/64 geram exercícios/materiais e 3/64 apoiam avaliação somativa. Nenhum estudo mede o efeito da LLM no trabalho docente (tempo de preparo, qualidade das questões) como resultado principal.
- **Tarefa pedagógica mal descrita.** Em 26/64 a LLM é assistente geral sem função definida. Em 2/64 não há tarefa descrita, e em 6/64 não se sabe como a LLM chegou ao aluno. Em 13 e 59 a revisão humana teve de remover as tarefas que o extrator inferiu.
- **Educação básica.** 13/64, sem experimentos randomizados, quase todos com duração de até 8 semanas e sem estudos antes de 2025. Fundamental anos iniciais: 3 estudos, todos com Scratch.
- **Pós-graduação, cursos livres e formação técnica.** Só 2 estudos exclusivos de pós, 1 pré-universitário (53) e nenhum de ensino técnico ou profissional.
- **Disciplinas avançadas dentro do currículo.** Algoritmos e engenharia de software somam 8 artigos, e 6 deles são sessões fora de disciplina regular.
- **Contexto incompleto.** Faltam a linguagem em 12/64, a duração em 7/64 e o país em 14/64.
- **Brasil.** 3 estudos (12, 60, 64), nenhum da educação básica; só 12 tem grupo de comparação.

## Ameaças e cautelas

- **A codificação é minha e é única.** As categorias de tarefa, o modo de uso, o tipo de disciplina e as faixas foram atribuídos por um codificador, sem segunda codificação nem concordância medida. Fronteiras difíceis: TUT × EXP ("explicações" genéricas foram para TUT), FBK × DEP (feedback sobre erro de código foi para FBK quando o sistema avalia o código submetido; para DEP quando o aluno pede ajuda com o erro) e ASSIST (atribuído quando a LLM de uso geral é dada ao aluno sem função específica). O CSV permite refazer.
- **Tarefa declarada ≠ tarefa executada.** O campo registra o que o artigo descreve. Em ASSIST, a tarefa vem muitas vezes do autorrelato dos alunos (25, 57, 64) ou da codificação dos logs (35, 38), não do desenho.
- **Decisões da revisão humana.** A regra "Uso da LLM pouco descrito" (`categorias.md`) transformou inferências do extrator em NÃO INFORMADO (08, 09) ou encolheu o valor (13, 59). Isso reduz as categorias desses artigos. A regra "Mapeamento do nível de ensino" (pela série/idade, LDB) levou o 6º ano chinês (*primary school*) para anos finais (26, 36) e deixou 50 como NÃO INFORMADO. No agrupamento usei 50 como educação básica; sem ele, a básica cai para 12/64.
- **Nível pela série, não pelo nome da etapa.** Comparar com estudos que usam *primary/secondary* pode dar números diferentes.
- **N e duração.** Usei o N do estudo principal e a duração da intervenção com LLM. Vários artigos têm números divergentes (ver Pontos a conferir), e as faixas de 2, 32, 38 e 66 dependem de escolhas registradas abaixo.
- **País.** Só registrei o país quando aparece no valor ou em `obs`. Os 14 NÃO INFORMADO não querem dizer que o artigo omite o país (o PDF não foi aberto). A concentração na China (21/64 com Taiwan, HK e Macau) pode refletir as bases e a *string* de busca.
- **Contagem de artigos, não de peso.** Um artigo com 6 tarefas listadas pesa tanto quanto um com 1 tarefa central. As tabelas mostram presença, não intensidade.

## Sugestões para o relatório

- **Gráfico 1 — barras horizontais das tarefas** (eixo y: 10 categorias; eixo x: n de artigos), com a barra ASSIST destacada e nota "múltipla; soma > 64". Dados: tabela "Tarefas" (seção 1).
- **Gráfico 2 — mapa de calor tarefa × nível** (linhas: tarefas; colunas: anos iniciais, anos finais, médio, graduação, pós), com células em % dos artigos do nível, para não esconder a básica atrás do tamanho da graduação. Dados: cruzamento "Tarefa × nível".
- **Gráfico 3 — barras empilhadas de nível por ano** (2023–2026), mostrando que a básica só aparece a partir de 2025. Dados: script, tabela "Ano × nível agrupado".
- **Quadro — estudos da educação básica** (13 linhas: artigo, série/etapa LDB, país, linguagem, tarefa, modo, N, duração). É curto e útil para o leitor brasileiro.
- **Quadro — estudos brasileiros** (12, 60, 64 e 65 a confirmar).
- **Tabela de contexto** (tipo de disciplina, linguagem, faixas de N e duração) como caracterização do corpus, logo após a QP1.
- **Ligações com outras QPs:**
  - QP1: o modo de uso D × F é o mesmo corte "interface pronta × API dentro de ferramenta" pedido na QP1.
  - QP5: QP2 diz *para que* a LLM foi posta; QP5 diz *em que etapa* o aluno a usou e o que sobrou para ele. Os 26 ASSIST são justamente os casos em que a QP5 tem de reconstruir o uso a partir dos logs.
  - QP4 e QP7: estudos de sessão única (12) e de até 4 semanas (11) não conseguem medir retenção. Vale cruzar com o campo `Retenção`.
  - QP6: só 27 trata *prompting* como conteúdo; serve à discussão do "engenheiro de prompt".

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 03 | Disciplina ou contexto | Fases inconsistentes no próprio artigo (2 semanas de treino × treino nas semanas 3–4). Usei 6 semanas de intervenção. |
| 07 | Nível de ensino | `obs` registra "s-year" no PDF (provável *second-year*). |
| 12 | Nível de ensino | Graduação inferida ("disciplina inicial de CC"); o artigo não diz *undergraduate*. |
| 29 | Disciplina ou contexto | N diverge: 71 no texto, 63 na Tabela 5; controle do subgrupo baixo 16 × 15. |
| 32 | Disciplina ou contexto | N varia por fase (70 estudantes na opinião; "N = 140" na comparação de desempenho, que parece contar testes, não alunos). Usei 140 na faixa; com 70 o artigo muda de faixa (101–200 → 61–100). |
| 36 | Nível de ensino | Revisão mudou de anos iniciais para anos finais (6º ano). O `obs` ainda descreve as duas leituras. Coerente com 26, mas vale confirmar que a regra foi aplicada aos dois. |
| 38 | Disciplina ou contexto | Duração total não informada; só a de cada trabalho (2 semanas × 3). Classifiquei como NÃO INFORMADO. |
| 41 | Nível de ensino | Mistura graduação, pós e alunos não-CS sem distribuição. |
| 43 | Disciplina ou contexto | 11 semanas no método × "only 6 weeks" nas limitações. Usei 6. |
| 45 | Disciplina ou contexto | 7 semanas × "six-week instructional experiment". |
| 50 | Nível de ensino | "Middle school" sem série/idade = NÃO INFORMADO; contei como básica no agrupamento. |
| 51 | Disciplina ou contexto | Contagens de pedidos inconsistentes (759 × 776 × 778); 4 × 7 × 8 semanas citadas. |
| 52 | Nível de ensino | Graduação × pós não declarado (idade 18–27); ficou graduação. |
| 59 | Nível de ensino | "Graduate students" no curso intermediário pode ser graduação avançada. |
| 61 | Disciplina ou contexto | Tamanho dos grupos trocado entre texto (77/76) e Figura 1/Tabela 1 (76/77). |
| 65 | Disciplina ou contexto | Artigo em português, problemas traduzidos para português; país não registrado na extração. Provável estudo brasileiro; confirmar no PDF. |
| 05, 13, 17, 22, 24, 35, 41, 55 | Disciplina ou contexto | País não aparece no valor nem em `obs`; alguns devem estar nas afiliações (fora do escopo da extração). |
| 67 | Disciplina ou contexto | Texto diz C#, Figura 4 pede VB.NET. |
| 15 | Tarefa pedagógica | Arcabouço (Fig. 1) × execução (Fig. 7–8) divergem. A extração ficou com a execução, o que é correto, mas vale citar no texto. |
