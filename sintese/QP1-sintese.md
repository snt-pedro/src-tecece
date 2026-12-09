# QP1 — Quais LLMs são utilizadas como ferramentas de apoio ao ensino de programação?

Fonte: 64 JSONs de extração (N = 64; artigos 10, 11 e 30 fora). Contagens refeitas por
`sintese/scripts/QP1.py`; codificação artigo a artigo em `sintese/QP1-codificacao.csv`.

## Resposta curta

Os modelos da OpenAI dominam: aparecem em 46 de 64 estudos (71,9%), e 39 (60,9%) usam só OpenAI. Na maioria das vezes o artigo diz apenas "ChatGPT", sem versão (24 estudos). As alternativas são raras: Copilot em 6 (9,4%), Google (Gemini, Gemma, Bard) em 5 (7,8%), modelos chineses em 4 (6,2%, todos de 2026), Llama em 1 e modelo próprio em 1. Dez estudos (15,6%) não dizem qual LLM foi usada na intervenção (em 9 nem a ferramenta é nomeada), e só 26 (40,6%) dão alguma versão; apenas 1 (1,6%) informa um snapshot datado (56). A LLM chega ao aluno por dois caminhos de peso parecido: interface pronta, como o ChatGPT na web (35 estudos, 54,7%), ou ferramenta construída pelos autores sobre uma API (25, 39,1%). Quase todo uso "restrito" está no segundo caminho.

## Cobertura

**Matriz de viabilidade (QP1):** R = 46, P = 8, N = 10.

- P (02, 03, 05, 07, 18, 19, 20, 45): em 7 deles a ferramenta é nomeada sem versão; o 02 não nomeia nada.
- N (01, 08, 23, 25, 37, 46, 49, 55, 57, 63).

**O que a extração mostra (após a revisão humana):**

| Campo | OK | NÃO INFORMADO | NÃO SE APLICA |
|---|---:|---:|---:|
| LLM utilizada | 55 (85,9%) | 9 (14,1%): 01, 02, 08, 25, 37, 46, 49, 57, 63 | 0 |
| Versão ou variante | 26 (40,6%) | 38 (59,4%) | 0 |
| Grau de restrição (apoio) | 54 | 9: 08, 09, 13, 37, 39, 49, 57, 64, 67 | 1 (42) |
| Tarefa pedagógica (apoio) | 62 | 2: 08, 09 | 0 |

A matriz e a extração quase coincidem. Há três diferenças: 23 e 55 estão como N na matriz, mas a extração registra "modelo próprio" (23) e ChatGPT no grupo controle (55). Em 55, o modelo da ferramenta principal continua não informado. O 02 está como P, mas a extração o deixou como NÃO INFORMADO. Na prática, **55 estudos (85,9%) nomeiam pelo menos uma LLM**. Doze valores do campo `LLM utilizada` passaram por revisão humana. Sete deles viraram NÃO INFORMADO pela regra "ferramenta citada só como exemplo" (categorias.md, categoria "Ferramenta ou versão não identificada": 24 itens, 13 viraram NÃO INFORMADO).

## Resultados

### Família de LLM

| Família | n | % de N | Artigos |
|---|---:|---:|---|
| OpenAI (ChatGPT, GPT-3.5, GPT-4, GPT-4o, GPT-5...) | 46 | 71,9 | 05, 06, 07, 09, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28, 29, 31, 32, 33, 34, 35, 38, 39, 42, 43, 45, 47, 48, 51, 52, 53, 54, 55, 56, 58, 59, 60, 61, 62, 64, 66, 67 |
| GitHub/Microsoft Copilot | 6 | 9,4 | 22, 44, 53, 60, 64, 65 |
| Google (Gemini, Gemma, Bard) | 5 | 7,8 | 40, 41, 42, 60, 64 |
| Chineses (Doubao, Qwen, DeepSeek, Ernie, ChatGLM) | 4 | 6,2 | 03, 36, 39, 50 |
| Meta (Llama) | 1 | 1,6 | 04 |
| Modelo próprio | 1 | 1,6 | 23 |
| Outro (Codeium; "outros" sem detalhe) | 2 | 3,1 | 39, 64 |
| NÃO INFORMADO | 10 | 15,6 | 01, 02, 08, 25, 37, 46, 49, 57, 63 (nada nomeado); 55 (modelo da ferramenta principal) |
| **Soma** | **75** | | Passa de 64 porque 6 artigos têm mais de uma família |

O corpus é, na prática, um corpus sobre ChatGPT/GPT. Se o Copilot entrar na conta, já que ele roda sobre modelos da OpenAI, 48 estudos (75%) usam tecnologia da OpenAI. Nenhum estudo usa modelos da Anthropic (Claude). O único modelo aberto rodando localmente é o Llama 3 8B (04). O Gemma 3 27B (41) é aberto e foi servido via Ollama.

Os modelos chineses só aparecem em estudos feitos na China e todos são de 2026 (03, 36, 39, 50). Uma leitura possível é que a escolha da LLM acompanha o país mais do que uma decisão pedagógica. Isso fica como hipótese: o país não é campo desta QP.

O "modelo próprio" (23) é um sistema descrito como Transformer de compreensão de código mais um "modelo de linguagem pré-treinado", sem nome. O artigo não deixa claro se há uma LLM de fato.

### Modelos citados

| Modelo (como aparece) | n | Artigos |
|---|---:|---|
| "ChatGPT" sem versão | 27 | 05, 06, 07, 09, 13, 14, 18, 19, 20, 22, 24, 27, 29, 32, 33, 34, 38, 39, 45, 54, 55, 58, 59, 61, 64, 66, 67 |
| GPT-3.5 / gpt-3.5-turbo | 10 | 12, 16, 21, 26, 35, 47, 51, 56, 60, 66 |
| GPT-4 / ChatGPT-4 | 8 | 15, 17, 31, 43, 52, 53, 56, 66 |
| GPT-4o / "ChatGPT 4.0 Mini" | 4 | 22, 24, 28, 48 |
| GPT-5 / GPT-5-mini | 2 | 42, 58 |
| Copilot (GitHub 2, Microsoft 2, sem especificar 2) | 6 | 64, 65 / 44, 53 / 22, 60 |
| Gemini (2.5 Flash, 2.5 Pro, sem versão) | 3 | 40, 42, 64 |
| Doubao | 2 | 03, 39 |
| Qwen (qwen-plus; sem versão) | 2 | 36, 39 |
| GPT-4.1; Gemma 3 27B; Llama 3 8B; Bard; DeepSeek; Ernie; ChatGLM; Codeium; GPT fine-tuned sem versão | 1 cada | 42; 41; 04; 60; 39; 39; 50; 64; 62 |

A linha "ChatGPT sem versão" conta 27 porque inclui 3 estudos (22, 24, 58) em que o ChatGPT aparece só como baseline ao lado de um modelo identificado. Em 24 estudos o ChatGPT sem versão é a única identificação da OpenAI.

Os modelos acompanham o calendário de lançamentos. O GPT-3.5 domina em 2023–2024 (12, 21, 47, 51). O GPT-4o aparece a partir de 2025 (22, 24, 28) e o GPT-5 em 2026 (42, 58). Como o ciclo de publicação é lento, muitos estudos de 2025–2026 ainda testam GPT-3.5 (16, 26, 35, 56, 66).

### Versão ou variante

| Nível de identificação (melhor nível do artigo) | n | % de N | Artigos |
|---|---:|---:|---|
| A. Snapshot datado (ex.: gpt-4-0613) | 1 | 1,6 | 56 |
| B. Identificador de modelo sem data (gpt-4o, gpt-3.5-turbo, gemini-2.5-flash, Llama 3 8B, qwen-plus...) | 12 | 18,8 | 04, 22, 24, 26, 35, 36, 40, 41, 42, 48, 58, 66 |
| C. Só geração ou produto (GPT-4, GPT-3.5, "ChatGPT 3.5 gratuito") | 13 | 20,3 | 12, 15, 16, 17, 21, 28, 31, 43, 47, 51, 52, 53, 60 |
| D. Ferramenta nomeada, sem versão ("ChatGPT", "Copilot", "Doubao") | 29 | 45,3 | 03, 05, 06, 07, 09, 13, 14, 18, 19, 20, 23, 27, 29, 32, 33, 34, 38, 39, 44, 45, 50, 54, 55, 59, 61, 62, 64, 65, 67 |
| E. Nem a ferramenta é nomeada | 9 | 14,1 | 01, 02, 08, 25, 37, 46, 49, 57, 63 |

**26 estudos (40,6%) informam alguma versão (A+B+C) e 38 (59,4%) não informam (D+E).** O número bate com o campo `Versão ou variante` (26 OK). Mesmo entre os 26, a versão costuma ser fraca. "GPT-4" ou "ChatGPT 3.5" (nível C) não fixam o modelo, que a OpenAI atualiza sem mudar o nome. Só 56 permite saber exatamente qual modelo respondeu. Seis estudos dão versão para uma ferramenta e não para outra do mesmo estudo, quase sempre o ChatGPT usado como baseline (22, 24, 53, 58, 60, 66).

Há casos que mostram o problema na prática. Em 21, os autores recomendaram o GPT-3.5, mas admitem que alguns alunos podem ter usado o GPT-4. Em 14, os autores dizem que não foi possível saber se os alunos usaram a versão gratuita ou a paga. Em 18 e 54, o artigo informa temperatura e *frequency penalty*, mas não informa o modelo. Os parâmetros ficam sem utilidade sem o nome do modelo.

Dos 10 estudos com mais de uma LLM nomeada, 3 informam versão só para o modelo próprio e deixam o baseline sem versão (22, 24, 58). **Interpretação:** sem versão, um resultado com "ChatGPT" de 2023 e outro de 2026 parecem comparáveis, mas podem vir de modelos bem diferentes. Isso enfraquece qualquer síntese de resultados (QP4) que junte esses estudos.

### Modo de acesso

| Modo | n | % de N | Artigos |
|---|---:|---:|---|
| Interface pronta indicada pelo estudo (ChatGPT web, Copilot na IDE etc.) | 26 | 40,6 | 05, 06, 07, 12, 13, 14, 15, 16, 20, 21, 27, 33, 34, 35, 44, 47, 50, 53, 55, 58, 59, 60, 61, 65, 66, 67 |
| Interface pronta escolhida pelo aluno (uso espontâneo, levantado por survey/log) | 10 | 15,6 | 09, 22, 24, 25, 38, 39, 49, 57, 60, 64 |
| Ferramenta dos autores com LLM via API ou modelo local, usada pelo aluno | 25 | 39,1 | 01, 03, 04, 17, 18, 22, 23, 24, 26, 28, 31, 36, 40, 41, 43, 46, 48, 51, 52, 54, 55, 56, 58, 62, 66 |
| Bastidores: professor/equipe usa a LLM para gerar material ou feedback; o aluno não interage com ela | 7 | 10,9 | 09, 19, 29, 32, 42, 45, 49 |
| Não dá para saber | 4 | 6,2 | 02, 08, 37, 63 |
| **Soma** | **72** | | Passa de 64 porque 8 estudos têm duas condições (ex.: ferramenta + baseline com ChatGPT) |

Somando as duas formas de interface pronta, 35 estudos (54,7%; o 60 entra nas duas) usam a LLM como produto comercial, sem configuração. Outros 25 (39,1%) embutem a LLM numa ferramenta própria: tutores, sistemas de feedback, geradores de dicas e de questões. Os 7 casos de bastidores são um grupo à parte. Neles a LLM produz dicas (29), feedback (19, 45), questões de prova (32), conteúdo de curso (42) ou código com erros para prova (49), e o aluno recebe só o produto, revisado pelo professor.

A identificação da versão depende do modo de acesso. Entre as 25 ferramentas próprias, 11 informam identificador de modelo ou snapshot (A+B). Nos 35 estudos com interface pronta são só 5 (B), e 20 ficam no "ChatGPT" sem versão (D). Quem chama a API precisa escolher um modelo e tende a registrá-lo. Quem manda o aluno "usar o ChatGPT" raramente sabe qual modelo estava por trás.

## Cruzamentos

### Família × ano de publicação (artigos)

| Família | 2023 | 2024 | 2025 | 2026 | Sem ano | Total |
|---|---:|---:|---:|---:|---:|---:|
| OpenAI | 2 | 11 | 16 | 15 | 2 | 46 |
| Copilot | 0 | 2 | 2 | 1 | 1 | 6 |
| Google | 0 | 1 | 0 | 3 | 1 | 5 |
| Chinês | 0 | 0 | 0 | 4 | 0 | 4 |
| Meta | 0 | 0 | 0 | 1 | 0 | 1 |
| Próprio | 0 | 0 | 1 | 0 | 0 | 1 |
| Outro | 0 | 0 | 0 | 1 | 1 | 2 |
| NÃO INFORMADO | 0 | 2 | 5 | 3 | 0 | 10 |
| **Artigos no ano** | 2 | 14 | 23 | 23 | 2 | 64 |

Até 2025 o corpus é quase só OpenAI: 29 de 39 artigos de 2023–2025. A diversificação aparece em 2026: 4 chineses, 3 Google e 1 Llama. Mesmo em 2026, a OpenAI está em 15 de 23 artigos. O NÃO INFORMADO não diminui com o tempo (2 → 5 → 3).

### Nível de versão × ano

| Nível | 2023 | 2024 | 2025 | 2026 | Sem ano |
|---|---:|---:|---:|---:|---:|
| A (snapshot) | 0 | 0 | 1 | 0 | 0 |
| B (identificador) | 0 | 0 | 4 | 8 | 0 |
| C (geração) | 2 | 4 | 3 | 4 | 0 |
| D (só ferramenta) | 0 | 8 | 10 | 9 | 2 |
| E (nada) | 0 | 2 | 5 | 2 | 0 |

O nível B só aparece a partir de 2025 e cresce em 2026, junto com as ferramentas próprias (2 → 11 → 11 de 2024 a 2026). Mesmo assim, em 2026, 11 de 23 artigos (D+E) seguem sem versão.

### Modo de acesso × grau de restrição (por condição experimental; artigos)

| Modo | livre | orientado | restrito | NÃO INFORMADO | NÃO SE APLICA |
|---|---|---|---|---|---|
| Interface pronta, indicada | 11 (05, 06, 07, 14, 16, 21, 27, 35, 55, 58, 59) | 16 (05, 07, 12, 14, 15, 20, 27, 33, 34, 44, 47, 50, 53, 60, 61, 65) | **0** | 3 (13, 66, 67) | 0 |
| Interface pronta, escolha do aluno | 2 (22, 24) | 3 (25, 38, 60) | **0** | 5 (09, 39, 49, 57, 64) | 0 |
| Ferramenta dos autores | **0** | 1 (46, grupo A) | **25** (01, 03, 04, 17, 18, 22, 23, 24, 26, 28, 31, 36, 40, 41, 43, 46, 48, 51, 52, 54, 55, 56, 58, 62, 66) | 0 | 0 |
| Bastidores | 0 | 0 | 4 (19, 29, 32, 45) | 2 (09, 49) | 1 (42) |
| Não dá para saber | 0 | 2 (02, 63) | 0 | 2 (08, 37) | 0 |

Os estudos com duas condições aparecem em mais de uma célula, como 05, 07, 14 e 27 (livre × orientado) e 22, 24, 55 e 58 (ferramenta restrita × ChatGPT livre).

**Leitura.** É o cruzamento mais nítido da QP1. **Nenhum estudo restringe uma interface pronta.** Toda condição restrita com o aluno usando a LLM passa por uma ferramenta construída pelos autores. Com interface pronta, o máximo é "orientado": treino de prompts, roteiro, regras de conduta (07, 27, 33, 44, 47, 50). O cumprimento dessas regras fica por conta do aluno, e há relatos de que elas foram quebradas (50: cópia de código; 61: "gave me direct answers").

A escolha da LLM e a escolha do grau de controle pedagógico andam juntas. Uma leitura possível é que "qual LLM" importa menos, para o ensino, do que "por qual camada ela passa". Isso liga a QP1 à QP5 e à QP7.

O bloco "restrito" também não é homogêneo. Várias ferramentas restritas ainda entregam código em algum momento: 29 (a 3ª dica é a solução completa), 51 (pedido "fix" devolve código corrigido), 26 (ChatGPT às vezes dava a solução), 31 (feedback inclui código corrigido) e 22 ("Reveal Code" após duas falhas).

### Estudos com mais de uma LLM

| Artigo | Modelos | Famílias | Por que mais de uma |
|---|---|---:|---|
| 22 | GPT-4o (DBox); ChatGPT, Copilot (baseline) | 2 | ferramenta + baseline comercial |
| 24 | GPT-4o (DevCoach); ChatGPT (baseline) | 1 | ferramenta + baseline comercial |
| 55 | modelo NI (GAIDCS); ChatGPT (controle) | 1 | ferramenta + baseline comercial |
| 58 | gpt-5-mini (roteador), gpt-5 (explicação); ChatGPT (baseline) | 1 | ferramenta + baseline; funções diferentes |
| 66 | GPT-3.5 Turbo fine-tuned, GPT-4; ChatGPT (controle) | 1 | ferramenta + baseline; funções diferentes |
| 56 | gpt-4-0613; GPT-3.5-turbo fine-tuned | 1 | funções diferentes no sistema |
| 42 | GPT-4.1, GPT-5, Gemini-2.5-Pro | 2 | geração de conteúdo (não diz qual gerou o quê) |
| 53 | ChatGPT-4; Microsoft Copilot | 2 | duas ferramentas comerciais lado a lado |
| 39 | DeepSeek, ChatGPT, Ernie, Qwen, Doubao, outros | 3 | escolha dos alunos (levantamento) |
| 60 | ChatGPT 3.5 gratuito; Copilot; Bard | 3 | escolha dos alunos (levantamento) |
| 64 | ChatGPT, GitHub Copilot, Gemini, Codeium | 4 | escolha dos alunos (levantamento) |

Na contagem do script, 10 estudos nomeiam mais de uma LLM (15,6%). O 55 entra na tabela por ter duas condições, mas só uma LLM nomeada. Seis estudos (9,4%) misturam famílias (22, 39, 42, 53, 60, 64). **Nenhum compara duas LLMs como variável experimental de aprendizagem.** Quando há duas, a comparação é ferramenta pedagógica × ChatGPT livre (o que se testa é a camada pedagógica, não o modelo), ou a divisão de funções dentro do sistema. Nos levantamentos, a variedade vem da escolha dos alunos. Em 53, as duas ferramentas são apresentadas lado a lado, sem desenho que as compare. O 66 comparou Llama, MiniGPT, GPT-3.5 Turbo e GPT-4 só para escolher o modelo do sistema.

Nos levantamentos de uso espontâneo, o ChatGPT lidera, mas não sozinho. Em 64 os alunos relatam ChatGPT 76%, Copilot 14%, Gemini 9%, Codeium 1%. Em 39, num contexto chinês, ChatGPT e DeepSeek ficam próximos (cerca de 43% e 40%) e Doubao tem cerca de 29%.

## Achados principais

1. **O corpus é dominado pela OpenAI.** Modelos da OpenAI estão em 46 de 64 estudos (71,9%), 39 (60,9%) usam só OpenAI e, com o Copilot, chega-se a 48 (75%) (ver lista na tabela de famílias). Google (5), Meta (1), chineses (4) e modelo próprio (1) são exceções.
2. **A versão quase nunca é reprodutível.** 38 de 64 (59,4%) não informam versão. Dos 26 que informam, 13 dão só a geração ("GPT-4", "GPT-3.5"), e apenas 1 dá snapshot datado (56). "ChatGPT" sem versão é a identificação mais comum: 24 estudos, 37,5% (05, 06, 07, 09, 13, 14, 18, 19, 20, 27, 29, 32, 33, 34, 38, 39, 45, 54, 55, 59, 61, 62, 64, 67).
3. **Dez estudos (15,6%) não dizem qual LLM foi usada na intervenção.** Em nove nada é nomeado (01, 02, 08, 25, 37, 46, 49, 57, 63). Em 55 o modelo da ferramenta é dado só como exemplo ("e.g., GPT-4"). Três dos nove são quase-experimentos com medida de resultado (01, 37, 63).
4. **Restrição pedagógica só existe dentro de ferramenta própria.** Todas as 25 ferramentas dos autores têm condição restrita (46 também tem um grupo orientado). Nenhuma das 40 condições com interface pronta é restrita: 13 são livres, 19 orientadas e 8 sem informação (ver cruzamento modo × grau).
5. **Os dois caminhos de acesso têm peso parecido.** Interface pronta aparece em 35 estudos (54,7%) e ferramenta própria via API em 25 (39,1%). As ferramentas próprias cresceram de 2 (2024) para 11 (2025) e 11 (2026) e identificam melhor o modelo: 11/25 com identificador ou snapshot, contra 5/35 nas interfaces prontas.
6. **Nenhum estudo compara LLMs entre si como fator de aprendizagem.** Dos 10 com mais de uma LLM, 5 comparam ferramenta pedagógica × ChatGPT livre (22, 24, 55, 58, 66), 3 dividem funções no sistema (42, 56, 58, 66), 3 refletem a escolha dos alunos (39, 60, 64) e 1 apresenta dois produtos lado a lado, sem desenho comparativo (53).
7. **A diversificação é recente e regional.** Todos os modelos chineses (03, 36, 39, 50) e 3 dos 5 estudos com Google (40, 41, 42) são de 2026. Antes disso, 29 de 39 estudos de 2023–2025 usam OpenAI.

## Casos que destoam

- **56: único snapshot datado** (gpt-4-0613), além de descrever o fine-tuning do GPT-3.5-turbo (98 exemplos de Scratch). É o padrão de relato que os demais não seguem.
- **04 e 41: modelos abertos.** 04 roda Llama 3 8B localmente; 41 usa Gemma 3 27B via Ollama, com o arquivo de configuração (temperatura 0,5). São os únicos casos replicáveis sem depender de um serviço comercial que muda.
- **42: a LLM nunca chega ao aluno.** GPT-4.1, GPT-5 e Gemini-2.5-Pro só geram o conteúdo do curso, com revisão humana. O grau de restrição é NÃO SE APLICA. Junto com 19, 29, 32 e 45, mostra um uso "de professor" que muda o sentido de "LLM como ferramenta de apoio".
- **52: LLM como aluno.** O GPT-4 faz o papel de agente ensinável e o estudante ensina. É o único estudo em que a LLM ocupa esse papel.
- **14 e 21: a versão escapou ao controle dos próprios autores.** Em 14 não se sabe se os alunos usaram a versão gratuita ou a paga. Em 21 os autores recomendaram o GPT-3.5, mas reconhecem que alguns alunos podem ter usado o GPT-4.
- **55: contradição interna sobre o controle.** O resumo diz "recursos tradicionais"; a Tabela 2 diz "ChatGPT – Freeform". O modelo da ferramenta é só "e.g., GPT-4".
- **Ferramentas "restritas" que entregam código** (22, 26, 29, 31, 51): o rótulo de grau não garante que a LLM não dá a resposta. Isso importa para a QP5 e a QP7.

## Lacunas

- **Versão e data de uso.** 59,4% sem versão, 1 snapshot em 64. Nenhum estudo registra *quando* os alunos usaram a ferramenta, e isso decide qual modelo estava por trás de "ChatGPT".
- **Parâmetros e prompt de sistema.** Só 5 estudos informam temperatura ou parâmetros (18, 22, 40, 41, 54), e dois deles não dizem o modelo (18, 54). O prompt de sistema aparece em alguns casos (ex.: 41 no texto; 52 em material suplementar não incluído no PDF), mas não foi um campo da extração.
- **Plano gratuito × pago.** Poucos dizem se os alunos usaram a versão gratuita ou a paga (16, 60 dizem "gratuita"; 14 não soube). Isso define o modelo e cria desigualdade entre alunos.
- **Comparação entre modelos.** Nenhum estudo testa se a escolha da LLM muda a aprendizagem. Não há evidência no corpus para dizer que um modelo serve melhor ao ensino que outro.
- **Modelos abertos e locais.** Só 2 estudos (04, 41). Isso limita o que o corpus diz sobre custo, privacidade e uso em escolas sem acesso a serviços pagos.
- **Uso espontâneo sem inventário.** Nos estudos em que o aluno escolhe a ferramenta, 4 de 10 não dizem quais foram usadas (25, 49, 57 nomeiam nada; 09 só ChatGPT, sem distribuição).
- **Nenhum estudo brasileiro usa modelo diferente de OpenAI/Copilot** (65 usa GitHub Copilot). Isso é observação lateral; o país pertence à QP2.

## Ameaças e cautelas

- **Regra "citada só como exemplo".** Pela regra de categorias.md ("Ferramenta ou versão não nomeada, ou citada só como exemplo: NÃO INFORMADO"), 7 valores de `LLM utilizada` e várias versões viraram NÃO INFORMADO na revisão: 01, 02, 08, 25, 37, 46, 49, 57 e 63 na ferramenta; 32, 33 e 38 na versão, que antes tinham "text-davinci-004" ou "GPT-3.5" tirados de trechos ilustrativos ou do referencial. Sem essa regra, OpenAI e o nível C seriam um pouco maiores. A regra é conservadora e foi mantida.
- **Codificação feita por uma pessoa.** Família, nível de versão e, sobretudo, modo de acesso foram atribuídos por quem fez esta síntese, a partir dos campos `LLM utilizada`, `Versão`, `Grau de restrição`, `Tarefa` e dos `obs`. Os casos de modo de acesso menos claros são 01 (ferramenta inferida pelo "guiamento hierárquico", sem LLM nomeada), 48 (questões geradas pelo sistema, aluno não conversa com a LLM, contado como ferramenta) e 52 (não diz se é API ou interface). Ver "Pontos a conferir".
- **Contagem por artigo, não por condição.** Família e versão são contadas uma vez por artigo. Um estudo com GPT-4o na ferramenta e ChatGPT sem versão no baseline conta no nível B. O cruzamento modo × grau é por condição, e por isso a soma passa do número de artigos.
- **"ChatGPT" agrupa coisas diferentes.** Interface web gratuita, paga e API foram todas para OpenAI. Sem versão, não dá para separar.
- **Copilot como família.** GitHub Copilot (IDE) e Microsoft Copilot (chat) são produtos diferentes, ambos sobre modelos da OpenAI. Foram juntados por pedido do protocolo. O 53 mistura os dois na descrição.
- **Viés de corpus.** As bases e a string de busca podem favorecer termos como "ChatGPT", o que tende a inflar a presença da OpenAI. O domínio da OpenAI é um dado do corpus, não do mundo.
- **Ano.** 09 e 64 estão sem ano (regra "Identificação"). Ficam fora dos cruzamentos por ano, na coluna "sem ano".

## Sugestões para o relatório

- **Tabela 1 (texto principal):** família × n × % × artigos (a primeira tabela de Resultados), com nota sobre a soma maior que 64.
- **Gráfico 1:** barras empilhadas, eixo x = ano (2023, 2024, 2025, 2026), eixo y = nº de artigos, cores = família (OpenAI, Copilot, Google, Chinês, Meta/Próprio/Outro, NÃO INFORMADO). Fonte: tabela família × ano. Mostra o domínio OpenAI e a diversificação em 2026.
- **Gráfico 2:** barra horizontal única 100% (ou funil) com os níveis A–E de versão. Fonte: tabela de níveis. É a figura que sustenta a discussão de reprodutibilidade.
- **Quadro 1:** modo de acesso × grau de restrição, a matriz de cruzamento. Pode virar um mapa de calor 5 × 3 (sem as colunas NI/NSA) ou ficar como quadro. Ponte direta para a QP5 (o que restou ao aluno) e a QP7 (mitigação implementada).
- **Quadro 2 (anexo ou texto):** estudos com mais de uma LLM e o motivo.
- **Onde conversa com outras QPs:**
  - **QP4:** a falta de versão impede atribuir resultados a um modelo. Sugere-se cruzar direção do resultado × modo de acesso (ferramenta restrita × interface livre). Por exemplo, os pares 22, 24, 55, 58 e 66 comparam a camada pedagógica, não o modelo.
  - **QP5/QP7:** o grau "restrito" só existe em ferramenta própria. As ferramentas restritas que mesmo assim entregam código (22, 26, 29, 31, 51) devem ser lidas com cuidado na QP7.
  - **QP2:** os usos de bastidores (19, 29, 32, 42, 45, 49) são tarefas do professor (gerar exercício, feedback, prova) e entram em QP2 como "apoio ao docente".
  - **QP3:** as limitações [LLM] (erros, respostas prontas) dependem do modelo, mas raramente se sabe qual era.
- **Recomendação para a seção de discussão:** propor um mínimo de relato para estudos futuros (modelo e snapshot, data de uso, plano gratuito/pago, modo de acesso, parâmetros, prompt de sistema). O corpus mostra que hoje esse mínimo quase nunca é cumprido.

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 28 | Versão ou variante | "ChatGPT 4.0 Mini" não é nome oficial. Provavelmente gpt-4o-mini, mas o artigo não confirma. Contado como nível C. |
| 53 | LLM utilizada | Diz "Microsoft Copilot", mas descreve o Copilot como "desenvolvido pelo GitHub em parceria com a OpenAI". Mistura dois produtos. |
| 55 | LLM utilizada | Resumo e Tabela 2 divergem sobre o grupo controle (recursos tradicionais × ChatGPT livre); o modelo do GAIDCS é dado como "e.g., GPT-4". Na matriz de viabilidade está N, mas a extração nomeia o ChatGPT. |
| 23 | LLM utilizada / matriz | Extração: "modelo próprio" (Transformer + modelo pré-treinado, sem nome); matriz: N. Não está claro se há LLM. |
| 02 | matriz × extração | Matriz: P; extração: NÃO INFORMADO. A própria checagem da matriz indica que, pela regra, deveria ser N. |
| 18 e 54 | Versão ou variante | Os dois descrevem sistema muito parecido (relatório reflexivo gerado pelo ChatGPT a partir dos erros registrados), com parâmetros diferentes (temp 0,5/penalty 1,0 × 0,7/0,5). Vale checar se são o mesmo grupo e sistema (possível publicação sobreposta). |
| 66 | Versão ou variante | Não fica claro se o GPT-4 foi usado em produção ou só no teste de seleção (Tabela 1). Os modelos do grupo controle são "ChatGPT ou Basic Programming Assistant", e o grau desse grupo não é descrito. |
| 01 | LLM utilizada / modo | Fig. 1 mostra logos de LLMs, mas o texto não nomeia nenhuma. O modo "ferramenta dos autores" foi inferido do grau "restrito" (orientação hierárquica). |
| 52 | modo de acesso | ChatGPT gpt-4 "configurado por prompt para agir como aluno"; não diz se via API ou interface. Contado como ferramenta. |
| 48 | modo de acesso | O aluno não conversa com a LLM (questões geradas pelo sistema GBPLS). Contado como ferramenta, mas fica perto de "bastidores". |
| 09, 64 | Ano | NÃO INFORMADO, o que os tira dos cruzamentos por ano. |
| 21 | Versão ou variante | Registrado "GPT-3.5", mas os autores admitem que alguns alunos podem ter usado GPT-4. |
