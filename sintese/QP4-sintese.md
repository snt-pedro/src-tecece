# QP4 — Em que medida os estudos avaliaram o impacto na aprendizagem, com quais métodos e resultados?

Números gerados por `sintese/scripts/QP4.py`; codificação artigo a artigo em `sintese/QP4-codificacao.csv`. N = 64.

## Resposta curta

A maioria dos estudos diz avaliar o impacto na aprendizagem: 55 de 64 (85,9%). Mas só 14 (21,9% de N) medem o desempenho do grupo que usou a LLM em condição declarada sem a ferramenta. Os demais medem desempenho na tarefa feita com a LLM aberta (23), não dizem se a LLM estava disponível na prova (24) ou ficam no autorrelato. O método mais comum é a comparação entre grupos (35 dos 55), com prova ou pré/pós-teste (37) e quase sempre uma escala de autorrelato junto (37). Na contagem de votos, 32 dos 55 relatam resultado positivo, 12 misto, 7 sem diferença e 2 negativo. A proporção de positivos cai quando a medida é feita sem a LLM: 7 de 14 medidas (50%), contra 15 de 23 (65%) nas tarefas com a LLM disponível e 12 de 16 (75%) no autorrelato.

## Cobertura

**Matriz de viabilidade (QP4):** R = 34 (53,1%), P = 28 (43,8%), N = 2 (3,1%; artigos 02 e 09).

**Extração:** `Avaliação de impacto` = Sim em 55 artigos (85,9%) e Não em 9 (14,1%: 02, 06, 09, 36, 44, 49, 51, 60, 63). A matriz e a extração quase coincidem: todo artigo com Sim está em R ou P. Sete artigos com Não estão como R ou P na matriz (R: 06, 60; P: 36, 44, 49, 51, 63), porque mediram algo (desempenho com a LLM, percepção, engajamento) mas não aprendizagem (ver "Pontos a conferir").

**Estado dos campos (64 artigos):**

| Campo | OK | NÃO INFORMADO | NÃO SE APLICA | Revisados à mão |
|---|---:|---:|---:|---:|
| Avaliação de impacto | 64 | 0 | 0 | 20 |
| Método de avaliação | 55 | 0 | 9 | 0 |
| Resultados reportados | 55 | 0 | 9 | 11 |
| Tipo de estudo | 59 | 5 | 0 | 32 |
| Desempenho medido sem LLM | 43 | 21 | 0 | 29 |

Os 9 `NÃO SE APLICA` em Método e Resultados são os 9 artigos sem avaliação de impacto. O `NÃO INFORMADO` relevante para a QP4 está em `Desempenho medido sem LLM`: 21 de 64 (32,8%), sendo 20 entre os 55 que avaliaram impacto. Ele vem da regra "Silêncio sobre as condições da medida": se o artigo não diz se o aluno tinha a LLM no pós-teste, o campo fica `NÃO INFORMADO`. Dentro dos campos da QP4 também há `NÃO INFORMADO` na direção do resultado (2 artigos: 34, 57).

## Resultados

### 1. Houve avaliação de impacto? Em que nível?

| Avaliação de impacto | n | % de N | Artigos |
|---|---:|---:|---|
| Sim | 55 | 85,9% | 01, 03, 04, 05, 07, 08, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 31, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 43, 45, 46, 47, 48, 50, 52, 53, 54, 55, 56, 57, 58, 59, 61, 62, 64, 65, 66, 67 |
| Não | 9 | 14,1% | 02, 06, 09, 36, 44, 49, 51, 60, 63 |

Níveis definidos em EXTRACAO.md, aplicados aos 55 com Sim:

| Nível | n | % de N | % dos 55 | Artigos |
|---|---:|---:|---:|---|
| A — desfecho medido com grupo/condição de comparação | 48 | 75,0% | 87,3% | todos os demais |
| B — desfecho medido sem comparação | 4 | 6,2% | 7,3% | 08, 33, 41, 47 |
| C — só autorrelato/percepção | 3 | 4,7% | 5,5% | 18, 20, 34 |

O "Sim" é largo. A regra da revisão manteve o enquadramento dos autores e deixou a natureza da medida em `obs` (categorias.md, "Fronteira das definições de Sim/Não"). Essa regra foi aplicada à mão em 20 artigos. Com isso, entram como Sim estudos que medem desempenho na tarefa com a LLM aberta (50, 65, 66), correlação entre uso autorrelatado e notas (25, 57) e taxas de aprovação antes e depois do ChatGPT (64).

Os 9 com Não mediram outras coisas: percepção ou interesse (02, 09, 60), carga cognitiva e autoeficácia (44), engajamento (63), comportamentos de autorregulação (36), pedidos de ajuda (51). Dois mediram desempenho, mas sem relação com uma intervenção (06: tarefas com ChatGPT sem linha de base; 49: notas em questão de prova com código gerado por LLM). O nível A, que parece forte (87,3% dos 55), inclui 8 estudos correlacionais e 13 em que todos os grupos usaram alguma LLM. Os próximos itens desfazem esse número.

### 2. Método: desenho e comparador

| Desenho | n | % de N | % dos 55 | Artigos |
|---|---:|---:|---:|---|
| Entre grupos (experimental × comparação) | 35 | 54,7% | 63,6% | 01, 03, 04, 07, 12, 15, 16, 18, 19, 20, 21, 23, 24, 26, 27, 28, 29, 31, 32, 34, 35, 42, 43, 45, 46, 48, 50, 52, 53, 54, 55, 59, 61, 62, 66 |
| Intra-sujeitos / cruzado | 9 | 14,1% | 16,4% | 13, 14, 17, 22, 37, 56, 58, 65, 67 |
| Correlacional / observacional | 8 | 12,5% | 14,5% | 05, 14, 25, 38, 39, 40, 57, 64 |
| Pré/pós com grupo único | 3 | 4,7% | 5,5% | 08, 33, 41 |
| Só medida final, sem comparação | 1 | 1,6% | 1,8% | 47 |

Um artigo pode ter mais de um desenho (14 tem um estudo correlacional e um cruzado), por isso a soma é 56.

| Comparador | n | % de N | % dos 55 | Artigos |
|---|---:|---:|---:|---|
| Condição sem LLM (ensino usual, recursos convencionais, ferramenta sem IA) | 33 | 51,6% | 60,0% | 01, 04, 12, 13, 14, 15, 16, 18, 19, 21, 23, 26, 27, 28, 29, 31, 32, 34, 35, 37, 42, 45, 48, 50, 52, 54, 55, 56, 59, 61, 62, 65, 67 |
| Variantes de LLM (todos os braços usam alguma LLM) | 13 | 20,3% | 23,6% | 03, 07, 15, 17, 20, 24, 27, 31, 43, 46, 53, 58, 66 |
| Subgrupos não manipulados (uso autorrelatado, perfis, coortes) | 8 | 12,5% | 14,5% | 05, 14, 25, 38, 39, 40, 57, 64 |
| Sem comparação | 4 | 6,2% | 7,3% | 08, 33, 41, 47 |
| Comparador não descrito na extração | 1 | 1,6% | 1,8% | 22 |

Soma acima de 55: três estudos têm um braço sem LLM e dois com LLM (15, 27, 31).

O desenho entre grupos domina, mas um em cada quatro desses estudos compara versões da LLM entre si (ex.: chatbot comum × chatbot com andaime em 46; ChatGPT sem guia × com guia em 07). Esses estudos respondem "qual uso é melhor", não "a LLM ajuda a aprender". Só 25 dos 55 (45,5%) têm pré-teste ou linha de base de aprendizagem. Entre os 35 com grupos, 13 não têm pré-teste (04, 16, 21, 23, 31, 32, 34, 35, 45, 50, 53, 59, 66). Nesses casos, a equivalência inicial dos grupos depende da atribuição, e ela é aleatória em poucos. O tipo de estudo declarado também é frágil: 32 dos 64 rótulos foram revisados à mão porque o rótulo dos autores não batia com o desenho.

### 3. Método: instrumentos

| Instrumento | n | % de N | % dos 55 | Artigos |
|---|---:|---:|---:|---|
| Prova, quiz ou pré/pós-teste | 37 | 57,8% | 67,3% | 01, 03, 05, 07, 08, 12, 13, 15, 16, 17, 19, 21, 22, 24, 25, 26, 27, 28, 29, 32, 33, 38, 39, 41, 42, 43, 45, 46, 48, 52, 53, 55, 58, 59, 61, 62, 67 |
| Escala de autorrelato | 37 | 57,8% | 67,3% | 01, 03, 04, 12, 13, 14, 15, 17, 18, 20, 22, 24, 25, 26, 27, 31, 34, 35, 37, 38, 41, 42, 43, 46, 47, 48, 52, 54, 56, 57, 58, 59, 61, 62, 64, 65, 66 |
| Nota de tarefa, exercício ou projeto | 23 | 35,9% | 41,8% | 03, 04, 12, 13, 14, 19, 21, 24, 27, 34, 35, 37, 38, 39, 47, 50, 53, 54, 56, 59, 65, 66, 67 |
| Rubrica ou avaliadores humanos | 18 | 28,1% | 32,7% | 03, 07, 08, 12, 13, 14, 17, 19, 22, 24, 27, 35, 37, 52, 54, 56, 59, 67 |
| Logs de interação ou da plataforma | 15 | 23,4% | 27,3% | 03, 07, 19, 23, 26, 29, 31, 39, 40, 45, 48, 50, 55, 62, 66 |
| Correção automática de código | 8 | 12,5% | 14,5% | 04, 17, 35, 39, 41, 50, 56, 65 |
| Nota final, aprovação ou exame institucional | 5 | 7,8% | 9,1% | 14, 21, 25, 57, 64 |

Um estudo pode usar vários instrumentos (46 dos 55 usam dois ou mais), por isso a soma passa de 55.

A prova ou o pré/pós-teste aparece em dois terços dos estudos, quase sempre de múltipla escolha e feito pelos próprios autores. Validação é rara: alfa de Cronbach ou concordância entre avaliadores aparecem em poucos casos (ex.: 07, 13, 18, 52, 54, 62). A escala de autorrelato é tão frequente quanto a prova. Em dois estudos (18, 20) ela é a única medida e mede "habilidades de pensamento de ordem superior" por autopercepção, que os autores tratam como desfecho de aprendizagem. Logs e correção automática medem o processo ou o produto da tarefa, em geral com a LLM ativa.

### 4. Natureza da medida

A natureza diz em que condição foi medido o desempenho do grupo que usou a LLM. Codificação desta síntese, a partir de `obs`, `Método de avaliação` e `Desempenho medido sem LLM`:

| Natureza | n artigos | % de N | Artigos |
|---|---:|---:|---|
| (a) desempenho sem LLM (prova declarada sem a ferramenta, ou aluno nunca usa a LLM) | 14 | 21,9% | 05, 12, 16, 17, 19, 21, 22, 25, 39, 41, 42, 48, 59, 62 |
| (b) desempenho em tarefa com a LLM disponível | 23 | 35,9% | 03, 04, 13, 14, 17, 21, 23, 24, 27, 31, 35, 37, 38, 39, 45, 47, 50, 53, 56, 59, 65, 66, 67 |
| (a/b?) desempenho com acesso à LLM não informado | 24 | 37,5% | 01, 03, 07, 08, 14, 15, 24, 26, 27, 28, 29, 32, 33, 35, 40, 43, 46, 52, 54, 55, 57, 58, 61, 64 |
| (c) autorrelato / percepção de aprendizagem ou competência | 16 | 25,0% | 01, 12, 15, 17, 18, 20, 22, 26, 43, 52, 54, 56, 58, 61, 62, 66 |

Um artigo pode ter medidas de mais de uma natureza. O artigo 34 não reporta nenhuma medida de aprendizagem: a análise de desempenho "ainda não foi feita".

A medida (a), a única que fala de aprendizagem retida pelo aluno, aparece em só 14 artigos. Em dois deles (42, 48) o aluno nunca usou a LLM: ela só produziu material ou questões. No 19, ela gerou o feedback entregue ao aluno. Sobram 11 estudos em que o aluno usou a LLM e depois foi medido sem ela.

O maior grupo (24) é o de condição não informada: há prova ou pós-teste, mas o artigo não diz se a LLM estava disponível. A medida (b), em tarefa com a LLM aberta, mede o desempenho da dupla aluno + LLM. Os próprios extratores registram isso como ressalva (ex.: 37, 50, 65, 66, 67).

**Atenção à diferença entre esta codificação e o campo `Desempenho medido sem LLM`.** O campo marca "Sim" em 29 dos 55, mas só 14 desses têm medida (a) do grupo que usou a LLM. Nos outros 15 (04, 13, 14, 15, 28, 29, 31, 35, 38, 50, 52, 56, 61, 65, 67), o "Sim" vem do grupo controle ou da condição sem LLM do desenho cruzado. Quem usou a LLM foi medido com ela, ou em condição não declarada.

### 5. Direção dos resultados

Direção no desfecho de aprendizagem ou desempenho, como os autores a apresentam (desfechos afetivos à parte):

| Direção | n | % de N | % dos 55 | Artigos |
|---|---:|---:|---:|---|
| Positivo | 32 | 50,0% | 58,2% | 01, 04, 07, 08, 12, 16, 18, 22, 23, 24, 27, 28, 31, 32, 33, 37, 41, 42, 43, 45, 46, 47, 48, 50, 54, 55, 56, 62, 64, 65, 66, 67 |
| Misto | 12 | 18,8% | 21,8% | 03, 05, 13, 14, 17, 20, 26, 29, 35, 39, 52, 59 |
| Sem diferença | 7 | 10,9% | 12,7% | 15, 19, 21, 38, 40, 53, 58 |
| Negativo | 2 | 3,1% | 3,6% | 25, 61 |
| NÃO INFORMADO | 2 | 3,1% | 3,6% | 34, 57 |

Isto é contagem de votos, não peso de evidência. Os estudos usam medidas, amostras e desenhos diferentes, e um "positivo" de 18 alunos numa sessão de 40 minutos vale como um de 215 alunos com prova sem a ferramenta.

Dentro dos "mistos" estão vários resultados que, lidos por medida, são nulos ou negativos para a aprendizagem. Exemplos: o desempenho de iniciantes com ChatGPT foi menor na prova sem a ferramenta (59). O pós-teste não teve diferença, embora a prática com a ferramenta fosse diferente (17). Os iniciantes com ChatGPT passaram em mais testes, mas compreenderam pior a solução (35). Nas provas presenciais, quem dependia da IA e quem não dependia teve resultado igual, apesar das notas maiores nas tarefas feitas com IA (39).

Tamanho de efeito padronizado para o desfecho de desempenho aparece em 19 dos 55 (34,5%): 03, 04, 05, 07, 13, 15, 17, 28, 31, 37, 40, 42, 48, 52, 54, 55, 59, 61, 62. Contando também desfechos afetivos, são 24 (43,6%). Dez estudos (18,2%) não fazem nenhum teste de significância no desfecho de aprendizagem (04, 08, 23, 32, 33, 34, 41, 47, 57, 64), e um faz só em parte (14). Mesmo assim, vários deles usam a palavra "significativo" (08, 33).

## Cruzamentos

### Direção × natureza da medida (contagem de medidas)

| Natureza | Positivo | Misto | Sem dif. | Negativo | NI | Total | % positivo |
|---|---:|---:|---:|---:|---:|---:|---:|
| (a) sem LLM | 7 | 2 | 4 | 1 | 0 | 14 | 50% |
| (a/b?) condição não informada | 13 | 4 | 4 | 2 | 1 | 24 | 54% |
| (b) com LLM disponível | 15 | 4 | 4 | 0 | 0 | 23 | 65% |
| (c) autorrelato | 12 | 3 | 0 | 1 | 0 | 16 | 75% |

Detalhe: (a) positivo 12, 16, 22, 41, 42, 48, 62; misto 05, 59; sem diferença 17, 19, 21, 39; negativo 25. (b) positivo 03, 04, 23, 24, 27, 31, 37, 39, 45, 47, 50, 56, 65, 66, 67; misto 13, 14, 17, 35; sem diferença 21, 38, 53, 59.

**Leitura:** a taxa de positivos sobe à medida que a medida se afasta do aluno sozinho: 50% sem a LLM, 65% com a LLM aberta, 75% no autorrelato. Nenhuma medida feita com a LLM disponível deu resultado negativo. Os negativos aparecem em medidas sem a LLM (25) ou com condição não declarada (35, 61). Três estudos mostram a diferença dentro do mesmo artigo: a vantagem nas tarefas com a ferramenta não aparece na prova sem ela (39: tarefas positivas, provas iguais; 59: tarefas iguais, provas piores para iniciantes; 21: nada muda em nenhuma das duas).

### Direção × natureza principal do artigo

Cada artigo é contado uma vez, pela medida mais exigente que tem (a > a/b? > b > c):

| Natureza principal | n | Positivo | Misto | Sem dif. | Negativo | NI | Artigos |
|---|---:|---:|---:|---:|---:|---:|---|
| (a) sem LLM | 14 | 7 | 4 | 2 | 1 | 0 | 05, 12, 16, 17, 19, 21, 22, 25, 39, 41, 42, 48, 59, 62 |
| (a/b?) não informada | 24 | 13 | 6 | 3 | 1 | 1 | 01, 03, 07, 08, 14, 15, 24, 26, 27, 28, 29, 32, 33, 35, 40, 43, 46, 52, 54, 55, 57, 58, 61, 64 |
| (b) só com LLM | 14 | 11 | 1 | 2 | 0 | 0 | 04, 13, 23, 31, 37, 38, 45, 47, 50, 53, 56, 65, 66, 67 |
| (c) só autorrelato | 2 | 1 | 1 | 0 | 0 | 0 | 18, 20 |
| nenhuma reportada | 1 | 0 | 0 | 0 | 0 | 1 | 34 |

**Leitura:** entre os estudos que só medem com a LLM aberta, 11 de 14 (79%) são positivos. Entre os que medem sem a LLM, 7 de 14 (50%).

### Direção × tipo de estudo

| Tipo de estudo | n | Positivo | Misto | Sem dif. | Negativo | NI |
|---|---:|---:|---:|---:|---:|---:|
| Quase-experimento | 18 | 12 | 4 | 1 | 1 | 0 |
| Experimento | 13 | 7 | 4 | 2 | 0 | 0 |
| Desenv. de ferramenta c/ avaliação | 7 | 6 | 1 | 0 | 0 | 0 |
| Métodos mistos | 5 | 1 | 2 | 1 | 1 | 0 |
| Outro (piloto/comparativo) | 4 | 2 | 0 | 1 | 0 | 1 |
| NÃO INFORMADO | 3 | 1 | 1 | 1 | 0 | 0 |
| Observacional/exploratório | 2 | 1 | 0 | 1 | 0 | 0 |
| Estudo de caso | 2 | 2 | 0 | 0 | 0 | 0 |
| Survey | 1 | 0 | 0 | 0 | 0 | 1 |

**Leitura:** os estudos de desenvolvimento de ferramenta avaliam a própria ferramenta e são quase todos positivos (6 de 7). Os experimentos declarados têm a menor proporção de positivos entre os desenhos com grupo (7 de 13) e concentram os "sem diferença" mais sólidos (15, 21). O tipo é o declarado pelos autores (regra de categorias.md), e vários "experimentos" usam turmas intactas (29, 52, 65; ver "Pontos a conferir").

### Direção × desenho e comparador

| Desenho | n | Positivo | Misto | Sem dif. | Negativo | NI |
|---|---:|---:|---:|---:|---:|---:|
| Entre grupos | 35 | 22 | 7 | 4 | 1 | 1 |
| Intra-sujeitos / cruzado | 9 | 5 | 3 | 1 | 0 | 0 |
| Correlacional / observacional | 8 | 1 | 3 | 2 | 1 | 1 |
| Pré/pós grupo único | 3 | 3 | 0 | 0 | 0 | 0 |
| Só medida final | 1 | 1 | 0 | 0 | 0 | 0 |

| Comparador | n | Positivo | Misto | Sem dif. | Negativo | NI |
|---|---:|---:|---:|---:|---:|---:|
| Sem LLM | 33 | 21 | 7 | 3 | 1 | 1 |
| Variantes de LLM | 13 | 7 | 3 | 3 | 0 | 0 |
| Subgrupos não manipulados | 8 | 1 | 3 | 2 | 1 | 1 |
| Sem comparação | 4 | 4 | 0 | 0 | 0 | 0 |

**Leitura:** os 4 estudos sem comparação são todos positivos. Os 8 correlacionais têm só 1 positivo (64, que compara taxas de aprovação de coortes e não tem teste estatístico).

### Subconjunto mais exigente

Os estudos que juntam grupos manipulados, controle sem LLM e medida (a) do grupo LLM são 8: 12, 16, 19, 21, 42, 48, 59, 62.

| Artigo | Tipo | N | Direção (a) | Observação |
|---|---|---:|---|---|
| 12 | quase-experimento | 160 | positivo | ChatGPT como par; sem tamanho de efeito |
| 16 | experimento | 343 | positivo | quizzes sem ChatGPT; 2 semanas |
| 62 | quase-experimento | 215 | positivo | pós-teste declarado sem a ferramenta; ηp² = 0,062 |
| 42 | quase-experimento | 147 | positivo | aluno não usa LLM (material gerado) |
| 48 | quase-experimento | 68 | positivo | aluno não usa LLM (questões geradas); controle caiu, experimental manteve |
| 19 | quase-experimento | 55 | sem diferença | LLM gera feedback; aluno não conversa com ela |
| 21 | experimento | 182 | sem diferença | provas em papel; semestre inteiro |
| 59 | experimento | 140 | misto | iniciantes com ChatGPT piores nas provas (d = 0,745 e 0,454); intermediários sem diferença |

**Leitura:** só 5 estudos medem, com controle sem LLM, alunos que conversaram com a LLM e depois foram avaliados sem ela: 12, 16, 21, 59, 62. Desses, 3 são positivos (12, 16, 62), 1 é sem diferença (21) e 1 é negativo para iniciantes (59).

### Tamanho de amostra

N dos 55 com avaliação: mediana 80 (Q1 = 31, Q3 = 148; mínimo 18). O máximo é 3.857 matrículas históricas (64); sem ele, o máximo é 412 (39).

| N | n | % dos 55 | Positivo | Misto | Sem dif. | Negativo | NI |
|---|---:|---:|---:|---:|---:|---:|---:|
| < 30 | 12 | 21,8% | 8 | 3 | 1 | 0 | 0 |
| 30–59 | 7 | 12,7% | 5 | 1 | 1 | 0 | 0 |
| 60–99 | 14 | 25,5% | 6 | 5 | 2 | 0 | 1 |
| 100–199 | 15 | 27,3% | 9 | 2 | 2 | 1 | 1 |
| ≥ 200 | 7 | 12,7% | 4 | 1 | 1 | 1 | 0 |

Mediana de N por desenho: entre grupos 87; intra-sujeitos 24; pré/pós único 31; correlacional 198,5. Onze estudos são de sessão única, de no máximo um dia (17, 22, 24, 27, 33, 35, 41, 50, 52, 58, 65): 7 positivos, 3 mistos, 1 sem diferença.

**Leitura:** os estudos pequenos (< 60) são positivos em 13 de 19 (68%). Os de 100 alunos ou mais, em 13 de 22 (59%). Os dois negativos estão nas faixas grandes (25: N = 231; 61: N = 153). A diferença é pequena e não autoriza conclusão firme, mas vai na direção esperada se houver viés de publicação nos estudos pequenos.

## Achados principais

1. **Quase todos dizem avaliar impacto, poucos medem a aprendizagem do aluno sem a LLM.** 55 de 64 (85,9%) têm avaliação de impacto, mas só 14 (21,9% de N) medem o grupo que usou a LLM em condição declarada sem ela. Em 2 desses o aluno nem usou a LLM (42, 48). (05, 12, 16, 17, 19, 21, 22, 25, 39, 41, 42, 48, 59, 62)
2. **O silêncio sobre a condição da prova é o maior grupo.** Em 24 artigos (37,5% de N) há prova ou pós-teste, mas o texto não diz se a LLM estava disponível. Somados aos 23 que medem com a LLM aberta, isso deixa a maior parte dos "resultados de aprendizagem" sem saber o que de fato medem. (01, 07, 15, 26, 27, 28, 46, 52, 55, 61 e outros)
3. **Os positivos se concentram nas medidas mais fracas.** São positivos 50% das medidas sem LLM, 65% das medidas com LLM disponível e 75% dos autorrelatos. Os estudos que só medem com a LLM aberta são positivos em 11 de 14. Contagem de votos, não peso de evidência. (ver cruzamento natureza × direção)
4. **Quando há prova sem a LLM ao lado de tarefa com a LLM, a vantagem da tarefa some.** Em 39, as notas das tarefas com IA foram maiores (MSR 0,803 × 0,644), mas as provas presenciais ficaram iguais (0,630 × 0,632). Em 59, iniciantes com ChatGPT não diferiram nas tarefas, mas foram piores nas provas supervisionadas (d = 0,745). Em 21, nada mudou em nenhuma das duas. Em 35, iniciantes com ChatGPT passaram em mais testes e compreenderam pior a solução. (21, 35, 39, 59)
5. **No subconjunto mais exigente o quadro é dividido.** Dos 5 estudos com controle sem LLM e aluno que usou a LLM e foi medido sem ela, 3 são positivos (12, 16, 62), 1 é sem diferença (21) e 1 é negativo para iniciantes (59).
6. **O método típico é quase-experimento com turmas intactas, prova feita pelos autores e escala de autorrelato, com cerca de 80 alunos.** Entre grupos em 35 dos 55. Pré-teste em só 25 dos 55. Mediana de N = 80. 11 estudos de sessão única. (ver tabelas de desenho, instrumentos e N)
7. **O relato estatístico é fraco.** Só 19 dos 55 (34,5%) reportam tamanho de efeito no desfecho de desempenho. 10 (18,2%) não têm teste de significância no desfecho de aprendizagem, e alguns falam em resultado "significativo" mesmo assim. (04, 08, 23, 32, 33, 34, 41, 47, 57, 64)
8. **Um quarto das comparações é entre versões de LLM, não contra a ausência dela.** 13 dos 55 comparam variantes (andaime × chatbot comum, treino × sem treino). São úteis para desenhar o uso, não para dizer se a LLM melhora a aprendizagem. (03, 07, 15, 17, 20, 24, 27, 31, 43, 46, 53, 58, 66)

## Casos que destoam

- **Negativos.** 61 (quase-experimento, N = 153, ensino médio): o grupo com ChatGPT teve pós-teste menor (42,42 × 50,52; p = 0,048), menos fluxo e menos autoeficácia. O artigo não diz se o grupo experimental tinha o ChatGPT no pós-teste. 25 (N = 231): a frequência de uso de IA se correlaciona negativamente com as provas feitas sem IA (ρ de −0,175 a −0,315). É correlação, e os autores sugerem que os alunos mais fracos recorrem mais à IA.
- **Negativo para iniciantes.** 59 (experimento randomizado, N = 140): iniciantes com ChatGPT foram piores nas duas provas supervisionadas; intermediários não diferiram. É o estudo com o desenho mais limpo do corpus para a pergunta "o aluno aprende a programar sozinho?".
- **Sem diferença com bom desenho.** 21 (experimento, N = 182, um semestre): nenhuma diferença em trabalhos, provas em papel ou nota final; os alunos com ChatGPT acreditavam que a nota tinha melhorado. 15 (experimento, N = 83): sem diferença no conhecimento de Java, com ganho em motivação e engajamento. 58: sem diferença no quiz, com engajamento percebido maior. Nos três, o afeto melhora e o desempenho não.
- **Compreensão pior com desempenho melhor.** 35 (N = 24): iniciantes com ChatGPT passaram em 410,7 de 500 testes contra 80,7 sem ChatGPT, mas 4 de 6 tiveram compreensão fraca da solução. Só 1 dos 12 que geraram a solução completa mostrou compreensão forte.
- **"Positivo" que é queda menor.** 48: os dois grupos tiveram ganho médio negativo ou nulo; o experimental "manteve" e o controle caiu (gain −0,48 × −33,31).
- **Resultado nulo também no processo.** 40 (N = 366): nenhuma trajetória de uso do esclarecimento por LLM mudou a eficiência no desafio seguinte, e os autores escrevem que eficiência não é aprendizagem mais profunda.
- **Positivos com desenho que muda a leitura.** 64 compara taxas de aprovação de coortes (0,47 → 0,77) sem ligar ao uso individual e sem teste estatístico. 32 compara notas em testes diferentes (gerados pelo ChatGPT × manuais), e a diferença pode ser só de dificuldade. 47 não tem comparação nem linha de base. 50, 65 e 67 medem o grupo experimental com a LLM aberta.

## Lacunas

- **Retenção e transferência.** As 14 medidas sem LLM codificadas aqui são feitas logo após a sessão ou no fim da disciplina; nenhuma é um teste tardio. A contagem exata do campo `Retenção` fica na QP7.
- **Condição da prova.** Em 24 artigos não dá para saber se a prova mediu o aluno ou o aluno + LLM. É a lacuna de relato mais grave da QP4, e é barata de corrigir.
- **Instrumentos validados.** A maioria das provas é de múltipla escolha, feita pelos autores e sem confiabilidade reportada. Habilidades de ordem superior são medidas por autopercepção (18, 20, 54).
- **Tamanho de efeito.** Ausente em dois terços dos estudos, o que impede comparar a magnitude mesmo entre estudos parecidos.
- **Comparação com ausência da LLM em uso direto.** Só 5 estudos comparam, com medida sem a LLM, alunos que a usaram com alunos que não a usaram.
- **Efeito por subgrupo.** Os resultados que mais destoam aparecem quando os autores separam iniciantes e intermediários (29, 35, 59). Poucos estudos fazem isso (ver QP8).
- **Educação básica.** Há estudos no ensino médio e no fundamental (20, 26, 36, 43, 44, 50, 56, 61, 62, 63), mas só 62 tem pós-teste declarado sem a ferramenta.

## Ameaças e cautelas

- **Contagem de votos.** A direção é a dos autores. Não foi ponderada por N, desenho ou qualidade, e não pode ser lida como efeito médio.
- **Viés de relato e de publicação.** Os estudos pequenos e os de ferramenta própria são mais positivos. Os autores de ferramenta avaliam a própria ferramenta (6 de 7 positivos).
- **Decisões da revisão humana que mexem nos números.**
  - Na "Fronteira das definições de Sim/Não", o enquadramento dos autores foi mantido. Por isso o "Sim" (55) inclui correlações, desempenho com a LLM aberta e coortes históricas. Com um critério estrito (desfecho de aprendizagem medido sem a LLM e com comparação), o número cairia de 55 para 13 (os 14 com medida (a), menos 41, que não tem comparação). Exigindo também grupos manipulados com controle sem LLM, cairia para 8.
  - No "Silêncio sobre as condições da medida", a falta de informação virou `NÃO INFORMADO`, o que infla esse grupo. Parte desses 24 provavelmente mediu sem a LLM, mas o texto não permite afirmar.
  - Em "Rótulo dos autores diferente do desenho", vale a autodeclaração. Por isso "experimento" inclui estudos com turmas intactas.
- **Codificação desta síntese.** A natureza da medida e a direção por medida foram atribuídas aqui, a partir de `obs` e dos resultados. Ela é mais estrita que o campo `Desempenho medido sem LLM` (ver seção 4). Os casos de fronteira (19, 42, 48: o aluno não usa a LLM) entraram em (a).
- **Heterogeneidade.** Os desfechos vão de pensamento computacional autorrelatado a taxa de casos de teste aprovados. Juntá-los sob "aprendizagem" já é uma simplificação.

## Sugestões para o relatório

1. **Gráfico principal: barras empilhadas horizontais, natureza da medida × direção.** Eixo y: (a) sem LLM, (a/b?) não informada, (b) com LLM, (c) autorrelato. Eixo x: número de medidas. Cores: positivo, misto, sem diferença, negativo. Rótulo com o % de positivos (50 / 54 / 65 / 75). Fonte: tabela "Direção × natureza da medida". É o gráfico que mostra que o "positivo" depende do que se mede.
2. **Funil da evidência**, em barras decrescentes ou diagrama: 64 artigos → 55 com avaliação → 48 com comparação → 33 com braço sem LLM → 14 com medida (a) → 5 com uso direto, controle sem LLM e medida (a) (3 positivos, 1 nulo, 1 negativo para iniciantes). Bom para a discussão.
3. **Quadro dos 5 a 8 estudos do subconjunto exigente**, com desenho, N, duração e direção (tabela "Subconjunto mais exigente"), e o quadro dos casos que destoam.
4. **Tabela de métodos**: desenho e instrumentos, com % dos 55, mais a linha "com pré-teste: 25/55" e "com tamanho de efeito: 19/55".
5. **Histograma ou boxplot de N por desenho**, em escala log ou sem o 64, para mostrar amostras pequenas nos intra-sujeitos (mediana 24).
6. **Conexões com outras QPs.**
   - QP7: a natureza (a) é o mesmo eixo de `Desempenho medido sem LLM`. Usar os mesmos números e explicar a diferença de 29 × 14.
   - QP8: os efeitos que dependem do nível prévio (29, 35, 48, 59) ligam com fatores do estudante.
   - QP5: o grau de restrição pode explicar parte dos mistos (07, 17, 27, 46 comparam uso guiado × livre).
   - QP3: os benefícios `[medido]` devem bater com os positivos daqui; os `[percebido]` com a natureza (c).
   - QP6: provas sem IA (21, 59) são também mudança de avaliação.

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 04 | Desempenho medido sem LLM | O valor é "Sim", mas a `obs` diz "marcado Não por precaução", porque as notas reportadas são de tarefas com o assistente ativo. Valor e obs se contradizem. |
| 15, 28, 29, 52, 61 × 26, 27, 54 | Desempenho medido sem LLM | Mesma situação (grupo controle sem LLM; condição do grupo experimental no pós-teste não informada), mas valores diferentes: "Sim" nos primeiros, `NÃO INFORMADO` nos últimos. A regra "Silêncio sobre as condições da medida" não foi aplicada de modo uniforme. |
| 12 | Desempenho medido sem LLM | "Sim", mas a `obs` diz que as tarefas podem ter sido feitas com ChatGPT; só o pós-teste é claramente sem ajuda. |
| 06 × 50, 65, 66 | Avaliação de impacto | 06 é "Não" (desempenho com ChatGPT, sem linha de base). Já 50, 65 e 66, que também medem desempenho com a LLM disponível, são "Sim". A fronteira depende de haver comparação, mas isso não está escrito na regra. |
| 49 | Avaliação de impacto | "Não", mas o Estudo 2 mede desempenho em provas (código de LLM × tarefas tradicionais). A `obs` pede que o pesquisador confirme. |
| 06, 60 × matriz | Avaliação × viabilidade | Avaliação = Não, mas QP4 = R na matriz de viabilidade. |
| 28 | Tipo de estudo | O valor é "outro (estudo piloto)", mas a `obs` diz "Escolhi quase-experimento". A obs ficou desatualizada após a revisão. |
| 52, 65 | Tipo de estudo | O valor é "experimento"; a `obs` diz "por isso classificado como quase-experimento". O valor segue a regra de autodeclaração; a obs ficou desatualizada. |
| 05 | Resultados reportados | η² = 0,87 e 0,81 declarados para F = 3,36 e 2,98 (inconsistentes, segundo o extrator). |
| 55 | Resultados / Método | O controle é descrito como sem IA no resumo, mas a Tabela 2 o rotula "ChatGPT - Freeform"; d = 1,45 (resumo) × 1,9–2,3 (tabela). Classificado aqui como comparação sem LLM, com dúvida. |
| 34 | Resultados reportados | O resumo afirma melhora na compreensão; o corpo diz que a análise de desempenho não foi feita. |
| 43 | Resultados reportados | A discussão afirma efeito na autoeficácia, mas a tabela não mostra diferença entre grupos (p = 0,253). |
| 67 | Resultados reportados | A conclusão diz "consistently superior", mas a prova 2 não teve diferença (p = 0,787). |
| 57 | Método de avaliação | O resultado do exame parece autorrelatado no survey; a direção não foi rotulada pelos autores. |
| 38 | Avaliação de impacto | "Sim", mas os autores tratam as avaliações somativas (sem IA) como proficiência prévia, não como desfecho. |
| 39 | Resultados reportados | Os desvios-padrão das provas divergem entre texto e Tabela 4. |
| 61 | Disciplina ou contexto | Tamanhos de grupo trocados entre texto (77/76) e tabela (76/77). |
| 64 | Disciplina ou contexto | N = 3.857 matrículas históricas: não é amostra de participantes. Excluir das estatísticas de N ou tratar à parte. |
| 22 | Método de avaliação | A condição baseline do estudo intra-sujeitos não é descrita na extração (não se sabe se inclui LLM). |
