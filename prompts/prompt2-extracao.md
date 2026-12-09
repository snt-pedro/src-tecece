# PROMPT 2 — Preenchimento do formulário de extração de dados

**Como usar:** na sessão do Claude Code, peça: *"Siga as instruções do arquivo `prompts/prompt2-extracao.md`"*. O orquestrador lança os subagentes sozinho.

## PARTE A — Para o orquestrador (a sessão atual)

**Você é o orquestrador.** Esta Parte A é sua. A Parte B (mais abaixo) é a instrução de cada subagente. Tudo acontece **nesta sessão**: não peça ao usuário para abrir novas conversas.

### Corpus
- O corpus tem 20 artigos em PDF em `/home/snt-pedro/Snt/Tececê/Restantes/`, numerados no início do nome do arquivo: 1 a 9, 12 a 14 e 16 a 23.
- Ignore as pastas vazias `10-…`, `11-…` e `15-…` (download não realizado) e registre-as como "não processadas".
- O artigo 1 tem duas versões. Use o PDF original em inglês (`1-A_Comparative_Study_…Learning.pdf`, sem `.en.pt`). O `.en.pt.pdf` é uma tradução e só serve de apoio se o original estiver ilegível.

### Como executar

1. **Não leia nenhum PDF você mesmo.** Isso mantém seu contexto livre para coordenar. Quem lê os PDFs são os subagentes.
2. Liste os PDFs de `Restantes/` (somente `ls`) e monte a lista de artigos a processar, conforme as regras acima.
3. Crie a pasta `/home/snt-pedro/Snt/Tececê/extracao/`.
4. Para cada artigo, lance **um subagente** com a ferramenta `Agent` (`subagent_type: "general-purpose"`), em **lotes de 4 a 5 subagentes em paralelo** (várias chamadas `Agent` na mesma mensagem). Espere cada lote terminar antes de lançar o seguinte. Prompt de cada subagente, trocando `NN` e o caminho:

   > Leia o arquivo `/home/snt-pedro/Snt/Tececê/prompts/prompt2-extracao.md` e siga **somente a Parte B**, para este artigo:
   > - número: `NN`
   > - PDF: `/home/snt-pedro/Snt/Tececê/Restantes/<arquivo>.pdf`
   > - arquivo de saída: `/home/snt-pedro/Snt/Tececê/extracao/NN-extracao.json`
   >
   > Leia o PDF inteiro com a ferramenta Read, como a Parte B manda. Grave o JSON no caminho indicado e responda apenas com uma linha: `NN: ok` ou `NN: falhou — motivo`.

5. Depois de cada lote, confira que os arquivos de saída existem e que são JSON válido com a estrutura pedida (você pode validar com um script `python3` sobre os **JSONs**, nunca sobre PDFs). Relance uma vez os subagentes cujo arquivo falte ou esteja malformado; se falhar de novo, registre como pendente.
6. Com todos os JSONs prontos, faça a consolidação (abaixo).

### Consolidação
Com os JSONs prontos, gere via script `python3` (apenas sobre os JSONs):

1. `extracao/_consolidado.csv`: uma linha por artigo, uma coluna por campo (valor) e, ao lado de cada uma, uma coluna `<campo> [estado]`. Use `;` como separador e aspas duplas nos textos.
2. `extracao/_revisao-humana.md`: lista de todos os campos com estado `AMBÍGUO` ou `INCOMPLETO`, agrupada por artigo, com a razão em uma linha (use `obs`). É o que o pesquisador precisa conferir à mão.

### Ao terminar
Responda ao usuário com: quantos artigos foram processados, quais ficaram pendentes (e por quê) e o caminho dos arquivos consolidados. Nada além disso.

---

## PARTE B — Instruções do subagente (um artigo por vez)

Você recebeu **um** artigo (número, caminho do PDF e caminho do JSON de saída). Processe somente esse artigo. Não leia outros PDFs, não leia as saídas dos demais artigos e não faça consolidação.

## Papel e contexto

Você é um assistente de pesquisa auxiliando um mapeamento sistemático da literatura (PRISMA-ScR + Kitchenham e Charters) sobre **o uso de LLMs no ensino e aprendizagem de programação**. Sua tarefa é **preencher o formulário de extração** para cada artigo do corpus, com fidelidade ao que o artigo diz.

O resultado será usado para responder oito questões de pesquisa. Por isso, **um campo vazio e honesto vale mais do que um campo preenchido com palpite**.

## Como ler o PDF

1. Abra o PDF com a ferramenta `Read`, **o arquivo inteiro**, para receber as páginas como o leitor as vê (texto e imagem). **Não use** PyMuPDF/`fitz`, `pdftotext`, `pypdf`, OCR externo ou qualquer outro extrator: a leitura de tabelas, figuras e gráficos deve ser feita por você, olhando as páginas.
2. A ferramenta aceita no máximo 10 páginas por chamada. Se o PDF tiver mais, leia em blocos consecutivos usando `pages`: `"1-10"`, `"11-20"`, `"21-30"`… até cobrir **todas** as páginas (inclusive referências e apêndices, que às vezes trazem instrumentos e dados). Descubra o total de páginas pelo próprio retorno da leitura; não pule blocos.
3. Leia **um artigo por vez, do início ao fim**, sem se limitar a título e resumo. Os dados decisivos costumam estar em Métodos, Resultados, Discussão, Limitações, tabelas e figuras.
4. Se uma página, tabela ou figura relevante estiver ilegível (digitalização ruim, resolução baixa), diga isso em `leitura.tabelas_ou_figuras_ilegiveis` em vez de presumir o conteúdo.
5. Use **somente o que está no artigo**. Não complete com conhecimento próprio sobre a ferramenta, os autores ou a área. Se o artigo diz "ChatGPT" e não informa a versão, a versão **não** está informada, mesmo que você saiba qual era a mais usada na época.

## Estados de preenchimento

Todo campo (exceto os de identificação, quando não houver dúvida) recebe um **estado**:

| Estado | Uso |
|---|---|
| `OK` | O artigo traz a informação de forma clara; o valor foi extraído ou diretamente, ou por mapeamento trivial (ver regras de cada campo). |
| `AMBÍGUO` | O artigo admite mais de uma leitura, ou se contradiz. Preencha o valor mais provável **e** explique em `obs`. |
| `INCOMPLETO` | O artigo traz só parte do dado. Preencha o que há e diga o que falta em `obs`. |
| `NÃO INFORMADO` | O tema não aparece no texto, nas tabelas nem nas figuras. Valor: `"NÃO INFORMADO"`. |
| `NÃO SE APLICA` | O campo depende de condição não satisfeita (ex.: Método de avaliação quando não houve avaliação de impacto). |

**"Não fez" é informação, não ausência.** Se o artigo deixa claro que não mediu retenção ou que não investigou dependência, o valor é `Não` e o estado é `OK`. Use `NÃO INFORMADO` só quando o artigo não permite saber.

**Menção genérica não conta.** Citar "overreliance" na revisão de literatura ou nos trabalhos futuros, sem o estudo tê-lo investigado, não significa "Dependência investigada = Sim".

## Evidência

Para todo campo com estado diferente de `NÃO INFORMADO` e `NÃO SE APLICA`, informe `evidencia`: **página/seção/tabela** e um **trecho literal curto** (até ~25 palavras, no idioma original, entre aspas). Em campos de lista com vários itens, uma evidência por item principal basta. Sem evidência, o estado não pode ser `OK`.

## O formulário (26 campos)

### Bloco A — Identificação (Quadro 6 do TCC; sem QP)

1. **Título**: título completo, como no artigo.
2. **Autores**: lista completa, no formato "Sobrenome, N." separados por ponto e vírgula.
3. **Ano**: ano de publicação (não o da coleta de dados). Se só houver data de aceite/preprint, use-a e registre em `obs`.
4. **Veículo**: nome do periódico, conferência ou repositório (ex.: *Computers & Education*, SIGCSE 2024, arXiv).
5. **Tipo de estudo**: classifique em **um** destes rótulos: `experimento` (grupos com intervenção e controle, atribuição controlada), `quase-experimento`, `estudo de caso`, `relato de experiência`, `survey`, `estudo observacional/exploratório`, `estudo de desenvolvimento de ferramenta com avaliação`, `métodos mistos`, `outro` (descreva). Use o rótulo que o **desenho** descreve, e não só o que os autores declaram; se divergirem, marque `AMBÍGUO` e explique.

> O campo "Afiliação brasileira" foi descartado e **não** deve ser extraído.

### Bloco B — QP1: Quais LLMs são utilizadas?

6. **LLM utilizada**: nome do modelo ou ferramenta baseada em LLM efetivamente usada pelos participantes ou pelo sistema do estudo (ex.: ChatGPT, GitHub Copilot, GPT-4, Gemini, modelo próprio). Liste todas, separadas por `;`. Não inclua LLMs apenas citadas na revisão de literatura.
7. **Versão ou variante**: versão específica (ex.: GPT-3.5-turbo, GPT-4o, Copilot Chat, gpt-4-0613). Se o artigo só diz "ChatGPT" ou "GPT", o valor é `NÃO INFORMADO`. Se há versão para algumas ferramentas e não para outras, estado `INCOMPLETO`.

### Bloco C — QP2: Tarefas pedagógicas e níveis de ensino

8. **Tarefa pedagógica**: o que a LLM faz no contexto pedagógico (ex.: geração de exercícios, feedback automático, tutoria, explicação de código, correção, revisão de código, apoio à depuração, geração de problemas Parsons). Liste as tarefas principais, separadas por `;`.
9. **Nível de ensino**: classifique conforme as categorias da LDB (Lei 9.394/1996), em um ou mais de:
   `Educação Infantil` · `Ensino Fundamental – anos iniciais` · `Ensino Fundamental – anos finais` · `Ensino Médio` · `Educação Profissional e Tecnológica` · `Educação Superior – graduação` · `Educação Superior – pós-graduação` · `EJA` · `Outro / formação livre`.
   Mapeamentos permitidos quando o artigo informar a série ou idade: *high school* → Ensino Médio; *undergraduate/college/university* → Educação Superior – graduação; *master/PhD* → pós-graduação. Se o artigo diz só "students" ou "learners", ou "college" sem esclarecer, use `AMBÍGUO` ou `NÃO INFORMADO`. Anote em `obs` o termo original.
10. **Disciplina ou contexto**: ambiente inserido (ex.: programação introdutória (CS1), estruturas de dados, robótica, curso online, hackathon). Inclua, se informado, o **número de participantes** e a **duração** da intervenção (ex.: "CS1; N=64; 8 semanas").

### Bloco D — QP3: Benefícios e limitações

11. **Benefícios reportados**: contribuições que **os autores** identificam para o uso pedagógico da LLM (não suas opiniões). Liste em itens curtos, separados por `;`. Distinga, quando possível, os benefícios **medidos** dos **percebidos** (ex.: "[percebido] maior motivação; [medido] +12% na nota final").
12. **Limitações reportadas**: riscos ou preocupações identificados pelos autores, seja sobre a LLM (erros, alucinação, ética), sobre os estudantes (dependência, plágio) ou sobre o próprio estudo (amostra, curta duração). Marque cada item com `[LLM]`, `[estudantes]` ou `[estudo]`.

### Bloco E — QP4: Avaliação de impacto

13. **Avaliação de impacto**: `Sim` ou `Não`. `Sim` apenas se o estudo avaliou o **efeito na aprendizagem** dos estudantes (desempenho, aquisição de habilidades, compreensão). Avaliar apenas satisfação, percepção ou usabilidade **não** é avaliar impacto na aprendizagem: registre `Não` e explique em `obs` o que foi avaliado.
14. **Método de avaliação**: como o impacto foi avaliado (ex.: pré e pós-teste, grupo controle × experimental, notas de prova, análise de código dos alunos, rubrica, survey). Se não houve avaliação de impacto: `NÃO SE APLICA`.
15. **Resultados reportados**: o que foi obtido, **com números** quando existirem (médias, tamanhos de efeito, p-valores, N). Registre a direção do efeito: `positivo`, `negativo`, `misto` ou `sem diferença`, **como reportado pelos autores**. Se não houve avaliação: `NÃO SE APLICA`.

### Bloco F — QP5: Atividades, papel da LLM e o que resta ao aluno

16. **Atividade do aprendiz mediada**: etapa(s) do processo de programar em que a LLM intervém. Use os rótulos: `compreensão do problema` · `planejamento/decomposição` · `escrita de código` · `depuração` · `teste` · `explicação/compreensão de código` · `revisão/refatoração` · `reflexão/metacognição` · `outra` (descreva). Pode haver várias.
17. **Papel da LLM**: o papel que a LLM assume (ex.: tutor, par/colega virtual, gerador de código, avaliador/feedback, gerador de exercícios, "pato de borracha", crítico/revisor, simulador de aluno). Use o papel descrito no desenho do estudo, não o que você acha que a ferramenta faz.
18. **Grau de restrição**: o quanto o uso da LLM foi limitado ou guiado pelo desenho do estudo. Classifique em:
    - `livre`: uso sem restrições nem orientação;
    - `orientado`: instruções de como usar (ex.: roteiro de prompts, treinamento prévio);
    - `restrito`: a LLM foi configurada ou limitada (ex.: só dá dicas, não entrega código, prompt de sistema socrático, ferramenta própria);
    - `substitutivo`: a LLM realiza a tarefa e o aluno só revisa/supervisiona.
    Descreva em `obs` **o que restou para o aluno fazer** (ex.: "o aluno escreve o código; a LLM só responde com dicas"). Se não for possível saber, `NÃO INFORMADO`.

### Bloco G — QP6: Competências e mudanças no ensino

19. **Competência-alvo**: competência ou habilidade que o estudo busca desenvolver com apoio da LLM (ex.: pensamento computacional, resolução de problemas, depuração, raciocínio de alto nível, metacognição, colaboração, criatividade, autonomia). Considere a que o **desenho e a avaliação** perseguem, não só a retórica da introdução. Se o estudo mira apenas "aprender programação" sem especificar, escreva `aprendizagem geral de programação` com estado `AMBÍGUO`.
20. **Mudança de conteúdo declarada**: o que os autores dizem que passou a ser ensinado, ou deixou de ser, por causa da LLM (ex.: mais ênfase em leitura/revisão de código e menos em sintaxe). Se não declaram: `NÃO INFORMADO`. Se declaram explicitamente que o conteúdo não mudou: `Não houve mudança` (`OK`).
21. **Mudança de avaliação declarada**: como os autores dizem que o método de avaliar os estudantes foi ou deve ser alterado por causa da LLM (ex.: provas presenciais sem ferramenta, avaliação oral, foco no processo). Mesma regra do campo anterior. Diferencie mudança **efetivada no estudo** de **recomendação** para o futuro, marcando `[efetivada]` ou `[recomendada]`.

### Bloco H — QP7: Dependência excessiva e desempenho sem LLM

22. **Dependência investigada**: `Sim` apenas se o estudo **examinou** dependência excessiva, atalhos cognitivos ou perda de habilidade (como objetivo, hipótese, medida ou análise explícita). Se só a menciona como risco genérico, `Não`, e registre em `obs` onde ela é mencionada. Se `Sim`, descreva em `obs` como foi investigada e o que encontraram.
23. **Desempenho medido sem LLM**: `Sim` se há alguma medida de desempenho dos estudantes **sem acesso à LLM** (ex.: prova sem ferramenta, pós-teste sem LLM, grupo de controle sem LLM com a mesma avaliação, tarefa de transferência). Descreva a medida e o resultado. `Não` se todas as medidas foram feitas com a LLM disponível ou apenas com percepção dos alunos.
24. **Retenção**: `Sim` se há medida **após um intervalo de tempo** da intervenção (pós-teste tardio, follow-up, desempenho em disciplina posterior); indique o intervalo. `Não` caso contrário. Um pós-teste imediato **não** é retenção.

### Bloco I — QP8: Características prévias dos estudantes

25. **Fatores do estudante analisados**: características prévias dos estudantes que o estudo **considerou na análise** (ex.: proficiência/experiência prévia em programação, desempenho anterior, gênero, idade, autoeficácia, autorregulação, familiaridade com IA). Apenas coletar um dado demográfico para descrever a amostra **não** conta; conta se foi usado para comparar, segmentar, controlar ou discutir efeito. Se nenhum: `Nenhum` (`OK`).
26. **Efeito diferencial reportado**: se o estudo reporta que o **uso** da LLM ou os **ganhos** variam conforme esses fatores (ex.: "estudantes com menos experiência prévia tiveram maior ganho"; "iniciantes aceitaram mais soluções sem verificar"). Descreva a direção e o resultado. Se fatores foram analisados e nada foi reportado sobre diferença, `INCOMPLETO`. Se não houve fatores analisados: `NÃO SE APLICA`.

> Total: 26 campos numerados, sendo 15 do Quadro 6 (blocos A–E, já sem a afiliação brasileira) e 11 novos (blocos F–I).

## Formato de saída

Grave no caminho de saída que você recebeu (`extracao/NN-extracao.json`) um JSON neste formato:

```json
{
  "artigo": "NN",
  "arquivo": "nome do pdf",
  "campos": {
    "Título": {"valor": "...", "estado": "OK", "evidencia": "p. 1", "obs": ""},
    "LLM utilizada": {"valor": "ChatGPT; GitHub Copilot", "estado": "OK", "evidencia": "p. 5, Seção 3.1: \"...\"", "obs": ""},
    "Versão ou variante": {"valor": "NÃO INFORMADO", "estado": "NÃO INFORMADO", "evidencia": "", "obs": "só aparece 'ChatGPT'; busquei em Métodos e Tabela 1"}
  },
  "leitura": {
    "paginas": 0,
    "tabelas_ou_figuras_ilegiveis": []
  }
}
```

Os 26 campos devem aparecer, com **exatamente os nomes** usados acima (títulos em negrito de cada item). Nos campos de "Sim/Não", o `valor` começa com `Sim` ou `Não`, seguido, se necessário, de ` — descrição curta`.

## Regras finais

- **Fidelidade acima de completude.** Não invente, não arredonde números, não deduza nível de ensino ou versão do modelo sem apoio no texto.
- Copie números e nomes como estão no artigo.
- Os valores vão em **português**; as evidências ficam no idioma original.
- Não avalie a qualidade do estudo nem opine. Isso é feito em outra etapa (checklist CQ1–CQ4).
- Só dê o artigo por lido depois de cobrir todas as páginas do PDF.
- Sua resposta final ao orquestrador é uma linha só (`NN: ok` ou `NN: falhou — motivo`).
