# QP6 — Competência-alvo e mudanças em conteúdo e avaliação

*Que competências os estudos buscam desenvolver com apoio de LLM (sintaxe e lógica básica; resolução de problemas e pensamento computacional; projeto e engenharia; colaboração com IA e* prompting*; metacognição) e que mudanças declaram no conteúdo ensinado ou no método de avaliação?*

Números gerados por `sintese/scripts/QP6.py`; codificação artigo a artigo em `sintese/QP6-codificacao.csv`. N = 64.

## Resposta curta

Quase metade dos estudos (29 de 64; 45,3%) não declara uma competência-alvo além de "aprender a programar". Entre os 35 que declaram, a mais citada é resolução de problemas e pensamento computacional (19; 29,7% de N), seguida de sintaxe e conceitos básicos (15) e de metas afetivas, como autoeficácia e motivação (13). Colaboração com IA e *prompting* aparece como competência-alvo em só 4 estudos (6,2%). Mudanças de conteúdo ou de avaliação são raras e, quando aparecem, são quase sempre recomendações: 24 estudos (37,5%) declaram alguma mudança, mas só 8 (12,5%) relatam uma mudança de fato feita. A mudança efetivada mais comum é defensiva: prova ou avaliação sem IA (5 estudos); conteúdo efetivamente alterado aparece em apenas 2 (02, 38).

## Cobertura

**Matriz de viabilidade (QP6):** R = 36 (56,2%), P = 4 (6,2%), N = 24 (37,5%).

**Extração:**

| Campo | OK | NÃO INFORMADO | % NI | Revisados à mão | Revisão → NI |
|---|---:|---:|---:|---:|---:|
| Competência-alvo | 35 | 29 | 45,3% | 33 | 29 |
| Mudança de conteúdo declarada | 16 | 48 | 75,0% | 6 | 2 |
| Mudança de avaliação declarada | 16 | 48 | 75,0% | 10 | 4 |

- Todos os 29 `NÃO INFORMADO` de `Competência-alvo` vieram da revisão humana (regra "Competência genérica ou não especificada"): o extrator tinha preenchido algo como "aprendizagem geral de programação" e isso virou `NÃO INFORMADO`.
- 17 artigos (26,6%) não têm nada nos três campos (05, 08, 13, 16, 17, 23, 29, 31, 33, 34, 37, 40, 42, 48, 50, 57, 65). 40 (62,5%) não declaram nenhuma mudança de conteúdo nem de avaliação.
- A matriz e a extração divergem bastante (ver "Pontos a conferir"). Dos 36 artigos R, 24 não têm nenhuma mudança na extração (respondem à QP6 só pela competência). Dos 24 artigos N, 12 têm alguma mudança registrada na extração (06, 09, 12, 19, 21, 25, 32, 39, 51, 53, 59, 64).

## Resultados

### 1. Competência-alvo

Categorias da QP mais três acrescentadas a partir dos dados (depuração/avaliação de código, pensamento de ordem superior, afetivas). Um artigo pode ter várias categorias: a soma das linhas (86) passa de 35.

| Categoria | n | % de N | % dos 35 | Artigos |
|---|---:|---:|---:|---|
| Resolução de problemas e pensamento computacional (decomposição, pensamento algorítmico, abstração) | 19 | 29,7% | 54,3% | 02, 03, 04, 07, 18, 20, 22, 26, 28, 35, 36, 38, 41, 43, 49, 54, 55, 56, 60 |
| Sintaxe, lógica e conceitos básicos (habilidade/desempenho em programação, conhecimento conceitual) | 15 | 23,4% | 42,9% | 01, 07, 14, 15, 19, 26, 27, 35, 36, 43, 46, 52, 61, 62, 66 |
| Afetivas e de engajamento (autoeficácia, motivação, interesse, confiança, fluxo, engajamento, carga cognitiva) | 13 | 20,3% | 37,1% | 01, 02, 14, 15, 22, 26, 43, 44, 52, 54, 61, 62, 63 |
| Metacognição e autorregulação | 10 | 15,6% | 28,6% | 03, 04, 07, 15, 19, 36, 52, 54, 55, 60 |
| Pensamento de ordem superior (pensamento crítico, criatividade, comunicação) | 9 | 14,1% | 25,7% | 02, 07, 14, 18, 20, 22, 43, 54, 56 |
| Projeto e engenharia (ciclo de desenvolvimento, modelagem, refatoração, projetos) | 6 | 9,4% | 17,1% | 04, 24, 47, 54, 58, 60 |
| Depuração, leitura e avaliação crítica de código | 6 | 9,4% | 17,1% | 04, 41, 45, 49, 55, 66 |
| Colaboração com IA e *prompting* (engenharia de prompts, letramento e uso ético de IA) | 4 | 6,2% | 11,4% | 02, 07, 27, 49 |
| Outra (colaboração entre pessoas, eficiência) | 4 | 6,2% | 11,4% | 14, 19, 24, 43 |
| **NÃO INFORMADO** (competência genérica ou não declarada) | **29** | **45,3%** | — | 05, 06, 08, 09, 12, 13, 16, 17, 21, 23, 25, 29, 31, 32, 33, 34, 37, 39, 40, 42, 48, 50, 51, 53, 57, 59, 64, 65, 67 |

O maior grupo é o `NÃO INFORMADO`. Quase metade dos estudos não diz o que quer desenvolver além de "programar melhor": medem nota, desempenho em tarefa ou conclusão de exercício, sem nomear uma competência (ex.: 12, 16, 29, 42, 65). Esse é um achado sobre o campo, não um defeito da extração.

Entre os que declaram, o foco fica no começo da formação: resolução de problemas/pensamento computacional e sintaxe/conceitos básicos somam a maior parte. Competências de nível mais alto (projeto e engenharia, depuração e avaliação de código, colaboração com IA) aparecem em 14 estudos (21,9% de N: 02, 04, 07, 24, 27, 41, 45, 47, 49, 54, 55, 58, 60, 66).

As metas afetivas são frequentes (13). Em dois estudos são a única meta declarada: autoeficácia e carga cognitiva (44) e engajamento (63). A maioria dos estudos declara de 1 a 3 categorias (29 dos 35).

Em vários casos a competência é declarada mas não medida: o estudo fala de resolução de problemas, pensamento crítico ou colaboração, e a avaliação mede só conhecimento de conteúdo ou percepção (02, 24, 27, 28, 46, 47; ver `obs` de cada um).

### 2. Mudança de conteúdo declarada

| Situação | n | % de N | Artigos |
|---|---:|---:|---|
| Efetivada (ao menos uma) | 2 | 3,1% | 02, 38 |
| Só recomendada | 14 | 21,9% | 06, 09, 14, 15, 25, 26, 27, 36, 39, 49, 51, 53, 59, 61 |
| NÃO INFORMADO | 48 | 75,0% | demais |

Temas (um artigo pode ter vários; E = efetivada, R = recomendada):

| Tema | n | % de N | E | Artigos E | R | Artigos R |
|---|---:|---:|---:|---|---:|---|
| Ensinar a usar/colaborar com IA (prompting, letramento, limites, vieses, ética) | 12 | 18,8% | 1 | 38 | 11 | 02, 06, 15, 25, 26, 27, 49, 51, 53, 59, 61 |
| Avaliar, verificar e corrigir código ou respostas da IA (papel de "navigator") | 7 | 10,9% | 0 | — | 7 | 06, 25, 26, 39, 49, 53, 59 |
| Subir o nível: menos sintaxe/escrita, mais problemas complexos, projeto, conceitos | 6 | 9,4% | 1 | 02 | 5 | 09, 14, 27, 39, 53 |
| Decomposição de problemas / pensamento computacional como conteúdo | 5 | 7,8% | 1 | 38 | 4 | 02, 06, 27, 61 |
| Sequenciar: fundamentos sem IA antes, integração gradual, com e sem IA | 4 | 6,2% | 0 | — | 4 | 14, 39, 49, 59 |
| Metacognição, autorregulação e reflexão como conteúdo | 4 | 6,2% | 0 | — | 4 | 15, 36, 49, 61 |

Mudança de conteúdo feita de verdade é rara: 2 de 64. No 02, um piloto usou código mínimo (até 20 linhas) com frameworks prontos, sem exigir que o aluno entenda os modelos por trás. No 38, as aulas passaram a incluir instrução sobre decomposição de problemas com exemplos de prompts por subobjetivo.

As recomendações apontam para o mesmo lado: ensinar a trabalhar com a IA (12) e a verificar o que ela produz (7). Cinco recomendam subir o nível de abstração, ou seja, tirar tempo da escrita de código básico e dar a projeto, conceitos ou problemas complexos (09, 14, 27, 39, 53). Quatro recomendam o contrário em termos de ordem: garantir os fundamentos sem IA primeiro (39 propõe zonas "No-AI" nas 4–6 primeiras semanas; 59, ensinar sintaxe e lógica antes de liberar a IA).

Muitos estudos dizem explicitamente que o conteúdo foi o mesmo entre os grupos (ex.: 26, 29, 43, 45, 46, 48, 54, 62). No desenho experimental típico, a LLM é acrescentada a uma disciplina que não muda.

### 3. Mudança de avaliação declarada

| Situação | n | % de N | Artigos |
|---|---:|---:|---|
| Efetivada (ao menos uma) | 7 | 10,9% | 04, 12, 21, 32, 38, 49, 64 |
| Só recomendada | 9 | 14,1% | 02, 03, 06, 09, 19, 25, 36, 39, 67 |
| NÃO INFORMADO | 48 | 75,0% | demais |

Tipos (um artigo pode ter vários; 21 e 32 têm o mesmo tipo como efetivado e recomendado):

| Tipo | n | % de N | E | Artigos E | R | Artigos R |
|---|---:|---:|---:|---|---:|---|
| Prova ou avaliação sem IA (presencial, papel, assistente desligado, refazer sem LLM) | 5 | 7,8% | 5 | 04, 12, 21, 38, 64 | 0 | — |
| Foco no processo (log de prompts, histórico Git, evidência de raciocínio) | 5 | 7,8% | 1 | 64 | 4 | 02, 03, 06, 39 |
| Questões resistentes à IA (novas, personalizadas, localizadas, aleatorizadas, mais difíceis) | 5 | 7,8% | 3 | 21, 32, 64 | 2 | 09, 67 |
| Defesa ou verificação oral do código | 4 | 6,2% | 1 | 21 | 4 | 02, 06, 21, 39 |
| Tarefas com código gerado por IA (corrigir, comparar, engenharia reversa) | 3 | 4,7% | 1 | 49 | 2 | 25, 39 |
| Declaração ou política de uso de IA | 3 | 4,7% | 2 | 38, 64 | 1 | 06 |
| IA como instrumento do professor para avaliar (gerar testes, feedback, analytics) | 3 | 4,7% | 1 | 32 | 3 | 19, 32, 36 |
| Outra (sequência de suporte, componentes de conhecimento, aula invertida) | 2 | 3,1% | 0 | — | 2 | 03, 09 |

A avaliação muda mais que o conteúdo (7 efetivadas contra 2). Mas a mudança feita é, na maior parte, de proteção: tirar a IA da prova (5 de 7) e dificultar a cola com questões novas ou aleatorizadas (21, 32, 64). O 21 é o caso mais completo: provas em papel sem IDE, tarefa em laboratório sem ChatGPT, defesa interativa dos trabalhos e tarefas novas a cada ano.

As recomendações vão em outra direção: avaliar o processo (log de colaboração com a IA valendo 40% da nota no 02; histórico de commits e defesa oral obrigatória no 39) em vez de só o código final. Essas propostas quase não aparecem como efetivadas; a exceção parcial é o 64, em que professores entrevistados acompanham o histórico no GitHub.

Só um estudo efetivou uma avaliação que incorpora a IA como objeto: no 49, as provas passaram a incluir correção de código gerado por LLM. Os outros usos de IA na avaliação são do lado do professor (32 gera testes com ChatGPT).

## Cruzamentos

### Competência × nível de ensino

Um artigo conta em cada nível que cobre (17, 22, 41, 47, 59 cobrem graduação e pós).

| Nível | n | Sintaxe | RP/PC | Depur. | Projeto | IA | Meta | Ordem sup. | Afetivas | Outra | NI |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EF anos iniciais | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| EF anos finais | 4 | 3 | 3 | 0 | 0 | 0 | 1 | 1 | 3 | 1 | 0 |
| Ensino Médio | 5 | 2 | 2 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 1 |
| Graduação | 47 | 9 | 12 | 6 | 6 | 4 | 7 | 6 | 7 | 2 | 24 |
| Pós-graduação | 7 | 1 | 2 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 3 |
| Outro/formação livre | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| NÃO INFORMADO | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

Leitura: na educação básica (12 estudos) quase todos declaram competência (só o 06 não), com foco em pensamento computacional, conceitos básicos e metas afetivas. Na graduação, metade (24 de 47; 51%) não declara. Projeto e engenharia, depuração/avaliação de código e colaboração com IA só aparecem na graduação e na pós. Uma leitura possível: estudos com crianças e adolescentes partem de referenciais de pensamento computacional que nomeiam competências; na graduação a disciplina de programação é tomada como objetivo em si.

### Mudanças × tipo de estudo

| Tipo de estudo | n | Conteúdo E | Conteúdo só R | Avaliação E | Avaliação só R | Artigos com algo efetivado |
|---|---:|---:|---:|---:|---:|---|
| quase-experimento | 20 | 0 | 2 | 1 | 2 | 12 |
| experimento | 13 | 0 | 3 | 2 | 0 | 04, 21 |
| desenv. de ferramenta c/ avaliação | 8 | 0 | 1 | 1 | 0 | 32 |
| outro (piloto/comparativo) | 5 | 1 | 0 | 0 | 1 | 02 |
| métodos mistos | 5 | 0 | 3 | 0 | 3 | — |
| NÃO INFORMADO | 5 | 1 | 3 | 2 | 1 | 38, 49 |
| observacional/exploratório | 4 | 0 | 2 | 1 | 2 | 64 |
| estudo de caso | 2 | 0 | 0 | 0 | 0 | — |
| survey | 1 | 0 | 0 | 0 | 0 | — |
| relato de experiência | 1 | 0 | 0 | 0 | 0 | — |

Leitura: experimentos e quase-experimentos (33 estudos) quase não mudam conteúdo nem avaliação; isso é coerente com o desenho, que mantém tudo igual exceto o acesso à LLM. Nos três casos efetivados desse grupo (04, 12, 21), a "mudança" é tirar a IA da avaliação, o que também serve de controle do próprio estudo. As mudanças mais substantivas vêm de estudos sem tipo declarado ou de desenho descritivo (38, 49, 64) e de um piloto (02).

### Mudanças × nível de ensino

| Nível | n | Conteúdo (E/R) | Avaliação (E/R) | Efetivada |
|---|---:|---:|---:|---|
| EF anos iniciais | 3 | 0 | 1 | — |
| EF anos finais | 4 | 2 | 1 | — |
| Ensino Médio | 5 | 2 | 1 | — |
| Graduação | 47 | 11 | 11 | 02, 04, 12, 21, 38, 49, 64 |
| Pós-graduação | 7 | 1 | 2 | 32 |

Toda mudança efetivada está no ensino superior. Na educação básica só há recomendações.

### Competência declarada × mudança declarada

| Grupo | n | Alguma mudança (E/R) | Mudança efetivada |
|---|---:|---:|---:|
| Competência declarada | 35 | 12 | 4 |
| Competência NÃO INFORMADO | 29 | 12 | 4 |

Declarar uma competência não se associa a declarar mudança. Os estudos que mais propõem mudanças (39, 59, 64) estão entre os que não declaram competência: são estudos que observam o efeito da IA sobre o curso, não que buscam desenvolver algo com ela.

### Colaboração com IA: competência × conteúdo

Competência "colaboração com IA/prompting": 02, 07, 27, 49. Conteúdo sobre usar ou verificar IA (efetivado ou recomendado): 13 artigos (02, 06, 15, 25, 26, 27, 38, 39, 49, 51, 53, 59, 61). Interseção: 02, 27, 49. Leitura: muito mais estudos recomendam ensinar a trabalhar com IA (13) do que tomam isso como objetivo do próprio estudo (4).

### Ano

| Ano | n | Competência OK | Alguma mudança | Mudança efetivada |
|---|---:|---:|---:|---:|
| 2023 | 2 | 0 | 2 | 1 |
| 2024 | 14 | 5 | 5 | 3 |
| 2025 | 23 | 16 | 5 | 1 |
| 2026 | 23 | 14 | 10 | 2 |
| sem ano | 2 | 0 | 2 | 1 |

Sem tendência clara. Mudança efetivada continua rara em todos os anos (2026: 2 de 23).

## Achados principais

1. **Quase metade dos estudos não diz que competência quer desenvolver.** 29 de 64 (45,3%) ficam em "aprender a programar"; na graduação, 24 de 47 (51%). (05, 12, 16, 21, 29, 42, 65 e demais da tabela.)
2. **"Engenheiro de prompt" quase não é objetivo de ensino.** Colaboração com IA e *prompting* é competência-alvo em 4 de 64 (6,2%: 02, 07, 27, 49). Como recomendação de conteúdo aparece mais (12 estudos ensinam a usar IA; 7 a verificar o que ela produz), mas só 1 o fez de fato (38).
3. **O foco continua no começo da formação.** Resolução de problemas/pensamento computacional (19) e sintaxe/conceitos (15) dominam; competências de nível mais alto (projeto, depuração/avaliação de código, colaboração com IA) aparecem em 14 (21,9%) e só no ensino superior. (02, 04, 07, 24, 27, 41, 45, 47, 49, 54, 55, 58, 60, 66.)
4. **Conteúdo quase não muda.** Mudança de conteúdo efetivada em 2 de 64 (3,1%: 02, 38); 14 só recomendam; 48 (75%) não tratam do tema. Vários dizem que o conteúdo foi idêntico entre grupos (26, 43, 46, 54, 62).
5. **A avaliação muda mais, mas para se proteger da IA.** 7 de 64 (10,9%) efetivaram mudança; em 5 delas a mudança é prova sem IA (04, 12, 21, 38, 64) e em 3, questões novas ou aleatorizadas (21, 32, 64). Só 1 incorporou a IA como objeto da avaliação (49: corrigir código de LLM na prova).
6. **O que se recomenda é diferente do que se faz.** Recomendações de avaliação focam processo (02, 03, 06, 39) e defesa oral (02, 06, 21, 39); nenhuma recomendação pede prova sem IA, e é isso que as efetivadas mais fazem.
7. **Sobre o nível de abstração, o campo está dividido.** 6 estudos defendem subir o nível (menos sintaxe, mais projeto e conceitos: 02, 09, 14, 27, 39, 53) e 4 defendem garantir os fundamentos sem IA antes (14, 39, 49, 59). O 39 propõe as duas coisas em sequência.

## Casos que destoam

- **02** é o único com mudança de conteúdo efetivada no sentido de "subir o nível": código mínimo com frameworks prontos, sem exigir entender os modelos. É um piloto (tipo "outro") e mediu interesse, não a competência declarada (pensamento computacional, colaboração com IA).
- **38** é o estudo mais coerente para a QP6: declara a competência (decomposição de problemas), muda o conteúdo (aulas de decomposição com prompts por subobjetivo) e a avaliação (IA permitida nos trabalhos, proibida nas avaliações somativas, com declaração de uso). Não tem tipo de estudo declarado.
- **49** é o único que coloca código gerado por LLM dentro da prova, para o aluno corrigir. Os autores, porém, não dizem explicitamente que essa tarefa foi criada por causa da LLM (obs).
- **64** relata mudanças de avaliação feitas por professores (prova em papel, histórico no GitHub, declaração de uso, refazer sem LLM), mas vindas de entrevistas, não de uma intervenção do estudo. É a melhor fonte sobre o que professores estão fazendo, e a mais fraca como evidência de efeito.
- **39** reúne o conjunto mais completo de recomendações (zonas sem IA, engenharia reversa de código de IA, defesa oral, Git), mas nenhuma foi aplicada. A declaração obrigatória de uso que havia sido registrada como efetivada foi rebaixada na revisão.
- **44** e **63** têm como única meta uma variável afetiva (autoeficácia/carga cognitiva; engajamento), sem habilidade de programação como alvo.

## Lacunas

- **Competência-alvo não nomeada** em 45,3% dos estudos. Sem isso, não dá para saber se a LLM ajuda a desenvolver o quê.
- **Competência declarada não é medida.** Vários estudos nomeiam resolução de problemas, pensamento crítico ou colaboração e medem só conteúdo ou percepção (02, 24, 27, 28, 46, 47). A QP6 e a QP4 se desencontram aqui.
- **Colaboração com IA não é ensinada nem avaliada.** Só 4 estudos a tomam como objetivo; nenhum a avalia com instrumento próprio na extração; 1 efetivou conteúdo sobre ela.
- **Mudança curricular quase não é estudada.** 2 estudos com conteúdo alterado; nenhum compara um currículo redesenhado para a IA com o tradicional.
- **Avaliação de processo é proposta, não testada.** Log de prompts, Git e defesa oral aparecem como recomendação; nenhum estudo mede se essas formas avaliam melhor.
- **Educação básica:** nenhuma mudança efetivada de conteúdo ou avaliação em 12 estudos.
- **Nível de abstração** (pergunta de Sena "ninguém programa em assembler; viraram piores?"): nenhum estudo testa se subir o nível de abstração com IA preserva ou prejudica a compreensão de base. Há opiniões dos dois lados (achado 7), sem dado.

## Ameaças e cautelas

- **Decisão da revisão sobre competência.** A regra "Competência genérica ou não especificada" (categorias.md) transformou 29 valores do extrator em `NÃO INFORMADO`. Com outra regra, vários seriam "sintaxe e conceitos básicos" (ex.: 42, conhecimento de sintaxe e lógica em Java; 29, sintaxe e conceitos de Python). Logo, o grupo "sintaxe" está subcontado e o `NÃO INFORMADO` mede "não declarado como competência", não "sem foco".
- **Decisão da revisão sobre mudanças.** A regra "Mudança efetivada × recomendada, ou não motivada pela LLM" rebaixou 7 registros de `[efetivada]`: para `[recomendada]` em 26 (conteúdo), 02, 25, 39 (avaliação) e para `NÃO INFORMADO` em 14, 40, 59 (avaliação). Com uma regra menos estrita, as avaliações efetivadas seriam 13 em vez de 7.
- **A regra não foi aplicada de forma idêntica.** 04 e 12 ficaram `[efetivada]`, embora a obs diga que a prova sem IA pode ser controle do estudo (situação que levou 59 e 62 a `NÃO INFORMADO`). Se 04 e 12 seguirem a mesma regra, as avaliações efetivadas caem para 5.
- **Codificação multirrótulo feita por uma pessoa (o assistente).** As fronteiras entre "resolução de problemas" e "ordem superior", e entre "sintaxe" e "resolução de problemas" (ex.: 35, 62), são de julgamento. Os rótulos estão no CSV para conferência.
- **Viés de relato.** "Mudança declarada" depende do que os autores escrevem. Disciplinas podem ter mudado a avaliação sem que o artigo diga.
- **Contagem por artigo, não por peso.** Um estudo com várias recomendações conta 1 em cada tema.

## Sugestões para o relatório

- **Gráfico de barras horizontais** das competências-alvo (eixo x: n de artigos; eixo y: categoria), com a barra `NÃO INFORMADO` em destaque. Fonte: tabela 1 / `QP6-codificacao.csv`.
- **Barras empilhadas lado a lado** "conteúdo" e "avaliação" com três segmentos (efetivada, só recomendada, NÃO INFORMADO). Mostra em um olhar que quase tudo é recomendação ou silêncio.
- **Gráfico de barras divergentes ou pontos pareados** por tipo de mudança de avaliação: efetivadas à esquerda, recomendadas à direita. Evidencia o achado 6 (prova sem IA só do lado efetivado; processo/oral só do lado recomendado).
- **Mapa de calor** competência × nível de ensino (tabela de cruzamento), com a coluna NI.
- **Quadro** com os 8 estudos de mudança efetivada (02, 04, 12, 21, 32, 38, 49, 64): o que mudou, nível, tipo de estudo.
- **Conversa com outras QPs:**
  - QP4: competência declarada × o que foi medido (lacuna 2). Os estudos com prova sem IA efetivada (04, 12, 21, 38) são os mesmos que dão medida sem LLM na QP4/QP7.
  - QP7: a prova sem IA é ao mesmo tempo mudança de avaliação (QP6) e condição de medida sem LLM (QP7); deixar claro que é o mesmo fato visto de dois lados.
  - QP5: o conteúdo recomendado "verificar e corrigir código de IA" corresponde ao papel de revisor que sobra ao aluno; checar se os estudos em que o aluno "revisa código da LLM" (QP5) coincidem com 25, 39, 49, 53, 59.
  - QP2: as competências de projeto/engenharia (24, 47, 58) vêm de disciplinas de engenharia de software.
  - Discussão com as perguntas de Sena: "todo mundo vai virar engenheiro de prompt?" — os dados dizem que, por ora, quase ninguém ensina isso (achado 2); "conteúdos e avaliação estão sendo alterados?" — pouco, e sobretudo a avaliação, de forma defensiva (achados 4–5); "nível superior de abstração" — debate aberto, sem medida (achado 7).

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 38 | Mudança de conteúdo declarada | Valor sem etiqueta `[efetivada]`/`[recomendada]`. Pelo texto ("anexados às aulas", "discussões/demonstrações") foi tratado como efetivado. |
| 04, 12 | Mudança de avaliação declarada | Marcados `[efetivada]`, mas a obs diz que pode ser controle do estudo ou não motivado pela LLM. Em 59 e 62, situação parecida virou `NÃO INFORMADO`. Uniformizar. |
| 64 | Mudanças de conteúdo e avaliação | Práticas de professores relatadas em entrevista: no conteúdo viraram `NÃO INFORMADO` ("não é mudança declarada pelos autores"), na avaliação ficaram `[efetivada]`. Critério diferente para a mesma fonte. |
| 02 | Mudança de conteúdo declarada | Mantém `[efetivada]` (código mínimo com frameworks), enquanto a avaliação do mesmo framework foi rebaixada para `[recomendada]` por não estar claro se foi aplicada no piloto. Conferir se o conteúdo tem a mesma dúvida. |
| 45 | Competência-alvo | Valor inclui "pensamento computacional como objetivo do curso", mas a obs diz que não é alvo da intervenção. Codificado só como depuração. |
| 61 | Competência-alvo | Ficou OK ("desempenho em programação; fluxo; autoeficácia") embora a obs diga que "não mira competência específica"; casos parecidos (ex.: 12, 42) viraram `NÃO INFORMADO`. |
| 16, 29, 34, 37, 40, 42, 48 | Matriz × extração | Marcados R na matriz para QP6, mas os três campos estão `NÃO INFORMADO` na extração (a competência foi rebaixada na revisão). |
| 18, 20, 24, 28, 35, 41, 43, 45, 46, 47, 52, 54, 55, 56, 60, 62, 66 | Matriz × extração | Marcados R na matriz, mas sem mudança de conteúdo nem de avaliação na extração (respondem só pela competência). |
| 06, 09, 12, 19, 21, 25, 32, 39, 51, 53, 59, 64 | Matriz × extração | Marcados N na matriz, mas a extração registra alguma mudança de conteúdo ou avaliação. A matriz subestima a QP6 nesses artigos. |
