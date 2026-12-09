# QP7 — Dependência e desempenho sem a LLM: os estudos investigam dependência excessiva ou perda de habilidade, medem o desempenho do estudante sem acesso à LLM (inclusive retenção e transferência) e que mitigações adotam?

> Números refeitos por `sintese/scripts/QP7.py` (saída completa em `scripts/QP7-saida.md`). Codificação em `QP7-codificacao.csv`. N = 64.

## Resposta curta

Quase todos os estudos falam de dependência, mas poucos a examinam. 54 de 64 (84,4%) mencionam o tema, e só 12 (18,8%) o analisam nos resultados. Esses 12 usam medidas indiretas: logs, frequência de uso, entrevistas ou prova sem IA. 29 (45,3%) têm alguma medida sem a LLM, mas só 12 (18,8%) aplicam uma prova sem a LLM a quem a usou. Nos outros, a medida "sem LLM" é a do grupo controle. Nenhum estudo mede retenção (0/64). Mitigações aparecem em 44 (68,8%), mas são testadas sem a LLM em poucos casos.

## Cobertura

**Matriz de viabilidade (QP7):** R = 7 (05, 25, 35, 38, 39, 59, 62); P = 23; N = 34 (53,1%). É uma das QPs com menos cobertura do mapeamento.

**NÃO INFORMADO por campo:**

| Campo | NÃO INFORMADO | Observação |
|---|---:|---|
| Dependência investigada | 0 (0,0%) | A regra de revisão obriga Sim/Não; o que falta aparece como `[citada]` (42). |
| Desempenho medido sem LLM | 21 (32,8%) | Um terço do corpus não diz se o aluno tinha acesso à LLM na hora da medida. |
| Retenção | 1 (1,6%) | 08: fala em "retenção" sem informar o intervalo. |

**Peso da revisão humana.** 29 campos de `Desempenho medido sem LLM` vinham AMBÍGUO/INCOMPLETO. Desses, 16 viraram NÃO INFORMADO: 9 eram "Sim" e 7 eram "Não". A regra aplicada foi "Silêncio sobre as condições da medida" (categorias.md): se o artigo não diz se o aluno tinha acesso à LLM no pós-teste, o campo fica NÃO INFORMADO. Em `Dependência investigada`, 15 de 64 vinham AMBÍGUO. A regra única de dependência ([analisada] × [citada]) foi aplicada aos 64.

## Resultados

### 1. Dependência investigada

| Categoria | n | % de N | Artigos |
|---|---:|---:|---|
| Sim [analisada] | 12 | 18,8% | 05, 14, 22, 25, 29, 35, 36, 38, 39, 55, 59, 63 |
| Sim [citada] | 42 | 65,6% | 01, 02, 03, 04, 06, 07, 09, 12, 13, 15, 16, 17, 18, 20, 21, 24, 26, 27, 28, 33, 34, 37, 40, 41, 42, 43, 46, 47, 49, 50, 51, 52, 53, 54, 56, 57, 58, 61, 62, 64, 65, 67 |
| Não (nem menciona) | 10 | 15,6% | 08, 19, 23, 31, 32, 44, 45, 48, 60, 66 |

A dependência é o risco mais lembrado e o menos estudado. Dois terços dos artigos citam o tema na introdução, na revisão ou na discussão, sem medi-lo (ex.: 15, 16, 28, 52). Em vários deles, a dependência motiva o desenho da ferramenta (dicas, reflexão, perguntas socráticas), mas o efeito sobre a dependência não é medido (18, 28, 41, 43, 54).

Nenhum dos 12 estudos `[analisada]` tinha a dependência como hipótese com instrumento próprio. Em vários, o tema aparece na análise sem ter sido planejado (22, 29, 36, 55, 63). Os 10 que não mencionam o tema são, em boa parte, estudos em que o aluno não conversa com a LLM (19, 32, 45, 48) ou estudos de ferramenta (23, 31, 66).

#### 1a. Como a dependência foi investigada (só os 12 `[analisada]`)

| Método | n | % de n=12 | Artigos |
|---|---:|---:|---|
| Logs de interação (prompts, sequências, frequência registrada) | 5 | 41,7% | 05, 29, 35, 36, 55 |
| Prova ou pós-teste sem IA, ligado ao padrão de uso | 5 | 41,7% | 05, 25, 38, 39, 59 |
| Frequência de uso (questionário/autorrelato) | 4 | 33,3% | 14, 25, 38, 39 |
| Entrevistas ou análise qualitativa | 3 | 25,0% | 14, 22, 63 |
| Escala de percepção sobre efeitos negativos | 2 | 16,7% | 25, 59 |
| Perguntas de compreensão após a tarefa | 1 | 8,3% | 35 |

*Categorias múltiplas; a soma passa de 12.*

Há dois caminhos principais. O primeiro observa **como** o aluno usa a LLM: cópia de enunciado, pedido de solução completa, sequência perguntar → copiar (05, 35, 36, 55). O segundo cruza **quanto** ele usa com a nota numa prova sem IA (25, 38, 39, 59). Só 05 combina os dois: perfis de interação tirados dos prompts e um pós-teste feito sem ChatGPT.

Nenhum estudo mede "perda de habilidade" ao longo do tempo. O próprio 05 registra que não o fez. "Dependência" quase sempre quer dizer padrão de uso num momento, não um declínio de competência.

#### 1b. O que os estudos `[analisada]` encontraram

| Achado | n | % de n=12 | Artigos |
|---|---:|---:|---|
| Padrões de cópia ou uso passivo observados | 5 | 41,7% | 05, 14, 22, 35, 36 |
| Menos conhecimento prévio → uso mais dependente | 5 | 41,7% | 05, 29, 35, 38, 59 |
| Uso dependente ligado a pior desempenho sem IA | 4 | 33,3% | 05, 25, 29, 59 |
| Sem associação clara entre uso e desempenho | 3 | 25,0% | 14, 38, 39 |
| Tarefa resolvida sem compreensão | 2 | 16,7% | 35, 39 |
| Orientação ou ferramenta reduz uso dependente | 2 | 16,7% | 05, 55 |
| Preocupação autorrelatada com dependência | 2 | 16,7% | 59, 63 |
| Dependência autorrelatada baixa | 1 | 8,3% | 25 |

*Categorias múltiplas.*

**Uso dependente e pior desempenho sem IA.** Em 05, os perfis "AI-Reliant Code Generators" tiveram pós-teste sem ChatGPT menor que os perfis que escrevem ou refinam o próprio código (sessão 1: F(4,138)=5,43, p<,001). Em 25, a frequência de uso correlacionou-se negativamente com as provas sem IA (prova 1 rho=−0,315; prova 2 −0,227; exame −0,175). Em 59, iniciantes que usaram ChatGPT foram pior nas provas supervisionadas sem a ferramenta (intermediária 5,95 × 8,33, p=0,001; final 5,61 × 6,66, p=0,046). Em 29, usuários frequentes com pré-teste baixo não ganharam em relação ao controle; os de uso pouco frequente ganharam (p=0,039).

**Desempenho na tarefa sem compreensão.** Em 39, quem dependia da IA teve nota muito maior nas tarefas (MSR 0,803 × 0,644) e nota igual na prova sem ferramenta (0,630 × 0,632). Os autores chamam isso de "competency hollowing". Em 35, quem colou o enunciado e gerou a solução completa passou nos testes, mas mostrou compreensão fraca da solução.

**Sem associação.** Em 14, a frequência de uso não se associou à nota final (Spearman −0,1, p=0,471); as entrevistas mostraram aceitação de sugestões sem compreensão. Em 38, o uso de IA não previu a nota dos trabalhos. Os alunos menos proficientes recorreram mais à IA, o que é seleção e não efeito (ver "Pontos a conferir"). Em 25, os autores concluem que os alunos "ainda não" desenvolveram dependência: só 5% usaram toda semana.

**Redução do uso dependente.** Em 05, os perfis mudaram depois do treino em prompts e do guia (χ² p<,001), com menos geração direta de código. Em 55, os pedidos de solução direta caíram de 4,2 para 1,1 por sessão com a ferramenta socrática, contra 6,8 constantes no ChatGPT livre. Nenhum dos dois mostra que essa mudança melhora o desempenho sem a LLM: 55 é NÃO INFORMADO nesse campo, e 05 não compara sessões quanto à aprendizagem.

### 2. Desempenho medido sem a LLM

| Categoria | n | % de N | Artigos |
|---|---:|---:|---|
| Sim | 29 | 45,3% | 04, 05, 12, 13, 14, 15, 16, 17, 19, 21, 22, 25, 28, 29, 31, 35, 38, 39, 41, 42, 48, 50, 52, 56, 59, 61, 62, 65, 67 |
| Não | 14 | 21,9% | 02, 06, 09, 18, 20, 23, 36, 44, 47, 51, 60, 63, 64, 66 |
| NÃO INFORMADO | 21 | 32,8% | 01, 03, 07, 08, 24, 26, 27, 32, 33, 34, 37, 40, 43, 45, 46, 49, 53, 54, 55, 57, 58 |

**De que forma (só os 29 "Sim"):**

| Forma da medida sem LLM | n | % de n=29 | % de N | Artigos |
|---|---:|---:|---:|---|
| A. Quem usou a LLM fez prova/teste declarado sem a LLM | 12 | 41,4% | 18,8% | 05, 12, 16, 17, 21, 22, 25, 38, 39, 41, 59, 62 |
| B1. Só a condição sem LLM; o grupo LLM foi medido com a LLM aberta | 8 | 27,6% | 12,5% | 13, 14, 31, 35, 50, 56, 65, 67 |
| B2. Só o grupo controle sem LLM; acesso do grupo LLM na medida não declarado | 5 | 17,2% | 7,8% | 15, 28, 29, 52, 61 |
| C. O aluno não interage com a LLM (medidas sem LLM por construção) | 3 | 10,3% | 4,7% | 19, 42, 48 |
| D. Declarada, mas sem resultado separado | 1 | 3,4% | 1,6% | 04 |

"Sim" nesse campo não quer dizer sempre a mesma coisa. Só a forma A responde ao núcleo da QP7: o aluno que estudou com a LLM consegue fazer sozinho? São 12 estudos. Em B1, a "medida sem LLM" é a condição de comparação de um desenho em que o grupo LLM foi avaliado **com** a ferramenta (ex.: 65, 65% × 43% de respostas corretas com e sem Copilot). Isso mede o desempenho assistido, não a aprendizagem. Em B2 há controle sem LLM, mas não se sabe se o grupo experimental tinha a LLM na hora da prova.

**Por que 21 ficaram NÃO INFORMADO.** A revisão humana aplicou a regra "Silêncio sobre as condições da medida": se o artigo não diz se o aluno tinha acesso à LLM no pós-teste, o campo fica NÃO INFORMADO. Isso muda a leitura de duas formas.

1. Muitos estudos com pré/pós-teste e resultado positivo (ex.: 01, 07, 24, 27, 33, 54, 55) não permitem dizer se o ganho vale sem a ferramenta. Dos 21 NÃO INFORMADO, 13 têm resultado geral positivo (ver Cruzamentos).
2. Seis desses 21 têm um grupo controle realmente sem LLM, com a mesma avaliação (01, 26, 27, 34, 45, 54), e 55 tem um controle descrito de forma ambígua. É a mesma situação dos 5 estudos B2, que ficaram "Sim". A fronteira entre "Sim (via controle)" e "NÃO INFORMADO" não foi aplicada de forma uniforme (ver "Pontos a conferir"). Os 14 restantes não têm nenhuma condição sem LLM.

### 3. Retenção e transferência

| Categoria | n | % de N | Artigos |
|---|---:|---:|---|
| Sim | **0** | **0,0%** | — |
| Não | 63 | 98,4% | todos menos 08 |
| NÃO INFORMADO | 1 | 1,6% | 08 |

**Nenhum dos 64 estudos aplica teste tardio.** Todas as medidas são imediatas: na mesma sessão (17, 22, 35, 41, 65), ao fim de um módulo (16) ou ao fim da disciplina (21, 59, 62). Vários autores usam a palavra "retenção" ou "durável" para medidas imediatas (05, 08, 27, 39, 41). Em 41, os ganhos são chamados de "delayed/durable" num pós-teste da mesma sessão de cerca de 40 minutos. A retenção aparece com frequência como trabalho futuro (ex.: 01, 03, 22, 28, 29, 55, 63).

**Transferência** não é campo próprio da extração. Nenhum estudo descreve tarefa de transferência planejada. O mais próximo é 62, com pós-teste de questões "distintas dos exercícios feitos", sem acesso à ferramenta.

### 4. Mitigações implementadas

Codificadas a partir de `Grau de restrição` e `obs`. Só o que foi **implementado** conta; recomendações ficam de fora.

| Mitigação | n | % de N | Artigos |
|---|---:|---:|---|
| Treino ou roteiro de prompts | 10 | 15,6% | 05, 07, 14, 20, 27, 33, 34, 38, 44, 65 |
| Dicas em vez de código | 9 | 14,1% | 01, 22, 24, 28, 29, 40, 46, 62, 66 |
| Regras de uso (não copiar, não pedir código, registrar uso) | 6 | 9,4% | 02, 25, 39, 46, 47, 50 |
| Reflexão, justificativa ou mapa mental obrigatórios | 6 | 9,4% | 02, 07, 18, 43, 54, 56 |
| Avaliação sem IA ou defesa oral como salvaguarda | 6 | 9,4% | 02, 21, 25, 38, 39, 59 |
| Perguntas-guia / socrático | 5 | 7,8% | 03, 41, 54, 55, 56 |
| Ajuda só após tentativa própria ou após submissão | 5 | 7,8% | 18, 22, 31, 45, 54 |
| Aluno não interage com a LLM (só professor/ferramenta) | 5 | 7,8% | 19, 32, 42, 45, 48 |
| Supervisão do professor durante o uso | 4 | 6,2% | 12, 15, 43, 52 |
| Bloqueio técnico (cópia bloqueada, código oculto, quebra-cabeça) | 3 | 4,7% | 17, 26, 55 |
| *Nenhuma mitigação identificada* | 20 | 31,2% | 04, 06, 08, 09, 13, 16, 23, 35, 36, 37, 49, 51, 53, 57, 58, 60, 61, 63, 64, 67 |

*Categorias múltiplas; 44 artigos têm pelo menos uma.*

Há dois grupos. As mitigações **de desenho** estão embutidas na ferramenta construída pelos autores: dicas, perguntas socráticas, ajuda só depois da tentativa, bloqueio técnico. Aparecem em 19 estudos. As mitigações **de regra ou formação** dependem da adesão do aluno: treino em prompts, regras de uso, supervisão. Neste segundo grupo, várias regras não tinham como ser verificadas. Em 50, a instrução era não pedir código, e houve cópia de código do Chat GLM. Em 47, o cumprimento da regra "dependia do aluno".

Algumas mitigações de desenho vazam. Em 29, a terceira dica entrega a solução. Em 31 e 51, o feedback pode trazer o código corrigido. Em 66, alguns exemplos mostram correções de linhas concretas.

A avaliação sem IA (provas em papel, defesa oral) aparece em 6 estudos como salvaguarda de desenho. É ela que permite, nesses estudos, a medida da forma A (21, 25, 38, 39, 59).

## Cruzamentos

### C1. Forma da medida sem LLM × direção dessa medida (contagem de votos)

| Forma | positivo | misto | sem diferença | negativo | não inf. | Total |
|---|---|---|---|---|---|---:|
| A. quem usou a LLM fez prova sem LLM | 5 (12, 16, 22, 41, 62) | 1 (05) | 3 (17, 21, 39) | 3 (25, 38, 59) | 0 | 12 |
| B1. grupo LLM medido com a LLM aberta | 5 (31, 50, 56, 65, 67) | 3 (13, 14, 35) | 0 | 0 | 0 | 8 |
| B2. acesso do grupo LLM não declarado | 1 (28) | 2 (29, 52) | 1 (15) | 1 (61) | 0 | 5 |
| C. aluno não interage com a LLM | 2 (42, 48) | 0 | 1 (19) | 0 | 0 | 3 |
| D. sem resultado separado | 0 | 0 | 0 | 0 | 1 (04) | 1 |

*Contagem de votos, não peso de evidência. Direção da comparação sem LLM codificada a partir do valor do campo e de `Resultados reportados`.*

**Leitura.** Quando o grupo LLM é medido com a ferramenta aberta (B1), não há nenhum resultado negativo nem "sem diferença" (0/8). Quando quem usou a LLM faz prova sem ela (A), 6 de 12 são sem diferença ou negativos. Os três mistos de B1 seguem o mesmo padrão: ganho na tarefa e perda ou empate em compreensão (13, 14, 35). O mesmo estudo pode ser positivo na tarefa e neutro na prova (39, 59). Quanto mais perto a medida chega da QP7, menos positivo é o quadro.

### C2. Desempenho sem LLM × direção geral do resultado (como os autores dizem)

| Desempenho sem LLM | positivo | misto | sem diferença | negativo | não inf. | não se aplica | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sim | 14 | 9 | 3 | 3 | 0 | 0 | 29 |
| Não | 5 (18, 23, 47, 64, 66) | 1 (20) | 0 | 0 | 0 | 8 | 14 |
| NÃO INFORMADO | 13 | 3 | 3 | 0 | 1 (57) | 1 (49) | 21 |

**Leitura.** Os três estudos com direção geral negativa (25, 59, 61) estão todos entre os que medem sem LLM. Entre os 35 que não medem sem LLM ou não informam, há 18 positivos e nenhum negativo. Uma leitura possível: o resultado negativo só aparece quando a LLM é retirada. Um corpus que raramente a retira tende a parecer mais favorável. Entre os 13 positivos NÃO INFORMADO, há pré/pós-testes com ganhos grandes (ex.: 33, 55) cuja condição de acesso não se conhece.

### C3. Dependência × conhecimento prévio analisado (QP8)

| Dependência | Analisa conhecimento prévio | Não analisa | Total |
|---|---|---:|---:|
| Sim [analisada] | 5 (05, 29, 35, 38, 59) | 7 | 12 |
| Sim [citada] | 11 (04, 06, 09, 15, 33, 41, 51, 52, 54, 57, 64) | 31 | 42 |
| Não | 2 (19, 48) | 8 | 10 |

**Leitura.** Os 5 estudos que cruzam dependência com conhecimento prévio apontam na mesma direção: o aluno com menos base usa a LLM de forma mais dependente ou se sai pior sem ela. Em 05, os "Reliant" tinham pré-teste de 5,5 contra 8,35 dos "Refiners". Em 35, 4 de 6 iniciantes geraram a solução completa, contra 2 de 6 intermediários. Em 59, iniciantes perderam nas provas e intermediários não. Fora do grupo `[analisada]`, 57 vai no mesmo sentido: os 2 alunos que "geram sem rastrear" não tinham conhecimento prévio, e nenhum foi aprovado. Dois casos vão no sentido contrário, ambos com ferramenta restrita (ver "Casos que destoam"): 41 e 48.

### C4. Mitigação de desenho × direção da medida sem LLM (só formas A e B2, n=17)

| Grupo | positivo | misto | sem diferença | negativo | Total |
|---|---|---|---|---|---:|
| Com mitigação de desenho | 4 (22, 28, 41, 62) | 1 (29) | 1 (17) | 0 | 6 |
| Sem mitigação de desenho | 2 (12, 16) | 2 (05, 52) | 3 (15, 21, 39) | 4 (25, 38, 59, 61) | 11 |

**Leitura.** Os 4 resultados negativos sem LLM vêm de estudos com uso livre ou só orientado (25, 38, 59, 61). Os 6 com ferramenta restrita não têm nenhum negativo. Uma leitura possível é que restringir a LLM protege a aprendizagem sem ela. Cautelas: n muito pequeno; as ferramentas restritas são dos próprios autores, que também avaliam; os negativos vêm de estudos naturalísticos ou correlacionais (25, 38). Mesmo com restrição, 17 (CodeTailor) não teve diferença no pós-teste sem suporte (1,4 × 0,8 de 10, p=,789).

**Comparações diretas "restrito × ChatGPT livre".** Sete estudos põem a ferramenta restrita contra o ChatGPT livre (17, 22, 24, 46, 55, 58, 66). Só 2 medem sem a LLM: 22 (positivo, Coef.=0,198, p<0,05) e 17 (sem diferença). Nos outros, a medida é NÃO INFORMADO (24, 46, 55, 58) ou não existe (66). O teste mais direto de mitigação × dependência quase não foi feito.

### C5. Dependência × desempenho sem LLM

| Dependência | Sim | Não | NÃO INFORMADO |
|---|---|---|---|
| Sim [analisada] (12) | 9 (05, 14, 22, 25, 29, 35, 38, 39, 59) | 2 (36, 63) | 1 (55) |
| Sim [citada] (42) | 17 | 8 | 17 |
| Não (10) | 3 (19, 31, 48) | 4 | 3 |

**Leitura.** 9 dos 12 `[analisada]` têm medida sem LLM, mas só 5 são da forma A (05, 22, 25, 39, 59), além de 38, cuja medida é anterior às tarefas. Os outros cruzam padrões de uso com medidas feitas com a LLM aberta (14, 35) ou com o controle (29). Entre os 42 `[citada]`, 17 nem permitem saber se a medida foi sem LLM.

### C6. Dependência × nível de ensino (múltiplo)

| Dependência | Fundamental | Médio | Graduação | Pós | Outro | NI |
|---|---:|---:|---:|---:|---:|---:|
| Sim [analisada] | 2 (36, 63) | 0 | 10 | 2 | 0 | 0 |
| Sim [citada] | 4 | 5 | 31 | 3 | 1 | 1 |
| Não | 1 | 0 | 6 | 2 | 0 | 1 |

**Leitura.** Na educação básica, só 2 estudos analisam dependência, ambos no Fundamental (36, 63), e nenhum dos dois mede desempenho sem LLM. No Ensino Médio, nenhum estudo analisa dependência. Mesmo assim, o único negativo da educação básica é de lá (61).

## Achados principais

1. **A dependência é muito citada e pouco analisada.** 54/64 (84,4%) mencionam o tema e 12/64 (18,8%) o analisam. Nenhum usa instrumento próprio de dependência nem mede perda de habilidade ao longo do tempo (05, 14, 22, 25, 29, 35, 36, 38, 39, 55, 59, 63).
2. **Nenhum estudo mede retenção:** 0/64 (63 Não, 1 NÃO INFORMADO). Nenhum faz transferência planejada. Vários chamam de "retenção" uma medida imediata (05, 08, 27, 39, 41).
3. **Só 12/64 (18,8%) aplicam prova sem a LLM a quem a usou** (05, 12, 16, 17, 21, 22, 25, 38, 39, 41, 59, 62). Os outros 17 "Sim" medem sem LLM só o grupo controle ou não usam a LLM com o aluno. Mais 21 (32,8%) não informam a condição.
4. **Quanto mais perto a medida chega da QP7, menos positivo é o resultado.** Com a LLM aberta (B1), 5/8 são positivos e 0/8 negativos ou sem diferença. Com prova sem LLM para quem a usou (A), 5/12 são positivos e 6/12 sem diferença ou negativos. Todos os 3 negativos gerais do corpus (25, 59, 61) têm medida sem LLM. Contagem de votos, não peso de evidência.
5. **O ganho na tarefa não aparece na prova.** 39: tarefas 0,803 × 0,644 e prova 0,630 × 0,632. 59: tarefas iguais e iniciantes piores na prova. 35: testes passam, compreensão fraca. 13 e 14: código melhor com ChatGPT, compreensão ou criatividade iguais ou menores.
6. **Iniciantes são os mais expostos.** Nos 5 estudos que cruzam dependência e conhecimento prévio, menos base vai junto com uso mais dependente ou pior desempenho sem IA (05, 29, 35, 38, 59; também 57). As exceções usam ferramentas restritas (41, 48).
7. **As mitigações são comuns, mas quase não são testadas sem a LLM.** 44/64 têm alguma mitigação, 19 delas embutidas na ferramenta. Só 6 desses 19 medem sem LLM. Nenhum desses 6 é negativo (22, 28, 41, 62 positivos; 29 misto; 17 sem diferença), mas o n é pequeno. Só 2 dos 7 estudos "restrito × ChatGPT livre" medem sem LLM (17, 22).

## Casos que destoam

- **61 (Ensino Médio, quase-experimento):** o grupo com ChatGPT foi **pior** no pós-teste que o controle sem ChatGPT (42,42 × 50,52; p=0,048), com menos fluxo e autoeficácia. Alunos relatam que o ChatGPT "gave me direct answers". É o único negativo da educação básica. Não se sabe se o grupo tinha acesso à ferramenta no pós-teste (B2).
- **59:** com prova supervisionada e monitoramento de teclas, iniciantes que usaram ChatGPT tiveram notas menores (d=0,745 na intermediária). As notas das tarefas foram iguais. É o desenho mais limpo do corpus para a QP7.
- **39 (naturalístico, N grande):** a nota nas tarefas sobe muito com IA e a nota na prova sem IA não muda. É o caso mais claro de desempenho assistido que não vira competência.
- **25:** a frequência de uso se correlaciona negativamente com todas as provas sem IA. Mesmo assim, os autores concluem que ainda não há dependência, com base no autorrelato. Medida e autorrelato divergem.
- **21 (experimento, ~180 alunos):** com tarefas desenhadas para dificultar respostas diretas, defesa oral e provas em papel, não houve diferença em nada (prova geral p=0,856). Uma leitura possível é que o desenho de avaliação neutralizou tanto o ganho quanto a perda.
- **41 e 48:** com ferramenta restrita, o resultado sobre iniciantes muda de sentido. Em 41 (socrático, sem entregar código), novatos tiveram o maior ganho no pós-teste sem IA, mas sem significância estatística e sem intervalo. Em 48 (LLM só gera questões), a vantagem **cresce** com o conhecimento prévio e só é significativa acima de certo pré-teste.
- **38:** o "negativo" sem LLM é seleção, não efeito. As avaliações sem IA ocorrem antes dos trabalhos e medem a proficiência de quem depois escolheu usar IA.
- **17:** ferramenta bem restrita (quebra-cabeça de Parsons), muito engajamento percebido (4,5 × 3,0) e nenhuma diferença no pós-teste sem suporte. Restringir não garante transferência.
- **64:** a taxa de aprovação sobe de 0,47 para 0,77 depois dos LLMs, sem teste estatístico. Os professores relatam provas em papel sem ferramenta, mas esses resultados não são reportados à parte (Não).

## Lacunas

- **Retenção: 0/64. Transferência planejada: 0/64.** Não há evidência sobre o efeito de longo prazo, que é a preocupação central de Sena ("consequência a longo prazo da incapacidade de escrever código").
- **Perda de habilidade não é medida em nenhum estudo.** "Dependência" vira padrão de uso num ponto do tempo (05, 36, 55) ou correlação uso × nota (14, 25, 38, 39).
- **Não há instrumento de dependência.** Os 12 `[analisada]` usam proxies: logs, frequência, entrevistas e itens soltos de percepção (25, 59).
- **Um terço do corpus (21/64) não diz se o aluno tinha a LLM na prova.** Isso torna inutilizáveis, para a QP7, vários pré/pós-testes positivos (01, 07, 24, 27, 33, 54, 55).
- **As mitigações não são comparadas entre si nem testadas sem a LLM.** Só 22 e 17 testam "restrito × livre" com prova sem IA. 05 e 55 mostram que a orientação reduz o uso dependente, mas não ligam isso à aprendizagem.
- **Educação básica:** 2 estudos analisam dependência no Fundamental (36, 63), nenhum com medida sem LLM. No Ensino Médio, 0 analisa dependência.
- **Duração curta.** Vários testes são da mesma sessão (17, 22, 35, 41, 65). O efeito de semanas ou semestres de uso só aparece em estudos naturalísticos (25, 39, 59).

## Ameaças e cautelas

- **Regra de dependência (categorias.md, "Fronteira das definições de Sim/Não").** A regra marca "Sim" sempre que o tema é citado, mesmo só como motivação. Por isso o grupo `[citada]` (42) é grande e diz pouco. A fronteira entre `[citada]` e `[analisada]` é discutível em casos com alguma análise de prompts ou percepção: 06, 50 e 57 ficaram `[citada]`; 22, 29, 36 e 63 ficaram `[analisada]`. Percepção de dependência medida em questionário ficou `[citada]` em 46 e 49 e entrou como `[analisada]` em 63 (tema de entrevista).
- **Regra "Silêncio sobre as condições da medida".** Ela é conservadora e produz os 21 NÃO INFORMADO. Foi aplicada de forma desigual: 5 estudos com controle sem LLM e acesso do grupo experimental não declarado ficaram "Sim" (15, 28, 29, 52, 61), e 6 na mesma situação ficaram NÃO INFORMADO (01, 26, 27, 34, 45, 54). Esses números podem mudar se a regra for uniformizada.
- **A codificação de forma, direção e mitigação é minha (um codificador).** Ela foi feita sobre `valor` + `obs`, sem os PDFs. A separação entre mitigação implementada e "descrição do desenho" é interpretativa. As listas estão no script e no CSV para conferência.
- **Contagem de votos.** As tabelas C1, C2 e C4 contam direções e não pesam amostra, desenho ou tamanho de efeito. Os "negativos" incluem estudos correlacionais (25, 38) e um quase-experimento (61). Os "positivos" B1 incluem estudos de ferramenta avaliados pelos próprios autores.
- **Viés de relato.** Estudos de ferramenta própria (17, 22, 24, 41, 55, 56, 66) tendem a reportar resultados favoráveis. A medida sem LLM é rara justamente onde o interesse em mostrar ganho é maior.
- **Heterogeneidade.** As "provas sem IA" vão de quiz de 8 itens (58) a exame de disciplina (25, 59). Os grupos e níveis são muito diferentes.

## Sugestões para o relatório

1. **Funil de evidência (gráfico de barras horizontais em degraus).** 64 artigos → 54 mencionam dependência → 12 a analisam; em paralelo, 64 → 29 com medida "sem LLM" → 12 com prova sem LLM para quem a usou → 0 com retenção. Fonte: tabelas 1, 2 e 3. É o gráfico que resume a QP7.
2. **Barras empilhadas 100% de forma da medida × direção (C1).** Eixo y: formas A, B1 e B2 (omitir C e D ou pôr em nota); eixo x: proporção; cores: positivo, misto, sem diferença, negativo. Mostra o contraste A × B1.
3. **Quadro dos 12 `[analisada]`:** artigo | método (1a) | achado (1b) | tem prova sem IA? | conhecimento prévio? Dados em `QP7-codificacao.csv` (campos "Dependência investigada (método/achado)").
4. **Quadro das mitigações (tabela 4)**, separando "de desenho" de "de regra/formação", com a coluna "testada sem LLM?" (C4).
5. **Ligações com as outras QPs:**
   - **QP3:** os 42 `[citada]` alimentam a dependência como *limitação percebida*. A QP7 mostra quão pouco disso foi verificado.
   - **QP4:** C1 e C2 dão o recorte "natureza da medida" que a QP4 deve usar. Os positivos da QP4 caem quando a LLM é retirada.
   - **QP5:** o `Grau de restrição` é a base das mitigações. Os casos de vazamento (29, 31, 51, 66) mostram que "restrito" não quer dizer "não entrega código".
   - **QP6:** "avaliação sem IA / defesa oral" (02, 21, 25, 38, 39, 59) é a mudança de avaliação que torna possível a medida da forma A.
   - **QP8:** C3. O conhecimento prévio é o moderador mais consistente da dependência (05, 29, 35, 38, 59), com as exceções 41 e 48.

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 04 | Desempenho medido sem LLM | O valor é "Sim" (revisão mudou de "Não"), mas a `obs` ainda diz "marcado Não por precaução". As notas da Tabela I são das tarefas com o assistente ativo. Valor e obs se contradizem. |
| 01, 26, 27, 34, 45, 54 × 15, 28, 29, 52, 61 | Desempenho medido sem LLM | Mesma situação (controle sem LLM, acesso do experimental no pós-teste não declarado) com estados diferentes: NI no primeiro grupo e Sim no segundo. A `obs` de 54 diz "Conta pela regra do 'grupo de controle sem LLM com a mesma avaliação'" e o estado é NI. |
| 55 | Desempenho medido sem LLM | O resumo descreve o controle como sem IA; a Tabela 2 o rotula "ChatGPT - Freeform". Não se sabe se o controle é sem LLM ou com LLM livre. |
| 38 | Desempenho medido sem LLM | As avaliações "sem IA" ocorrem antes dos trabalhos de cada módulo e são tratadas pelos autores como proficiência prévia. Marcar "Sim" com direção negativa sugere efeito do uso, quando é seleção. |
| 12 | Desempenho medido sem LLM | "Sem ajuda externa" foi lido como "sem LLM", mas a `obs` diz que as tarefas podem ter sido feitas com ChatGPT. Só o pós-teste parece seguro. |
| 08 | Retenção | NÃO INFORMADO porque os autores falam em retenção sem intervalo. Casos iguais (05, 27, 39, 41) ficaram "Não". Uniformizar. |
| 41 | Retenção | Os autores chamam o ganho de "delayed/durable" num pós-teste da mesma sessão (~40 min). O campo está correto ("Não"), mas a afirmação dos autores merece nota no relatório. |
| 46, 49 × 63 | Dependência investigada | Percepção de dependência em questionário = `[citada]` (46, 49); tema de entrevista = `[analisada]` (63). Critério a confirmar. |
| 06, 50, 57 | Dependência investigada | Ficaram `[citada]`, mas há análise de prompts ou padrões de uso que toca o tema (06: queda nas tarefas avançadas e prompts; 50: códigos "Low cognitive process"; 57: padrão "gerar sem rastrear", 2 alunos, ambos reprovados). Fronteira discutível. |
| 62 | Matriz de viabilidade × extração | QP7 = R na matriz, mas a dependência é só `[citada]`. O R vem do pós-teste sem LLM; conferir se o critério da matriz é o mesmo nos outros R. |
| 34 | Avaliação × resultados | Há medida sem LLM planejada para o controle, mas os resultados de desempenho "ainda não foram analisados". Não deveria contar como medida existente. |
