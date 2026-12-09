# QP3 — Quais benefícios e limitações são reportados?

Fontes: `extracao/NN-extracao.json` (N = 64), campos `Benefícios reportados` e `Limitações reportadas`; apoio em `Dependência investigada` (só os `[citada]`), `Tipo de estudo`, `Avaliação de impacto` e `Desempenho medido sem LLM`. Contagens refeitas por `sintese/scripts/QP3.py`; codificação item a item em `sintese/QP3-codificacao.csv`.

**Unidade de contagem.** Cada campo foi quebrado em itens (separador `;`). Cada item recebeu uma natureza (benefícios) ou um grupo (limitações) e um ou mais temas. As tabelas contam **artigos** (um artigo entra uma vez por tema, mesmo com vários itens). Como um artigo cai em vários temas, as colunas somam mais de 64.

## Resposta curta

Todos os 64 estudos relatam algum benefício e alguma limitação. Os benefícios mais citados são ganho de **aprendizagem/desempenho** (43/64, 67%), **qualidade do apoio** (feedback imediato, explicações, disponível 24/7: 35/64, 55%) e **utilidade/aceitação** (35/64, 55%). Mas medido e percebido não andam juntos: aprendizagem foi medida em 34 estudos, enquanto a qualidade do apoio foi medida em 1 só e os ganhos para o professor em nenhum (0/13). Nas limitações, a mais comum da LLM é **errar ou alucinar** (42/64, 66%). Entre os estudantes, a mais comum é a **dependência excessiva** (32/64, 50%), mas só 15 estudos a observaram; os demais a citam como risco. Quase todos os estudos admitem limitações do próprio desenho (62/64): medida fraca (39), contexto único (38), amostra pequena (37) e curta duração (32).

## Cobertura

- **Matriz de viabilidade (QP3):** R = 51, P = 12 (05, 08, 13, 16, 27, 28, 34, 37, 43, 50, 55, 57), N = 1 (09).
- **O que a extração mostra:** os dois campos estão `OK` nos 64 artigos. Não há `NÃO INFORMADO` em `Benefícios reportados` nem em `Limitações reportadas`. O 09, marcado N na matriz, tem os dois campos preenchidos depois da revisão humana (ver "Pontos a conferir").

| Campo | OK | NÃO INFORMADO | Com bloco `revisao` |
|---|---:|---:|---|
| Benefícios reportados | 64 | 0 | 4 (09, 34, 37, 57) |
| Limitações reportadas | 64 | 0 | 3 (09, 32, 55) |
| Dependência investigada | 64 | 0 | 54 (regra de dependência aplicada a todos os "Sim") |

- **Volume:** 375 itens de benefício (mediana de 6 por artigo; mín. 2, máx. 10) e 528 itens de limitação (mediana de 8; mín. 3, máx. 17).
- **Relato incompleto de limitações.** Em três artigos não há seção de limitações e o extrator montou o campo a partir do texto (09, 32, 55; regra "Inconsistências internas e dados parciais" de `categorias.md`). Dois artigos não trazem nenhuma limitação do tipo `[estudo]` (23, 39).
- **Dependência:** 54 Sim (12 `[analisada]`, 42 `[citada]`) e 10 Não (08, 19, 23, 31, 32, 44, 45, 48, 60, 66). Aqui entram só os 42 `[citada]`; os 12 `[analisada]` ficam para a QP7.

## Resultados

### 1. Natureza dos benefícios

O extrator marcou cada benefício como `[medido]`, `[percebido]` ou como afirmação dos autores (`[interpretação dos autores]`, `[declarado]`, `[percebido pelos autores]` etc.). Mantivemos as três naturezas separadas.

| Natureza | Itens | Artigos com ≥ 1 item | % de N |
|---|---:|---:|---:|
| Medido | 163 | 59 | 92% |
| Percebido (alunos, professores, especialistas) | 171 | 47 | 73% |
| Afirmado ou interpretado pelos autores, sem dado próprio | 41 | 29 | 45% |

| Combinação no artigo | n | % de N | Artigos |
|---|---:|---:|---|
| Medido e percebido | 42 | 66% | 02, 04, 07, 09, 12, 13, 14, 15, 16, 17, 19, 21, 22, 24, 26, 27, 28, 29, 31, 32, 33, 35, 37, 38, 39, 41, 42, 44, 46, 47, 48, 51, 53, 56, 59, 60, 62, 63, 64, 65, 66, 67 |
| Só medido (com ou sem afirmação dos autores) | 17 | 27% | 01, 03, 05, 06, 08, 18, 20, 23, 36, 40, 43, 45, 50, 52, 54, 55, 57 |
| Nenhum benefício medido | 5 | 8% | 25, 34, 49, 58, 61 |

Quase todo estudo traz ao menos um benefício medido (59/64). Isso não quer dizer que o benefício principal seja medido: "medido" inclui escalas de autorrelato (motivação, autoeficácia, carga cognitiva), desempenho em tarefa feita com a LLM aberta e indicadores técnicos da ferramenta. Esses detalhes aparecem no cruzamento por tema (seção 2).

Quase metade dos itens é percepção (171/375, 46%). Um em cada nove itens é afirmação dos autores sem dado (41/375, 11%), como "o feedback imediato reduz a frustração" (01) ou "reduz a carga cognitiva" (26, 37).

Os cinco estudos sem benefício medido são casos à parte. Em dois deles o desempenho medido foi **negativo** e o campo de benefícios só traz percepções: no 61 o grupo com ChatGPT teve pós-teste menor que o controle, e no 25 a frequência de uso se correlacionou negativamente com as notas das provas.

### 2. Benefícios por tema, separando medido e percebido

| Tema | Medido n | Percebido n | Autores n | Algum (n, % de N) | Artigos com o tema medido | Artigos só com percepção/afirmação |
|---|---:|---:|---:|---:|---|---|
| Aprendizagem e desempenho (pós-teste, prova, nota, conhecimento, HOTS/PC, compreensão) | 34 | 16 | 4 | 43 (67%) | 01, 03, 05, 07, 08, 12, 13, 16, 17, 18, 20, 21, 22, 23, 24, 26, 27, 28, 29, 33, 35, 41, 42, 43, 46, 48, 52, 54, 55, 57, 59, 62, 64, 67 | 09, 34, 49, 53, 56, 58, 60, 63, 66 |
| Qualidade do apoio (feedback/resposta imediata, 24/7, explicações claras e personalizadas) | 1 | 27 | 8 | 35 (55%) | 23 | 01, 04, 07, 09, 14, 16, 17, 18, 19, 21, 24, 25, 26, 27, 28, 31, 34, 35, 36, 37, 38, 43, 44, 47, 50, 51, 53, 54, 56, 59, 60, 61, 64, 67 |
| Utilidade, usabilidade, aceitação, intenção de uso; precisão técnica | 7 | 29 | 2 | 35 (55%) | 17, 27, 28, 29, 32, 48, 51 | 04, 12, 13, 14, 16, 21, 22, 24, 25, 31, 33, 34, 35, 37, 38, 39, 41, 42, 47, 49, 56, 57, 58, 59, 61, 64, 65, 66 |
| Eficiência e êxito na tarefa feita com a LLM (tempo, conclusão, acertos, menos erros, qualidade do produto) | 32 | 7 | 1 | 34 (53%) | 02, 03, 04, 06, 12, 13, 14, 23, 24, 27, 29, 31, 32, 35, 37, 38, 39, 40, 45, 47, 50, 51, 52, 53, 54, 55, 56, 59, 60, 65, 66, 67 | 25, 44 |
| Motivação, engajamento, interesse, satisfação | 9 | 19 | 4 | 28 (44%) | 01, 03, 07, 15, 17, 23, 48, 62, 63 | 02, 04, 06, 12, 16, 22, 24, 25, 26, 27, 29, 37, 41, 42, 46, 50, 51, 58, 66 |
| Outros (criatividade, colaboração, perfis de uso, prompting, equidade) | 12 | 13 | 10 | 27 (42%) | 04, 05, 06, 09, 19, 27, 36, 40, 43, 55, 56, 62 | 02, 07, 12, 22, 33, 38, 45, 46, 49, 50, 51, 58, 63, 64, 65 |
| Autonomia, autorregulação, metacognição, reflexão | 9 | 11 | 7 | 22 (34%) | 03, 07, 15, 19, 36, 37, 52, 55, 62 | 04, 17, 20, 22, 25, 27, 28, 40, 45, 50, 60, 63, 64 |
| Autoeficácia e confiança | 7 | 9 | 1 | 16 (25%) | 01, 15, 26, 43, 44, 52, 54 | 14, 17, 22, 35, 37, 46, 62, 63, 66 |
| Menos carga cognitiva, frustração, ansiedade ou medo de perguntar | 2 | 8 | 6 | 16 (25%) | 03, 44 | 01, 02, 15, 23, 24, 25, 26, 29, 34, 37, 38, 56, 62, 63 |
| Ganhos para o professor ou a instituição (menos carga docente, materiais, escala, custo) | 0 | 10 | 4 | 13 (20%) | — | 04, 19, 28, 29, 32, 41, 42, 45, 46, 48, 51, 56, 66 |

O ganho de **aprendizagem** é o benefício mais relatado e também o mais medido (34 medidos de 43). O tema seguinte em medida é a **eficiência na tarefa** (32 medidos): os alunos terminam mais rápido, acertam mais e erram menos **enquanto usam a LLM** (13, 14, 39, 45, 50, 65, 66). Isso mede o desempenho do conjunto aluno + LLM, não o que o aluno aprendeu. Os dois temas se sobrepõem em vários estudos, mas não são a mesma coisa.

Os mecanismos que os estudos usam para explicar o ganho quase nunca são medidos. É o caso do **feedback imediato e das explicações claras** (35 estudos, 1 medido: o tempo de resposta do sistema no 23), da **redução de carga cognitiva** (16 estudos, 2 medidos: 03 e 44) e da **economia de trabalho do professor** (13 estudos, nenhum medido). Esses itens vêm de questionários, entrevistas ou da discussão dos autores.

Os benefícios **afetivos** (motivação, autoeficácia) foram "medidos" em 9 e 7 estudos, quase sempre por escala Likert de autorrelato (15, 44, 52, 54, 62). Na prática, a fronteira entre medido e percebido é estreita nesses temas.

### 3. Limitações por grupo

| Grupo (etiqueta do extrator) | Artigos | % de N | Itens | Artigos sem nenhum item do grupo |
|---|---:|---:|---:|---|
| `[LLM]` | 54 | 84% | 149 | 01, 03, 05, 08, 18, 34, 43, 55, 57, 63 |
| `[estudantes]` | 50 | 78% | 121 | 01, 03, 07, 08, 16, 18, 19, 23, 28, 32, 37, 44, 53, 66 |
| `[estudo]` | 62 | 97% | 258 | 23, 39 |

Quase metade dos itens de limitação é sobre o desenho do próprio estudo (258/528, 49%). Quatro artigos não trazem limitação nem da LLM nem dos estudantes (01, 03, 08, 18): só falam do estudo.

#### 3a. Limitações `[LLM]`

| Tema | n | % de N | Artigos |
|---|---:|---:|---|
| Erros, imprecisão, alucinação, código incorreto ou com bugs | 42 | 66% | 02, 04, 07, 09, 12, 13, 15, 16, 17, 19, 22, 24, 25, 26, 27, 28, 32, 33, 35, 37, 38, 39, 41, 42, 46, 47, 48, 49, 50, 51, 52, 53, 54, 56, 58, 59, 60, 61, 62, 64, 65, 66 |
| Falha em tarefas complexas, avançadas ou de domínio específico | 19 | 30% | 04, 06, 09, 12, 21, 23, 24, 32, 37, 41, 44, 45, 47, 51, 56, 61, 65, 66, 67 |
| Resposta pedagogicamente inadequada (solução pronta, além do nível ou do conteúdo do curso, longa ou confusa) | 19 | 30% | 14, 17, 19, 21, 24, 25, 26, 29, 38, 46, 48, 51, 53, 54, 59, 61, 62, 66, 67 |
| Outras | 16 | 25% | 04, 12, 17, 19, 23, 36, 40, 42, 45, 46, 51, 52, 53, 56, 62, 66 |
| Inconsistência, falta de contexto ou memória, não se adapta ao aluno | 15 | 23% | 20, 22, 25, 26, 27, 28, 29, 31, 38, 47, 48, 51, 52, 61, 62 |
| Vieses, privacidade, ética, transparência | 9 | 14% | 07, 12, 27, 32, 42, 47, 52, 56, 58 |
| Custo, latência, recursos, modelo pago ou plataforma | 9 | 14% | 17, 23, 25, 26, 28, 44, 50, 51, 66 |

Errar é a limitação de LLM mais frequente, com folga (42/64). Em geral ela aparece como frase genérica ("pode gerar código incorreto"). Poucos estudos **quantificam** o erro: 22 (8,7% de erros de sistema; 70% de acurácia ao avaliar linguagem natural), 29 (estabilidade das dicas entre 71% e 86%), 39 (tipologia de falhas: 55,9% uso indevido de API, 43,4% lógica), 51 (menos de 6 alucinações em 778 submissões) e 32 (60% dos instrutores relatam imprecisões).

Em segundo lugar, empatados, vêm a **falha em tarefas complexas** e a **resposta pedagogicamente inadequada** (19 cada). A segunda é a mais ligada ao ensino: a LLM entrega a solução em vez de dar dica (25, 26), usa conteúdo que o curso ainda não ensinou (25, 53, 59, 61) ou escreve demais (24, 53, 67). Ela conversa com o grau de restrição da QP5.

Custo, latência e ética aparecem pouco (9 cada).

#### 3b. Limitações `[estudantes]`

Os itens foram separados em "observado no estudo" e "risco ou preocupação". A separação usa os termos de modalização do próprio item ("risco", "pode", "possível", "preocupação", "literatura"); é uma aproximação (ver "Ameaças e cautelas").

| Tema | n | % de N | Observado n | Só risco n | Artigos (observado) | Artigos (só risco) |
|---|---:|---:|---:|---:|---|---|
| Dependência excessiva, uso passivo ou acrítico, menos esforço ou pensamento crítico | 32 | 50% | 15 | 17 | 02, 05, 06, 14, 25, 36, 38, 39, 43, 46, 50, 55, 56, 61, 64 | 09, 13, 21, 24, 26, 29, 34, 35, 42, 49, 52, 54, 57, 58, 59, 62, 63 |
| Carga, esforço, frustração, ansiedade ou confiança menor | 15 | 23% | 11 | 4 | 02, 14, 15, 17, 22, 25, 31, 41, 45, 59, 61 | 09, 36, 48, 63 |
| Falta de habilidade para usar a LLM (prompts, digitação, treino) | 12 | 19% | 11 | 1 | 06, 26, 27, 33, 35, 36, 39, 47, 60, 62, 65 | 49 |
| Efeito negativo observado no desempenho ou na aprendizagem | 10 | 16% | 10 | 0 | 13, 25, 35, 39, 49, 55, 57, 59, 61, 62 | — |
| Outras | 10 | 16% | 9 | 1 | 02, 12, 40, 45, 51, 54, 56, 59, 65 | 47 |
| Dificuldade de entender, verificar ou corrigir a saída da LLM | 9 | 14% | 6 | 3 | 14, 17, 38, 39, 49, 64 | 24, 36, 52 |
| Integridade acadêmica (cola, plágio, mau uso) | 8 | 12% | 4 | 4 | 12, 46, 64, 67 | 33, 52, 55, 56 |
| Menos colaboração, comunicação, criatividade ou contato humano | 6 | 9% | 3 | 3 | 04, 14, 43 | 20, 24, 52 |

**Dependência excessiva** está na lista de limitações de metade do corpus (32/64), mas em mais da metade desses estudos (17/32) ela é dita como risco, não como algo que o estudo viu. Os 15 "observados" vão de evidências fortes a fracas. Há logs de cópia e perfis de uso (05, 36, 39), notas de projeto e entrevistas (14), percentual de alunos que apontam a dependência como problema (46: 63% no grupo A, 43% no B) e observação dos autores sem instrumento (02, 06, 50).

**Integridade acadêmica** aparece pouco (8/64) e nunca com dado de ocorrência. Os itens são relatos de tentativa (12: alunos tentando "enganar" a IA para obter código malicioso) ou preocupações.

As limitações **afetivas** e de **habilidade de uso** são quase sempre observadas: frustração quando a sugestão leva a erro (15), mais esforço mental no modo com IA (22, 31, 41), dificuldade de escrever prompts (26, 27, 47, 60, 62). Lidas juntas, elas indicam que usar a LLM bem é uma habilidade que os alunos ainda não têm. Isso conversa com a QP6 (competência de *prompting*).

#### 3c. Limitações `[estudo]`

| Tema | n | % de N | Artigos |
|---|---:|---:|---|
| Medida fraca (autorrelato, instrumento pouco confiável ou pouco sensível, avaliação limitada) | 39 | 61% | 02, 03, 04, 05, 07, 08, 09, 14, 15, 18, 20, 21, 22, 24, 25, 26, 27, 28, 29, 31, 36, 37, 38, 40, 41, 42, 43, 45, 46, 48, 49, 52, 54, 58, 60, 61, 62, 63, 65 |
| Contexto único (uma instituição, curso, linguagem, país ou ferramenta) | 38 | 59% | 01, 02, 03, 05, 06, 07, 08, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 26, 29, 35, 36, 37, 40, 41, 42, 44, 46, 49, 54, 56, 58, 59, 62, 63, 65 |
| Amostra pequena ou de conveniência | 37 | 58% | 03, 06, 08, 13, 14, 16, 17, 18, 20, 24, 25, 26, 28, 29, 31, 33, 34, 36, 37, 40, 41, 43, 44, 46, 48, 50, 52, 53, 54, 58, 59, 60, 62, 64, 65, 66, 67 |
| Curta duração; sem longo prazo, retenção ou transferência | 32 | 50% | 01, 02, 03, 06, 07, 12, 13, 15, 17, 18, 20, 22, 24, 26, 27, 34, 37, 38, 40, 42, 43, 44, 48, 49, 52, 54, 55, 58, 62, 63, 66, 67 |
| Desenho fraco (sem controle, sem randomização, sem pré-teste, causalidade não estabelecida, confundidores) | 25 | 39% | 02, 06, 13, 14, 15, 16, 17, 21, 22, 33, 37, 40, 41, 42, 44, 45, 47, 48, 49, 51, 52, 53, 54, 58, 64 |
| Variáveis não controladas (conhecimento prévio, gênero, demografia, uso real da LLM) | 25 | 39% | 05, 06, 08, 09, 13, 14, 15, 19, 21, 25, 26, 27, 28, 31, 36, 37, 40, 42, 45, 48, 52, 54, 59, 61, 67 |
| Resultados preliminares, parciais ou não significativos | 21 | 33% | 02, 03, 07, 15, 18, 26, 28, 29, 32, 33, 34, 41, 44, 50, 51, 54, 56, 57, 58, 60, 63 |
| Outras | 19 | 30% | 03, 13, 14, 16, 19, 21, 28, 29, 33, 36, 42, 49, 52, 53, 56, 59, 60, 62, 64 |
| Efeito novidade | 4 | 6% | 01, 48, 58, 63 |

Os quatro problemas mais citados aparecem cada um em metade ou mais do corpus: medida fraca, contexto único, amostra pequena e curta duração. Eles se repetem estudo após estudo. A "curta duração" importa para a QP7: 32 estudos reconhecem que não sabem se o ganho dura.

O **efeito novidade** quase não é citado (4/64), embora a maioria das intervenções dure poucas semanas e use uma ferramenta nova para os alunos. Uma leitura possível é que os autores subestimam esse efeito.

Vários estudos registram **resultados nulos como limitação** e não como resultado (03, 15, 18, 54, 56, 58, 63). Exemplos: "CTt sem diferença significativa" (03) e "sem ganho mensurável de recordação" (58). Quem lê só os benefícios não vê esses nulos.

## Cruzamentos

### C1. Benefício de aprendizagem medido × desempenho medido sem LLM

Denominador: os 34 estudos com benefício de aprendizagem/desempenho `[medido]`.

| `Desempenho medido sem LLM` | n | % de 34 | Artigos |
|---|---:|---:|---|
| Sim | 17 | 50% | 05, 12, 13, 16, 17, 21, 22, 28, 29, 35, 41, 42, 48, 52, 59, 62, 67 |
| NÃO INFORMADO | 13 | 38% | 01, 03, 07, 08, 24, 26, 27, 33, 43, 46, 54, 55, 57 |
| Não | 4 | 12% | 18, 20, 23, 64 |

Só metade dos benefícios de aprendizagem medidos vem de estudos em que houve alguma medida com a LLM indisponível. Nos 13 `NÃO INFORMADO`, o artigo não diz se o aluno tinha a LLM à mão no pós-teste (regra "Silêncio sobre as condições da medida", `categorias.md`). Nos 4 "Não", o ganho é de autorrelato (18, 20), de tarefa no sistema (23) ou de taxa de aprovação antes e depois das LLMs, sem ligação causal (64).

Mesmo entre os 17 "Sim", o benefício nem sempre é uniforme. No 17 o pós-teste sem suporte não teve diferença (1,4 × 0,8; p = 0,789). No 21 nada mudou ("uso não prejudicou"). No 59 os iniciantes com ChatGPT foram **piores** nas provas. A direção do resultado fica para a QP4.

### C2. Benefícios medidos × percebidos, por tema

Resumo da tabela da seção 2, na ordem da distância entre falar e medir:

| Tema | Algum | Medido | Medido / algum |
|---|---:|---:|---:|
| Eficiência na tarefa com LLM | 34 | 32 | 94% |
| Aprendizagem e desempenho | 43 | 34 | 79% |
| Autoeficácia e confiança | 16 | 7 | 44% |
| Autonomia e autorregulação | 22 | 9 | 41% |
| Motivação e engajamento | 28 | 9 | 32% |
| Utilidade e aceitação | 35 | 7 | 20% |
| Menos carga, frustração, ansiedade | 16 | 2 | 13% |
| Qualidade do apoio (feedback imediato, explicações) | 35 | 1 | 3% |
| Ganhos para o professor | 13 | 0 | 0% |

Os resultados (eficiência, desempenho) são medidos. Os mecanismos que os explicariam (feedback imediato, menos carga, menos trabalho do professor) são quase só percebidos ou afirmados. Os estudos mostram que o resultado melhora, mas raramente mostram por quê.

### C3. Dependência `[citada]` × aparece nas limitações

| `Dependência investigada` | Artigos | Trazem dependência nas limitações `[estudantes]` | Não trazem |
|---|---:|---:|---|
| `[citada]` | 42 | 21 | 01, 03, 04, 07, 12, 15, 16, 17, 18, 20, 27, 28, 33, 37, 40, 41, 47, 51, 53, 65, 67 |
| `[analisada]` (QP7) | 12 | 11 | 22 |
| Não menciona | 10 | 0 | 08, 19, 23, 31, 32, 44, 45, 48, 60, 66 |

Metade dos estudos que citam a dependência (21/42) não a coloca entre suas limitações. Nesses estudos o tema fica na introdução, como motivação do desenho (01, 03, 17, 18) ou como risco genérico da literatura (15, 16). Somando citada e analisada, o tema aparece em 54/64 (84%) dos estudos, mas só 15 relatam algo observado (seção 3b) e só 12 o analisam nos resultados (QP7).

### C4. Limitações `[estudo]` mais frequentes (base para a validade do mapeamento)

| Problema | n | % de N |
|---|---:|---:|
| Medida fraca | 39 | 61% |
| Contexto único | 38 | 59% |
| Amostra pequena | 37 | 58% |
| Curta duração / sem longo prazo | 32 | 50% |
| Desenho fraco | 25 | 39% |
| Variáveis não controladas | 25 | 39% |
| Resultados preliminares ou não significativos | 21 | 33% |
| Efeito novidade | 4 | 6% |

Desenho fraco aparece tanto em quase-experimentos (8) quanto em experimentos (4) e em estudos de ferramenta (3). Nem os rótulos "experimento" ou "quase-experimento" garantem um desenho que os próprios autores considerem sólido.

### C5. Estudos com efeito negativo observado

Denominador: os 10 estudos com limitação `[estudantes]` de efeito negativo observado no desempenho ou na aprendizagem.

| Artigo | Tipo de estudo | Desempenho sem LLM | O que foi visto |
|---|---|---|---|
| 13 | quase-experimento | Sim | ganhos conceituais não uniformes, apesar do código melhor com ChatGPT |
| 25 | métodos mistos | Sim | frequência de uso correlacionada negativamente com notas de prova (n = 231) |
| 35 | experimento | Sim | iniciantes concluem a tarefa sem entender a solução; intermediários com ChatGPT entendem pior |
| 39 | métodos mistos | Sim | "competency hollowing": acerto alto na tarefa com IA, sem melhora na prova sem LLM |
| 49 | NÃO INFORMADO | NÃO INFORMADO | desempenho menor ao corrigir código gerado por LLM do que em tarefa tradicional |
| 55 | experimento | NÃO INFORMADO | o grupo de uso livre teve efeito quase nulo ou negativo na depuração (d = −0,1) |
| 57 | survey | NÃO INFORMADO | iniciantes que usaram GenAI foram pior; reprovação subiu para ~50% |
| 59 | experimento | Sim | iniciantes com ChatGPT piores nas provas supervisionadas |
| 61 | quase-experimento | Sim | grupo com ChatGPT com pós-teste, fluxo e autoeficácia menores |
| 62 | quase-experimento | Sim | alunos com baixa motivação autônoma não se beneficiaram |

Sete dos 10 têm medida sem LLM (13, 25, 35, 39, 59, 61, 62). Os efeitos negativos aparecem justamente onde se tirou a LLM da mão do aluno, e se concentram em **iniciantes** (35, 57, 59). Isso conversa com a QP7 e a QP8.

## Achados principais

1. **O ganho de aprendizagem é o benefício mais relatado e o mais medido, mas só metade das medidas foi feita sem a LLM.** São 43/64 estudos com o tema e 34 com medida; destes, 17 tiveram medida sem LLM, 13 não dizem e 4 não tiveram (05, 12, 16, 17, 22, 59, 62 / 01, 07, 26, 55 / 18, 20, 23, 64).
2. **O resto dos ganhos medidos é eficiência na tarefa feita com a LLM aberta.** São 32 estudos com tempo menor, mais acertos e menos erros durante o uso (13, 14, 39, 45, 50, 65, 66). Esses números medem o conjunto aluno + LLM e não podem ser lidos como aprendizagem.
3. **Os mecanismos que os estudos usam para explicar o benefício quase nunca são medidos.** Feedback imediato e explicações: 35 estudos, 1 medido (23). Menos carga cognitiva: 16 estudos, 2 medidos (03, 44). Menos trabalho para o professor: 13 estudos, nenhum medido (19, 29, 32, 45, 51).
4. **Errar é a limitação da LLM citada por quase todos, mas raramente quantificada.** São 42/64 estudos (66%); só 5 dão números sobre a taxa de erro (22, 29, 32, 39, 51). Depois vêm a falha em tarefas complexas e a resposta pedagogicamente inadequada, 19 estudos cada (25, 26, 53, 59, 61).
5. **A dependência excessiva é a limitação dos estudantes mais citada e a menos observada.** Está em 32/64 estudos, mas só 15 relatam algo visto no próprio estudo (05, 14, 36, 39, 46); 17 a tratam como risco. Metade dos que a citam como risco (21/42) nem a lista nas limitações.
6. **Dez estudos observaram efeito negativo, sobretudo em iniciantes e quando a LLM foi retirada.** Os mais claros são 25, 39, 59 e 61 (prova sem LLM pior ou estável), além de 35 e 57 (iniciantes). Sete dos 10 têm medida sem LLM.
7. **Os próprios autores dizem que a evidência é frágil.** Medida fraca 39/64, contexto único 38/64, amostra pequena 37/64, curta duração 32/64 (03, 24, 37, 40, 58). Só 4 citam efeito novidade (01, 48, 58, 63).
8. **Parte dos resultados nulos está registrada como "limitação", não como resultado.** Acontece em 7 estudos (03, 15, 18, 54, 56, 58, 63). A lista de benefícios, sozinha, dá uma imagem mais positiva que os dados.

## Casos que destoam

- **61 (quase-experimento, amostra só de meninas).** O grupo com ChatGPT teve pós-teste, fluxo e autoeficácia **menores** que o controle. O campo de benefícios só traz que o ChatGPT é "útil e sempre disponível" (percebido).
- **59 (experimento).** Iniciantes com ChatGPT foram piores nas provas supervisionadas (d = 0,745 na intermediária), enquanto as tarefas de casa dos intermediários saíram "praticamente impecáveis". É o contraste mais nítido entre desempenho com e sem LLM.
- **39 (métodos mistos, China).** O código gerado por IA teve acurácia de 0,803, contra 0,644 do código escrito pelo aluno, mas a prova sem LLM não melhorou. Os autores chamam isso de *competency hollowing*. O uso frequente subiu de 4,5% para 89,5%.
- **25 (métodos mistos).** Os alunos acham os assistentes rápidos e úteis (72%), mas a frequência de uso se correlaciona negativamente com todas as provas. Não há nenhum benefício medido.
- **21 (experimento) e 15 (experimento).** Nenhuma diferença de desempenho entre quem usou e quem não usou ChatGPT (21: todas as hipóteses nulas aceitas; 15: p = 0,788). No 15, o benefício fica em motivação e engajamento por autorrelato.
- **17 e 19.** Benefícios no processo (engajamento, mais elementos apoiados aplicados, regulação), mas o pós-teste ficou sem diferença (17: p = 0,789; 19: p = 0,117).
- **35 (experimento).** A solução completa gerada pela LLM aumentou o desempenho na tarefa (495 × 206,7), mas 4 de 6 iniciantes ficaram com compreensão fraca. Os intermediários com ChatGPT entenderam pior que os sem.
- **14 (dois estudos).** Os projetos com ChatGPT ficaram mais completos e mais rápidos, mas menos criativos (de 5,0 para 3,0) e com menos colaboração na equipe.
- **58 (piloto controlado).** Mais engajamento e mais utilidade percebida, mas nenhum ganho de recordação. Os autores destacam que o sistema não aumentou a confiança, o que leem como sinal de que não incentiva dependência.

## Lacunas

- **O porquê do benefício não é testado.** Feedback imediato, menos carga e explicações personalizadas são citados em 35, 16 e 35 estudos e medidos em 1, 2 e 1 (seção C2).
- **O ganho do professor é só promessa.** São 13 estudos e nenhuma medida de tempo, custo ou carga docente.
- **Os erros da LLM raramente são medidos no contexto de ensino.** São 42 estudos que citam erro e 5 que o quantificam. Nenhum mede quantas vezes o aluno **aceitou** uma resposta errada.
- **A integridade acadêmica não é medida.** São 8 estudos, nenhum com dado de ocorrência.
- **Equidade, ética e custo aparecem pouco** (ética/viés 9/64; custo e infraestrutura 9/64). Como os melhores modelos são pagos (25, 44), o acesso pode ser desigual, e nenhum estudo examina isso.
- **Faltam efeitos de longo prazo e retenção.** Metade dos estudos (32/64) diz não saber se o ganho dura (detalhe na QP7).
- **Os efeitos colaterais são pouco explorados:** criatividade, colaboração e contato humano aparecem em 6/64 (04, 14, 20, 24, 43, 52).

## Ameaças e cautelas

- **Viés de relato.** O campo registra o que os autores escolheram dizer. Benefícios tendem a ser listados com detalhe e limitações de forma genérica; três artigos nem têm seção de limitações (09, 32, 55).
- **"Medido" não é sinônimo de "aprendizagem medida sem LLM".** A etiqueta `[medido]` do extrator inclui escalas de autorrelato (motivação, autoeficácia, carga), desempenho em tarefa com a LLM aberta e indicadores técnicos da ferramenta. Por isso o tema "eficiência na tarefa" foi separado de "aprendizagem", e o cruzamento C1 foi feito com `Desempenho medido sem LLM`.
- **Contagem de votos.** As tabelas contam estudos que **relatam** um tema, não o tamanho nem a qualidade da evidência. Um estudo de 18 alunos (28) pesa o mesmo que um de 231 (25).
- **Codificação feita por uma pessoa, com regras de palavra-chave e correções manuais.** O script registra cada correção (`OVR_B`, `OVR_L`, `OVR_N`). A separação "observado × risco" nas limitações `[estudantes]` usa termos de modalização ("risco", "pode", "possível", "preocupação", "literatura") e pode errar em itens mistos. O tema "Outras" tem tamanho relevante (27 benefícios, 16 `[LLM]`, 19 `[estudo]`), o que indica categorias que não cobrem tudo.
- **Recodificação de etiquetas.** Em 6 itens a etiqueta do extrator não correspondia ao conteúdo e o item foi contado em outro grupo (ver "Pontos a conferir"). Os itens `[ferramenta]` do 66 foram contados como `[LLM]`.
- **Regra de dependência (`categorias.md`, "Fronteira das definições de Sim/Não").** Sim vale mesmo quando o tema só é citado como risco ou motivação. Por isso 42 estudos estão como `[citada]`, um número alto que mede presença do tema, não investigação.
- **Regra "Silêncio sobre as condições da medida".** Ela deixou 13 dos 34 benefícios de aprendizagem medidos sem saber se havia LLM na medida (C1). A proporção real de ganhos "sem LLM" pode ser maior ou menor que 17/34.
- **Unidade item.** A quebra por `;` às vezes separa o que era um item só (04: "d de Cohen" ficou sozinho) ou junta dois temas num item. Isso afeta a contagem de itens, mas pouco a contagem por artigo.

## Sugestões para o relatório

- **Gráfico 1, barras empilhadas horizontais: benefício por tema × natureza.** Eixo y com os 10 temas; eixo x com o número de artigos; três segmentos (medido, percebido, autores). Fonte: tabela da seção 2, ou `QP3-codificacao.csv` (`categoria` = `MED:DES`, `PER:APO` etc.). É a figura que mostra a distância entre falar e medir.
- **Gráfico 2, três painéis de barras horizontais: limitações por grupo** (`[LLM]`, `[estudantes]`, `[estudo]`), cada um com seus temas, ordenados por n. Fonte: seções 3a a 3c.
- **Quadro: dependência citada × observada × analisada.** Três colunas (42 citada, 15 observada nas limitações, 12 analisada), ponte direta com a QP7.
- **Quadro de casos que destoam** (61, 59, 39, 25, 21, 15), com tipo de estudo, medida sem LLM e achado. Pode virar um quadro comum com a QP4.
- **Seção de ameaças à validade do mapeamento:** usar a tabela C4. Os mesmos problemas dos estudos primários (amostra pequena, contexto único, curta duração) limitam o que o mapeamento pode concluir.
- **Pontes com outras QPs:**
  - QP4: a direção dos resultados e a natureza da medida explicam por que "benefício de aprendizagem" ≠ "efeito comprovado".
  - QP5: a limitação "solução pronta / além do nível" liga-se ao grau de restrição e ao papel da LLM.
  - QP6: a "falta de habilidade de usar a LLM" sugere *prompting* e verificação como competência a ensinar.
  - QP7: a dependência, a curta duração e os 7 estudos negativos com medida sem LLM.
  - QP8: os efeitos negativos concentrados em iniciantes (35, 57, 59) e em alunos de baixa motivação (62).

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 09 | Matriz de viabilidade × Benefícios/Limitações | A matriz marca QP3 = N, mas a extração tem os dois campos preenchidos (revisados). O benefício `[medido]` "ChatGPT obteve 22/23" é desempenho da LLM, não do aluno; foi contado em "Outros". |
| 13 | Limitações | Etiqueta `[estudante]` (singular), fora do padrão. |
| 15 | Limitações | "sem ganho significativo de conhecimento" está etiquetado `[LLM]`; é resultado nulo do estudo. Contado como `[estudo]`. |
| 18 | Limitações | "não houve diferença significativa em criatividade" está etiquetado `[LLM]`; é resultado nulo. Contado como `[estudo]`. |
| 20 | Limitações | Etiqueta mista `[LLM/estudantes]`; o item (chatbot como barreira à comunicação entre pares) foi contado como `[estudantes]`. |
| 55 | Limitações | Três itens etiquetados `[LLM]` falam do uso pelos alunos (dependência, efeito d = −0,1 na depuração, plágio); contados como `[estudantes]`. Além disso, o tamanho de efeito diverge: d = 1,45 no resumo e d = 2,1/1,9/2,3 na Tabela 3. |
| 66 | Limitações | Etiqueta `[ferramenta]` (3 itens), fora das três etiquetas; contados como `[LLM]`. |
| 03, 15, 18, 54, 56, 58, 63 | Limitações | Resultados nulos registrados como limitação `[estudo]`. Vale conferir se também aparecem em `Resultados reportados` (QP4). |
| 32 | Benefícios | "média de 85% nos testes do ChatGPT vs 70% nos manuais" foi contado como benefício `[medido]`, mas nota maior num teste diferente pode indicar teste mais fácil, não mais aprendizagem. Sem p-valor. |
| 34 | Benefícios | O resumo afirma melhor compreensão e resolução de problemas, mas o corpo não apresenta esses dados (revisão: INCOMPLETO). |
| 37 | Benefícios | Contradição interna registrada na revisão: o resumo atribui maior facilidade de uso à IA generativa, mas a Tabela 6 mostra o contrário. |
| 64 | Benefícios | A taxa de aprovação antes e depois das LLMs (0,47 → 0,77) está como benefício `[medido]` de aprendizagem, mas os próprios autores dizem não haver relação causal (pandemia, mudanças curriculares). |
| 02, 37 | Benefícios | Itens sem etiqueta própria herdariam `[percebido]`, mas o texto diz "afirmado pelos autores" ou "interpretação teórica dos autores"; contados como afirmação dos autores. |
| 23, 39 | Limitações | Nenhuma limitação `[estudo]`. No 23 os três itens `[LLM]` falam do sistema (recursos, grafo de conhecimento), não do modelo. |
