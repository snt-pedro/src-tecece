# QP8 — Fatores do estudante: que características prévias dos estudantes (conhecimento prévio de programação, leitura e escrita, matemática, experiência com IA) os estudos consideram, e como elas moderam o uso da LLM e os ganhos de aprendizagem?

Números gerados por `sintese/scripts/QP8.py`; codificação em `sintese/QP8-codificacao.csv`. N = 64.

## Resposta curta

A maioria dos estudos não olha para o estudante: 38/64 (59,4%) não analisam nenhuma característica prévia, e outros 7 (10,9%) só usam o pré-teste como controle estatístico. Apenas 19/64 (29,7%) segmentam, comparam ou testam moderação, e só 5 (7,8%) testam a interação formalmente (15, 37, 38, 48, 62). O fator quase único é o conhecimento prévio (21/64; 14 o usam para segmentar); leitura/compreensão de texto e experiência com IA não são analisados em nenhum estudo, e matemática em um só (06, sem efeito). Sobre o conhecimento prévio, os resultados se dividem: os estudos com medida sem LLM e grupo de comparação apontam que iniciantes ganham menos ou são prejudicados (48, 59), enquanto os "iniciantes ganham mais" vêm de tarefa com a LLM aberta ou sem grupo de comparação (35, 41) ou de medida sem condição clara (29). No modo de uso, o padrão é mais estável: quem sabe menos usa mais a LLM e pede mais a solução pronta (05, 35, 38, 51, 57).

## Cobertura

**Matriz de viabilidade (QP8):** R = 20 (31,2%), P = 0, N = 44 (68,8%). A extração bate com a matriz em linhas gerais, com dez divergências (ver "Pontos a conferir"): 40 e 42 estão como R, mas a extração diz "Nenhum"; 03, 07, 15, 18, 19, 51, 54 e 63 estão como N, mas a extração registra algum fator.

**O que a extração mostra:**

| Campo | OK | NÃO INFORMADO | NÃO SE APLICA | revisados à mão |
|---|---|---|---|---|
| Fatores do estudante analisados | 64 (26 com fator; 38 "Nenhum") | 0 | 0 | 11 |
| Efeito diferencial reportado | 19 (29,7%) | 7 (10,9%) | 38 (59,4%) | 13 |

- O "Nenhum" (38) não é falta de dado: é o resultado. Pela regra de `categorias.md` ("Fatores prévios usados só como controle"), uso só para equilibrar grupos ou checar linha de base conta como "Nenhum".
- Os 7 `NÃO INFORMADO` em efeito diferencial (03, 07, 18, 19, 52, 54, 63) são estudos que analisaram um fator só como covariável (ou pareamento) e não relatam se o efeito variou com ele. Pela mesma regra: fator analisado sem relato de diferença = `NÃO INFORMADO`; sem fator = `NÃO SE APLICA`.

## Resultados

### 1. Como os fatores são usados

| Uso mais forte no artigo | n | % de N | artigos |
|---|---|---|---|
| Segmenta, compara grupos, correlaciona ou modera | 18 | 28,1% | 04, 05, 06, 08, 09, 29, 33, 35, 37, 38, 41, 48, 50, 51, 57, 59, 62, 64 |
| Covariável com teste de interação | 1 | 1,6% | 15 |
| Só covariável de controle | 6 | 9,4% | 03, 07, 18, 52, 54, 63 |
| Só pareamento/equivalência | 1 | 1,6% | 19 |
| Nenhum | 38 | 59,4% | (ver subseção 3) |

Só 19/64 (29,7%) usam algum fator para perguntar "para quem funciona". Nos 7 que usam o fator só como controle, o conhecimento prévio entra na ANCOVA para "limpar" a comparação, e ninguém relata se o efeito muda com ele (03, 07, 18, 52, 54, 63). Em 07 o pré-teste é forte preditor do pós-teste, mas a interação não é analisada; a homogeneidade de inclinações aparece só como pressuposto.

A moderação testada formalmente, com interação grupo × fator ou correlação do fator com a diferença entre condições, aparece em 5 estudos (15, 37, 38, 48, 62). Os demais segmentam e comparam médias de subgrupos, muitas vezes sem teste estatístico.

### 2. Quais fatores

Codificação múltipla: um artigo pode ter mais de um fator (18 têm 1, 7 têm 2, 1 tem 3). A coluna "n" conta artigos por fator; a soma passa de 26.

| Fator | n | % de N | segmenta/modera | artigos | só controle | artigos |
|---|---|---|---|---|---|---|
| Conhecimento/proficiência prévia | 21 | 32,8% | 14 | 04, 05, 09, 15, 29, 33, 35, 38, 41, 48, 51, 57, 59, 64 | 7 | 03, 07, 18, 19, 52, 54, 62 |
| Motivação, interesse, autoeficácia, engajamento | 5 | 7,8% | 3 | 06, 15, 62 | 2 | 54, 63 |
| Outros (ano/curso, formação no ensino médio, região, linguagem, experiência com simulação) | 3 | 4,7% | 3 | 04, 08, 38 | 0 | — |
| Desempenho anterior (GPA, notas) | 2 | 3,1% | 1 | 37 | 1 | 50 |
| Matemática | 1 | 1,6% | 1 | 06 | 0 | — |
| Gênero | 1 | 1,6% | 1 | 08 | 0 | — |
| Idade | 1 | 1,6% | 1 | 08 | 0 | — |
| Estilo de aprendizagem | 1 | 1,6% | 1 | 50 | 0 | — |
| Leitura e escrita / compreensão de texto | **0** | 0,0% | 0 | — | 0 | — |
| Experiência prévia com IA/LLM | **0** | 0,0% | 0 | — | 0 | — |
| Nenhum | 38 | 59,4% | | | | |

O conhecimento prévio domina: dos 26 artigos com algum fator, 21 incluem esse. A forma de medir varia muito: pré-teste objetivo (05, 29, 48), nível declarado ou autoclassificado (57, 59, 64), autoavaliação ao fim do curso (09), inferência pelo curso/ano sem medida individual (51) e notas somativas de leitura e escrita de código (38). Em 4 dos 21 o "conhecimento prévio" é pensamento computacional ou HOTS, não programação (03, 07, 18, 54).

Os fatores que David Sena sugeriu quase não aparecem. **Leitura e compreensão de texto: 0/64.** O único estudo com "leitura" (38) mede leitura de *código*, não de texto. **Matemática: 1/64** (06, ensino médio, sem diferença no desempenho). **Experiência com IA: 0/64 analisada**, embora 12 estudos (18,8%) a coletem ou citem só para descrever a amostra ou checar equivalência (13, 21, 26, 27, 33, 36, 37, 44, 49, 58, 59, 67). Em 35, os autores explicam o resultado dos iniciantes pelo "momento da exposição à GenAI", mas sem medir isso.

Gênero e idade seguem o mesmo padrão: mencionados no campo e não analisados em 27 e 17 estudos, respectivamente; só 08 os analisa, e de forma descritiva.

### 3. O que os "Nenhum" fizeram

| Subtipo de "Nenhum" | n | % de N | artigos |
|---|---|---|---|
| Coletaram só para descrever a amostra | 13 | 20,3% | 24, 25, 26, 36, 44, 47, 49, 53, 56, 58, 60, 65, 67 |
| Usaram só para equilibrar grupos ou checar linha de base | 10 | 15,6% | 12, 13, 16, 21, 27, 28, 31, 42, 43, 46 |
| Usaram só como critério de inclusão (amostra homogênea) | 6 | 9,4% | 02, 17, 22, 23, 55, 66 |
| Nada coletado ou mencionado na análise | 6 | 9,4% | 14, 32, 34, 39, 40, 45 |
| Usaram como covariável, mas registrados como "Nenhum" | 3 | 4,7% | 01, 20, 61 |

Em 32/38 (todos os subtipos menos "nada coletado") o dado sobre o estudante existia e não foi usado para perguntar se o efeito variava. A falta de análise não vem da falta de dado. Em 6 estudos a amostra foi feita homogênea de propósito (todos iniciantes, ou todos de baixo desempenho em 55), o que elimina a pergunta.

Cinco "Nenhum" segmentam por desempenho ou uso **durante** o estudo, que não são fatores prévios (14, 36, 39, 40, 55). Dois deles tocam o tema da QP8 de forma indireta: em 14, alunos de nota final mais alta usaram menos o ChatGPT (p = 0,093, não significativo); em 36, o cluster de baixo desempenho perguntou mais à GenAI e leu mais respostas, num uso passivo. Outros cinco especulam que alunos fracos usam mais ou correm mais risco, sem dado (12, 16, 25, 49, 56).

### 4. Efeito diferencial: o que foi encontrado

Linhas = fator × desfecho × direção. Um artigo pode ter várias linhas (19 artigos, 30 linhas).

| Fator | Desfecho | Direção | n | testado | só descrito |
|---|---|---|---|---|---|
| Conhecimento prévio | desempenho | iniciantes ganham mais | 3 | 29, 35 | 41 |
| Conhecimento prévio | desempenho | iniciantes ganham menos / prejudicados | 4 | 48 | 35, 57, 59 |
| Conhecimento prévio | desempenho | sem diferença | 3 | 15, 38 | 33 |
| Conhecimento prévio | uso da LLM | menos proficientes usam mais | 1 | 38 | — |
| Conhecimento prévio | uso da LLM | usam de modo diferente | 5 | 05 | 33, 35, 51, 57 |
| Conhecimento prévio | percepção | iniciantes acham mais útil | 3 | — | 09, 33, 64 |
| Conhecimento prévio | percepção | experientes avaliam melhor | 3 | 59 | 04, 41 |
| Motivação/afetivos | desempenho | sem diferença | 2 | 06, 15 | — |
| Motivação/afetivos | desempenho | mais motivados ganham mais | 1 | 62 | — |
| Desempenho anterior (GPA) | desempenho | sem diferença | 1 | 37 | — |
| Matemática | desempenho | sem diferença | 1 | 06 | — |
| Estilo de aprendizagem | desempenho | sem diferença | 1 | 50 | — |
| Estilo de aprendizagem | uso da LLM | usam de modo diferente | 1 | — | 50 |
| Gênero, idade, outros | desempenho | varia sem padrão | 1 | — | 08 |
| Outros (ano, curso) | uso da LLM | sem diferença | 1 | 38 | — |
| Outros (experiência com simulação) | percepção | mais experientes avaliam melhor | 1 | — | 04 |

**Teste estatístico.** Dos 19 com efeito relatado, 8 só descrevem diferenças entre subgrupos (04, 08, 09, 33, 41, 51, 57, 64), 8 testam tudo o que relatam e 3 testam uma parte (35, 50, 59). Os subgrupos são pequenos: em 35 há 6 alunos por célula; em 06 o grupo de baixo interesse tem n = 5.

**Desfecho.** O efeito diferencial é sobre desempenho em 14 artigos, sobre o modo de uso em 7 e sobre a percepção da LLM em 6. Fora o conhecimento prévio, quase tudo dá "sem diferença" (06, 15, 37, 50). A exceção é a motivação autônoma em 62: alta e moderada ganham com o ambiente com LLM, baixa não ganha (teste de interação).

**Uso.** É a parte mais coerente. Quem sabe menos usa mais a LLM (38, testado), gera código em vez de escrever e depois refinar (05, testado: η² = 0,099), pede mais a solução completa (35) e mais correção de erro (51). Em 57, nenhum aluno com conhecimento prévio usou o padrão de delegação total, e os iniciantes que o usaram reprovaram. Em 50 (estilo), os "ativos" copiam e colam mais o código da LLM, e os "contemplativos" comparam o código da LLM com o próprio; a diferença é só descritiva.

## Cruzamentos

### Conhecimento prévio × ganho, lado a lado

Natureza da medida conforme a QP4: (A) desempenho sem LLM; (B) tarefa com a LLM disponível; (C) autorrelato; NI = condição de acesso não informada.

| Iniciantes ganham mais | Sem diferença | Iniciantes ganham menos ou são prejudicados |
|---|---|---|
| **29** — experimento, N = 71, testado; natureza NI | **15** — experimento, N = 83, interação testada; NI/C | **48** — quase-experimento, N = 68, Johnson–Neyman; **(A)**. A vantagem do grupo com LLM cresce com o pré-teste (d de 1,05 a 2,46) |
| **35** — experimento, N = 24, testado; **(B)**: tarefa feita com ChatGPT (410,7 vs 80,7) | **38** — correlacional, N = 86, interação testada; (B) nota de trabalhos | **59** — experimento, N = 140, só descrito; **(A)**: iniciantes que usaram ChatGPT foram pior nas provas sem ChatGPT |
| **41** — piloto, N = 19, só descrito; (A), mas **sem grupo sem LLM** e com efeito teto nos avançados | **33** — quase-experimento, N = 31, só descrito; NI; sem grupo sem LLM | **35** — compreensão da solução pior entre iniciantes com ChatGPT (só descrito) |
| | | **57** — survey, N = 166, só descrito; aprovação × padrão de uso; sem grupo sem LLM |

Leitura: a contagem fica em 3 × 3 × 4, mas o desenho muda o peso de cada coluna. Os dois estudos com medida sem LLM e grupo de comparação ficam na coluna da direita (48 testado, 59 descrito). Na coluna da esquerda, 35 mede a tarefa feita *com* o ChatGPT; nessa mesma amostra, a compreensão dos iniciantes piorou. 41 não tem grupo sem LLM, então o ganho maior dos novatos pode ser só efeito teto. 29 não deixa claro se o pós-teste foi feito sem a ferramenta. Uma leitura possível é que a LLM ajuda o iniciante a *entregar* (medida com a LLM aberta), mas não necessariamente a *aprender* (medida sem ela). É contagem de votos com 9 estudos e amostras pequenas, não peso de evidência.

### Conhecimento prévio × percepção

| Iniciantes acham a LLM mais útil | Experientes avaliam melhor |
|---|---|
| 09 (r = −0,39 entre autoavaliação e utilidade), 33, 64 (63% vs 36%) | 04 (correlação com utilidade percebida), 41, 59 (5 vantagens, p < 0,05) |

Leitura: empate, 3 × 3, quase todo sem teste. A percepção não acompanha o ganho. Em 59, os intermediários avaliam melhor a LLM, e são os iniciantes que perdem desempenho.

### Uso do fator × nível de ensino

| Nível | n | segmenta/modera | só controle | Nenhum | artigos que segmentam |
|---|---|---|---|---|---|
| Superior (graduação) | 42 | 14 | 4 | 24 | 04, 05, 08, 09, 15, 29, 33, 35, 37, 38, 48, 51, 57, 64 |
| Superior (graduação + pós) | 7 | 2 | 1 | 4 | 41, 59 |
| Ensino médio/técnico | 5 | 2 | 0 | 3 | 06, 62 |
| Ensino fundamental | 7 | 0 | 2 | 5 | — |
| Não informado | 3 | 1 | 0 | 2 | 50 |

Leitura: nenhum estudo do ensino fundamental pergunta se o efeito varia por aluno. Os dois únicos estudos que olham fatores fora do conhecimento prévio com teste (matemática e interesse em 06; motivação em 62) são do ensino médio.

### Uso do fator × tipo de estudo

| Tipo de estudo | n | segmenta/modera | só controle | Nenhum |
|---|---|---|---|---|
| Quase-experimento | 20 | 5 | 5 | 10 |
| Experimento | 13 | 5 | 2 | 6 |
| Desenvolvimento de ferramenta com avaliação | 8 | 1 | 0 | 7 |
| Métodos mistos | 5 | 1 | 0 | 4 |
| Outro (piloto/comparativo) | 5 | 1 | 0 | 4 |
| NÃO INFORMADO | 5 | 3 | 0 | 2 |
| Observacional/exploratório | 4 | 2 | 0 | 2 |
| Estudo de caso | 2 | 0 | 0 | 2 |
| Survey | 1 | 1 | 0 | 0 |
| Relato de experiência | 1 | 0 | 0 | 1 |

Leitura: mesmo entre experimentos e quase-experimentos (33), só 10 segmentam; 7 têm o pré-teste em mãos e o usam só como controle. Estudos de ferramenta quase nunca olham o estudante (1/8).

## Achados principais

1. **A maioria dos estudos não pergunta "para quem funciona".** 38/64 (59,4%) não analisam fator algum, 7/64 (10,9%) usam o fator só como controle, e só 19/64 (29,7%) segmentam ou comparam. A moderação testada formalmente aparece em 5/64 (7,8%) (15, 37, 38, 48, 62).
2. **O dado existe e não é usado.** Em 32 dos 38 "Nenhum", características dos alunos foram coletadas e só descreveram a amostra (13), equilibraram grupos (10), serviram de critério de inclusão (6) ou entraram como covariável sem análise (3: 01, 20, 61). A experiência com IA foi coletada em 12 estudos e analisada em nenhum.
3. **Os fatores de Sena são lacuna total ou quase.** Leitura/compreensão de texto: 0/64. Matemática: 1/64 (06, sem efeito). Experiência com IA: 0/64. Só o conhecimento prévio tem volume (21/64; 14 segmentam).
4. **No ganho de aprendizagem, iniciantes ganham menos quando a medida é sem a LLM.** As únicas medidas sem LLM com grupo de comparação apontam desvantagem dos iniciantes (48 testado, 59 descrito). Os "iniciantes ganham mais" vêm de tarefa com a LLM aberta (35), de estudo sem grupo sem LLM (41) ou de medida com condição não informada (29). Contagem de votos: 3 a favor, 3 sem diferença, 4 contra (9 estudos).
5. **No uso, quem sabe menos delega mais.** Menos conhecimento prévio leva a mais uso da LLM, mais pedido de solução pronta e menos escrita própria (05 e 38 testados; 35, 51, 57 descritivos). Segmentações pós-hoc por desempenho vão no mesmo sentido (14, 36). Isso liga a QP8 à QP7 (dependência).
6. **A percepção não acompanha o ganho.** Iniciantes acham a LLM mais útil em 3 estudos (09, 33, 64) e experientes a avaliam melhor em outros 3 (04, 41, 59), quase tudo sem teste. Em 59, quem avalia melhor (intermediários) não é quem perde desempenho (iniciantes).
7. **Fora o conhecimento prévio, o resultado típico é "sem diferença".** GPA (37), matemática e interesse (06), motivação e autoeficácia como covariáveis com interação (15), estilo de aprendizagem (50). A exceção é a motivação autônoma em 62: só alunos com motivação alta ou moderada ganharam.
8. **Boa parte da evidência diferencial é descritiva e com subgrupos minúsculos.** 8/19 só descrevem e 3/19 testam só uma parte; há células de 5 ou 6 alunos (06, 35).

## Casos que destoam

- **48 (quase-experimento, N = 68, medida sem LLM):** vai contra a ideia comum de que a IA "nivela por baixo". A vantagem do ambiente com LLM cresce com o conhecimento prévio e só é significativa acima de 20,65 pontos no pré-teste. Os autores concluem que iniciantes precisam de mais andaime. A intervenção, porém, é um ambiente integrado (jogo + questões geradas por IA + feedback), não a LLM isolada.
- **35 (experimento, N = 24):** o mesmo estudo traz as duas direções. Iniciantes com ChatGPT têm desempenho na tarefa cinco vezes maior (410,7 vs 80,7; p = 0,015), mas compreensão pior da solução; intermediários não ganham nada no desempenho e perdem na compreensão. Mostra, dentro de um só estudo, a diferença entre medir com a LLM e medir compreensão.
- **59 (experimento, N = 140, provas sem ChatGPT):** iniciantes que usaram ChatGPT foram pior nas provas e incluíram conteúdo não ensinado nas tarefas; intermediários não tiveram diferença de nota, mas, segundo especialistas, escreveram código mais legível. É o caso mais claro de prejuízo ao iniciante com medida sem LLM, apesar da comparação entre níveis não ser randomizada nem testada como interação.
- **57 (survey, N = 166):** dos 53 sem conhecimento prévio, quase todos os que usaram padrões de delegação reprovaram; nenhum aluno com conhecimento prévio usou o padrão de delegação total. É descritivo e sem grupo sem LLM, mas é o maior N com esse tipo de achado.
- **38 (correlacional, N = 86):** menos proficientes usam mais a IA, mas a proficiência **não** modera o efeito da IA sobre a nota (interação testada). Destoa da leitura de que o uso maior dos fracos se traduz em pior resultado.
- **62 (quase-experimento, N = 215, ensino médio):** é o único estudo em que um fator afetivo modera o ganho com teste de interação: alunos com motivação autônoma baixa não ganham com o ambiente com LLM.
- **04 × 09 e 64:** direções opostas na percepção. Em 04, mais experiência leva a mais utilidade percebida; em 09 e 64, menos experiência leva a mais utilidade percebida.

## Lacunas

- **Leitura e compreensão de texto:** 0/64. Nenhum estudo testa se a capacidade de ler e formular o enunciado (que o *prompting* exige) muda o que o aluno tira da LLM.
- **Matemática:** 1/64 (06), em ensino médio e com subgrupos pequenos.
- **Experiência prévia com IA:** 0/64 analisada, 12/64 coletada. É a variável mais óbvia para uma intervenção com LLM, e fica só na tabela de caracterização da amostra.
- **Ensino fundamental:** 0/7 estudos segmentam.
- **Interação testada:** 5/64. Sem ela, não dá para dizer se a LLM ajuda mais um grupo que outro; dá só para dizer que os grupos diferem.
- **Gênero e idade:** mencionados em 27 e 17 estudos e analisados em 1 (08, descritivo).
- **Conhecimento prévio medido de forma heterogênea:** pré-teste, autoclassificação, inferência pelo curso, autoavaliação final. Os "iniciantes" de um estudo não são comparáveis aos de outro.
- **Nenhum estudo cruza fator do estudante com retenção** (ligação com a QP7).

## Ameaças e cautelas

- **Decisão da revisão humana.** A regra "Fatores prévios usados só como controle" (`categorias.md`) define o que conta: covariável conta como fator; equilibrar grupos ou checar linha de base vira "Nenhum". Essa fronteira foi aplicada de forma desigual (01, 20 e 61 têm covariável e estão como "Nenhum"; 19 e 50 têm só equivalência e estão como fator). Se corrigido, "Nenhum" iria de 38 para 36 e "só controle" de 7 para 9; o número de estudos que segmentam (19) não muda.
- **Viés de relato.** Estudos que testaram moderação e não acharam nada podem não ter relatado; o grupo "só covariável" (7) pode esconder interações nulas.
- **Heterogeneidade.** Os desfechos (nota, aprovação, compreensão, uso, percepção), as medidas de conhecimento prévio e as intervenções (chat livre, ambiente integrado, tutor restrito) variam demais. A tabela lado a lado é contagem de votos com 9 estudos.
- **Subgrupos pequenos e sem teste.** 8/19 só descrevem; há células de 5 ou 6 alunos. Diferenças descritivas em subgrupos tão pequenos podem ser ruído.
- **Confusão com o curso.** Em 51 e 59, a comparação entre níveis é também comparação entre cursos e conteúdos; em 33, os grupos vêm de cursos diferentes.
- **Codificação de direção é minha.** Rótulos como "iniciantes ganham mais" foram dados lendo o valor do campo; 29 e 35 tiveram leitura difícil (ver "Pontos a conferir").

## Sugestões para o relatório

- **Gráfico 1 — funil do tratamento do estudante.** Barras horizontais empilhadas ou funil: 64 → coletam alguma característica (≈ 58) → analisam (26) → segmentam/comparam (19) → testam interação (5). Fonte: tabelas das subseções 1 e 3. Mostra de uma vez o tamanho do "Nenhum".
- **Gráfico 2 — fatores analisados.** Barras horizontais (fator × n), com a cor separando "segmenta" de "só controle" e com as barras zeradas de leitura e experiência com IA à vista. Fonte: tabela da subseção 2.
- **Quadro 1 — conhecimento prévio lado a lado.** A tabela de três colunas do cruzamento, com tipo de estudo, N e natureza da medida (A/B). É a peça central da QP8.
- **Quadro 2 — uso da LLM por nível de conhecimento.** Os 5 estudos de uso (05, 35, 38, 51, 57) com o que cada um achou.
- **Conversa com as outras QPs:**
  - QP4: a natureza da medida (A/B/C) explica a divisão no efeito do conhecimento prévio; mesma ressalva da contagem de votos.
  - QP7: "quem sabe menos delega mais" é evidência de dependência diferencial; 59 e 48 são medidas sem LLM.
  - QP5: o grau de restrição pode ser a variável que separa 48 (andaime) de 35 e 57 (uso livre). Vale um parágrafo de interpretação, marcado como tal.
  - QP2: o fundamental não segmenta; a graduação concentra 16 dos 19 que segmentam.
  - QP6: a lacuna de leitura e matemática conversa com a pergunta de Sena sobre o "engenheiro de prompt": se o *prompting* vira competência, a leitura e a escrita viram pré-requisito, e ninguém as mede.

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 01, 20, 61 | Fatores do estudante analisados | Pré-teste ou pré-questionário usado como covariável na ANCOVA (segundo a `obs`), mas o valor é "Nenhum". Pela regra de `categorias.md`, covariável conta como fator analisado; o esperado seria fator + efeito diferencial `NÃO INFORMADO`. |
| 19 | Fatores do estudante analisados | O pré-teste serviu só para parear e checar equivalência (segundo a `obs`). Pela regra, isso é "Nenhum", mas o campo registra o fator e o efeito como `NÃO INFORMADO`. |
| 50 | Fatores do estudante analisados | "Desempenho anterior (usado para verificar equivalência dos grupos)" consta no valor; pela regra não deveria contar. Não muda a contagem do artigo, porque o estilo de aprendizagem é analisado. |
| 09 | Fatores do estudante analisados | O fator é a autoavaliação *final* (Post-SA), não uma característica prévia. Pode não caber na QP8. |
| 51 | Fatores do estudante analisados | A proficiência é inferida pelo curso e ano, não medida; a diferença também pode ser do tipo de curso. |
| 35 | Fatores do estudante analisados | "Momento da exposição à GenAI" aparece como fator, mas sem medida (só interpretação dos autores). Não contei como fator analisado. |
| 29 | Efeito diferencial reportado | O texto diz que alunos de baixo conhecimento "quando usaram o PyTutor com baixa frequência" tiveram melhor pós-teste (U = 17,50), mas não fica claro contra quem é a comparação. Codifiquei como "iniciantes ganham mais", com dúvida. |
| 40, 42 | Matriz de viabilidade × extração | Matriz QP8 = R, extração = "Nenhum" (40 segmenta por comportamento no desafio; 42 usa o pré-teste só para equivalência). |
| 03, 07, 15, 18, 19, 51, 54, 63 | Matriz de viabilidade × extração | Matriz QP8 = N, mas há fator registrado. Para 15 e 51 há efeito diferencial `OK` (15 testa interação), então a matriz deveria ser R ou P. |
| 50 | Efeito diferencial reportado | Tamanhos dos subgrupos inconsistentes entre a Tabela 3 (7/22/8) e a seção 5.2.2 (5/13/3), já anotado na `obs`. |
| 33 | Efeito diferencial reportado | O texto alterna "intermediate group" e "Entry level" para o grupo que precisou de ajuda com os prompts (anotado na `obs`). |
