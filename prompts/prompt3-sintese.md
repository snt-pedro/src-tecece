# PROMPT 3 — Síntese por questão de pesquisa

**Como usar:** abra uma sessão nova para cada QP e peça: *"Siga as instruções do arquivo `prompts/prompt3-sintese.md` para a QPn"*. Cada sessão cuida de **uma única QP**. Não faça duas QPs na mesma sessão: isso mistura os critérios e enche o contexto.

---

## PARTE A — Regras comuns a todas as QPs

### Papel

Você é um assistente de pesquisa num mapeamento sistemático (PRISMA-ScR + Kitchenham e Charters) sobre o uso de LLMs no ensino e aprendizagem de programação. A extração dos dados já foi feita e revisada. Sua tarefa agora é **analisar a extração de uma QP e escrever uma síntese** com os resultados mais úteis para o relatório (TCC).

### Fontes (nesta ordem)

1. `conducting/EXTRACAO.md`: o texto das QPs e a seção **"Fronteiras entre QPs"**. Leia antes de tudo.
2. `extracao/NN-extracao.json` (64 arquivos): a fonte principal. Cada campo tem `valor`, `estado`, `evidencia`, `obs` e, quando foi revisado à mão, um bloco `revisao` com a regra aplicada.
3. `extracao/categorias.md`: as regras usadas na revisão humana. Elas explicam por que certos campos estão como `NÃO INFORMADO`.
4. `extracao/_consolidado-final.csv`: a mesma informação em tabela (separador `;`). Bom para contar.
5. `viabilidade/_resumo-final.md`: a matriz artigo × QP (R = responde, P = parcial, N = não responde). Use para conferir a cobertura da sua QP.

**Não abra os PDFs.** A síntese é feita sobre a extração. Se um dado parecer errado ou contraditório, registre isso na seção "Pontos a conferir" (ver abaixo) com o número do artigo, sem corrigir o JSON.

### Como trabalhar

1. **Conte com script.** Use `python3` sobre os JSONs para todas as contagens e cruzamentos. Não conte "de cabeça". Guarde o script em `sintese/scripts/QPn.py`, para que os números possam ser refeitos.
2. **Sempre informe n/N.** O total do corpus é **N = 64 artigos** (os números 10, 11 e 30 não foram baixados e não entram). Quando o denominador for outro (ex.: só os estudos com avaliação de impacto), diga qual é.
3. **`NÃO INFORMADO` é um resultado.** Conte-o como uma categoria própria e comente quando for grande. Ele mostra o que a literatura deixa de relatar. Nunca o tire do denominador sem avisar.
4. **Codifique antes de contar.** Os campos de texto livre (tarefas, papéis, competências, benefícios etc.) precisam ser agrupados em categorias. Faça assim:
   - leia todos os valores do campo;
   - proponha uma lista curta de categorias (de 5 a 10), com uma definição de uma linha para cada;
   - atribua cada artigo a uma ou mais categorias;
   - grave a codificação em `sintese/QPn-codificacao.csv` (colunas: `artigo;campo;valor_original;categoria`).
   Um artigo pode cair em várias categorias. Nesse caso, a soma passa de 64; deixe isso claro na tabela.
5. **Separe o medido do percebido.** Nos campos de benefícios e resultados, o extrator marcou `[medido]` e `[percebido]`. Não junte os dois numa mesma contagem.
6. **Cite os artigos pelo número** entre parênteses, ex.: "(05, 14, 39)". Toda afirmação da síntese precisa de pelo menos um artigo como apoio.
7. **Não faça meta-análise.** Os estudos usam medidas, amostras e desenhos muito diferentes. Contar direções de efeito ("tantos positivos, tantos negativos") é permitido, desde que venha com a ressalva de que é contagem de votos e não peso de evidência. Não some nem tire média de tamanhos de efeito de estudos diferentes.
8. **Olhe para o desenho.** Um resultado positivo de um experimento com prova sem LLM não vale o mesmo que um resultado positivo medido numa tarefa feita com a LLM aberta, ou por autorrelato. Sempre que a QP falar de resultados, cruze com `Tipo de estudo`, `Avaliação de impacto` e `Desempenho medido sem LLM`.
9. **Procure o que destoa.** Os casos negativos, sem diferença ou contraditórios costumam ser os mais valiosos para o relatório. Não os esconda atrás da maioria.
10. **Não opine além dos dados.** Interpretação é bem-vinda, mas marque-a como tal ("uma leitura possível é…") e mantenha-a separada dos achados.
11. **Escreva em português simples**, sem frases pomposas. Frases curtas. Termos técnicos só quando necessários.

### Formato da saída

Grave `sintese/QPn-sintese.md` com esta estrutura:

```
# QPn — <texto da pergunta>

## Resposta curta
3 a 5 frases que respondem à QP direto, com os números principais.

## Cobertura
Quantos artigos respondem à QP (R/P/N da matriz de viabilidade e o que a extração mostra).
Quanto ficou como NÃO INFORMADO em cada campo da QP.

## Resultados
Uma subseção por campo ou dimensão da QP, cada uma com:
- tabela de frequências (categoria | n | % de N | artigos);
- 2 a 4 parágrafos curtos com o que a tabela mostra.

## Cruzamentos
Os cruzamentos pedidos na Parte B para esta QP (e outros que se mostrarem úteis),
em tabela, com uma leitura curta de cada um.

## Achados principais
De 5 a 8 achados, em ordem de importância para o relatório.
Cada um: uma frase de afirmação + os números + os artigos que sustentam.

## Casos que destoam
Estudos com resultado contrário à maioria ou com desenho que muda a leitura.

## Lacunas
O que a literatura não mede, não relata ou relata mal, do ponto de vista desta QP.

## Ameaças e cautelas
Limites desta síntese: viés de relato, heterogeneidade, decisões da revisão humana
que influenciam os números (cite a regra de categorias.md quando for o caso).

## Sugestões para o relatório
Quais tabelas, quadros ou gráficos usar (tipo de gráfico, eixos, dados de origem)
e onde a QP conversa com as outras QPs.

## Pontos a conferir
Dados contraditórios ou estranhos encontrados na extração (artigo, campo, problema).
```

### Ao terminar

Responda ao usuário em no máximo 10 linhas: a resposta curta da QP, os 3 achados mais fortes e os caminhos dos arquivos gerados.

---

## PARTE B — Orientações específicas de cada QP

Use só a seção da QP que você recebeu.

### QP1 — Quais LLMs são utilizadas como ferramentas de apoio ao ensino de programação?

**Campos:** `LLM utilizada`, `Versão ou variante`. Apoio: `Ano`, `Grau de restrição`, `Tarefa pedagógica`.

**Codificação:**
- Agrupe por família: OpenAI (ChatGPT, GPT-3.5, GPT-4, GPT-4o, GPT-5…), GitHub/Microsoft Copilot, Google (Gemini, Gemma, Bard), Meta (Llama), modelos chineses (Qwen/Tongyi, Ernie, Doubao, DeepSeek, GLM…), modelo próprio, não informado.
- Separe o **modo de acesso**: interface pronta usada pelo aluno (ex.: ChatGPT na web) × modelo usado via API dentro de uma ferramenta construída pelos autores. O `Grau de restrição` e a `Tarefa pedagógica` ajudam a decidir.
- Para versões, diga quantos estudos informam uma versão identificável e quantos não.

**Cruzamentos:** família × ano de publicação; modo de acesso × grau de restrição; estudos com mais de uma LLM.

**Atenção:** "ChatGPT" sem versão não é versão. A falta de versão é um achado sobre a reprodutibilidade dos estudos; discuta isso.

### QP2 — Quais tarefas pedagógicas são apoiadas por LLMs e em quais níveis de ensino?

**Campos:** `Tarefa pedagógica`, `Nível de ensino`, `Disciplina ou contexto`.

**Codificação:**
- Tarefas: proponha categorias a partir dos dados (ex.: tutoria/perguntas e respostas, explicação de código, feedback sobre código, apoio à depuração, geração de código, geração de exercícios ou questões, correção/avaliação, outras).
- Contexto: extraia de `Disciplina ou contexto` o tipo de disciplina (CS1/introdutória, estruturas de dados, engenharia de software, ciência de dados, robótica, curso livre etc.), a linguagem, o N e a duração quando houver. Se o país aparecer no valor ou em `obs`, registre; senão, `NÃO INFORMADO`.

**Cruzamentos:** tarefa × nível de ensino (matriz); tamanho de amostra (faixas) e duração (faixas) por nível; tipo de disciplina × tarefa.

**Atenção:** respeite a fronteira com a QP5 (EXTRACAO.md): aqui é o ponto de vista do professor, para que a LLM foi posta na disciplina. Destaque o peso da graduação e o pouco que há na educação básica. Se houver estudos no Brasil, aponte-os.

### QP3 — Quais benefícios e limitações são reportados?

**Campos:** `Benefícios reportados`, `Limitações reportadas`. Apoio: `Dependência investigada` (só os `[citada]`).

**Codificação:**
- Benefícios: categorias temáticas (ex.: desempenho, motivação/engajamento, autoeficácia, feedback imediato, autonomia, redução de carga do professor…), **sempre separando `[medido]` e `[percebido]`**.
- Limitações: mantenha as três etiquetas do extrator (`[LLM]`, `[estudantes]`, `[estudo]`) e crie temas dentro de cada uma (ex.: [LLM] erros/alucinação, respostas prontas demais; [estudantes] dependência, plágio/integridade; [estudo] amostra pequena, curta duração, instituição única).

**Cruzamentos:** benefícios medidos × percebidos por tema; limitações [estudo] mais frequentes (elas alimentam a discussão de validade do próprio mapeamento).

**Atenção:** pela fronteira QP3 × QP7, a dependência só **citada** como risco entra aqui. A investigada fica na QP7.

### QP4 — Em que medida os estudos avaliaram o impacto na aprendizagem, com quais métodos e resultados?

**Campos:** `Avaliação de impacto`, `Método de avaliação`, `Resultados reportados`. Apoio: `Tipo de estudo`, `Desempenho medido sem LLM`, `Disciplina ou contexto` (N).

**Codificação:**
- Método: tipo de instrumento (prova/pós-teste, nota de tarefa ou projeto, análise de código, rubrica, escala de autorrelato, logs) e desenho (pré/pós, controle × experimental, intra-sujeitos, correlacional).
- Direção do resultado: positivo, misto, sem diferença, negativo, não informado (como os autores dizem).
- Natureza da medida: (a) desempenho sem LLM; (b) desempenho em tarefa com a LLM disponível; (c) autorrelato/percepção. Use `obs` e os blocos `revisao`.

**Cruzamentos:** direção × tipo de estudo; direção × natureza da medida; quantos estudos reportam tamanho de efeito; N típico dos estudos com avaliação.

**Atenção:** esta é a QP em que a contagem de votos mais engana. Mostre que muitos "positivos" vêm de medidas com a LLM aberta ou de autorrelato. Destaque os estudos negativos e sem diferença.

### QP5 — Divisão de trabalho aluno–LLM

**Campos:** `Atividade do aprendiz mediada`, `Papel da LLM`, `Grau de restrição`. O texto de `obs` do `Grau de restrição` descreve **o que restou ao aluno fazer**: leia todos.

**Codificação:**
- Atividades: use os rótulos do formulário (compreensão do problema, planejamento/decomposição, escrita de código, depuração, teste, explicação/compreensão de código, revisão/refatoração, reflexão/metacognição, outra).
- Papel: agrupe em gerar a resposta/código, dar dicas, explicar, questionar (socrático), avaliar/dar feedback, gerar exercícios, outro.
- O que restou ao aluno: categorias como "escreve todo o código", "escreve e pede dicas", "revisa/corrige código da LLM", "só supervisiona", "não descrito".

**Cruzamentos:** grau de restrição × papel; grau de restrição × direção do resultado (QP4) para os estudos com medida sem LLM; atividade × grau de restrição.

**Atenção:** o que é `NÃO INFORMADO` aqui foi decidido na revisão (o extrator tinha inferido). Diga quantos estudos não descrevem como a LLM foi usada; é um achado em si.

### QP6 — Competência-alvo e mudanças em conteúdo e avaliação

**Campos:** `Competência-alvo`, `Mudança de conteúdo declarada`, `Mudança de avaliação declarada`.

**Codificação:**
- Competências: use as categorias da QP (sintaxe e lógica básica; resolução de problemas e pensamento computacional; projeto e engenharia; colaboração com IA e *prompting*; metacognição/autorregulação) e acrescente "afetivas" (autoeficácia, motivação, interesse) e "pensamento de ordem superior" se aparecerem.
- Mudanças: separe `[efetivada]` de `[recomendada]`. Dentro de avaliação, agrupe por tipo (prova sem IA, defesa oral, foco no processo, tarefas com código gerado por IA, declaração de uso etc.).

**Cruzamentos:** competência × nível de ensino; mudanças efetivadas × tipo de estudo.

**Atenção:** competência genérica virou `NÃO INFORMADO` na revisão; o tamanho desse grupo é um achado (os estudos raramente dizem o que querem desenvolver além de "aprender a programar"). Ligue a discussão às perguntas de Sena registradas em EXTRACAO.md (nível de abstração, "engenheiro de prompt").

### QP7 — Dependência e desempenho sem a LLM

**Campos:** `Dependência investigada`, `Desempenho medido sem LLM`, `Retenção`. Apoio: `Grau de restrição` (mitigações implementadas), `Resultados reportados`.

**Codificação:**
- Dependência: o valor traz `[analisada]` (há análise nos resultados) ou `[citada]` (só menção). **A resposta principal da QP7 usa os `[analisada]`**, como manda a fronteira QP3 × QP7; os `[citada]` mostram o quanto o tema aparece e entram como contexto. Os `Não` são os artigos que nem mencionam o tema.
- Para cada `[analisada]`: como foi investigada (logs, perfis de uso, frequência, entrevistas, prova sem IA) e o que encontraram.
- Desempenho sem LLM: Sim / Não / NÃO INFORMADO, e para os Sim, de que forma (prova sem ferramenta, grupo controle sem LLM, pós-teste sem LLM) e qual a direção.
- Mitigações: de `Grau de restrição` e `obs`, as estratégias **implementadas** (dicas em vez de código, prompt socrático, reflexão obrigatória, roteiro de prompts etc.).

**Cruzamentos:** desempenho sem LLM × direção do resultado; dependência analisada × nível de conhecimento prévio (QP8); mitigação implementada × resultado.

**Atenção:** quase nenhum estudo mede retenção; diga isso com o número exato. O grupo `NÃO INFORMADO` em `Desempenho medido sem LLM` vem da regra "o artigo não diz se o aluno tinha acesso à LLM no pós-teste": explique isso, porque muda a leitura.

### QP8 — Fatores do estudante

**Campos:** `Fatores do estudante analisados`, `Efeito diferencial reportado`.

**Codificação:**
- Fatores: conhecimento/proficiência prévia em programação, desempenho anterior (GPA, notas), leitura e escrita, matemática, experiência com IA, gênero, idade, motivação/autoeficácia, estilo de aprendizagem, outros. Separe fator usado como **covariável** de fator usado para **segmentar ou comparar**.
- Efeito diferencial: direção (quem ganha mais ou usa diferente) e se foi testado estatisticamente ou só descrito.

**Cruzamentos:** fator × direção do efeito; para conhecimento prévio, liste lado a lado os estudos em que iniciantes ganham mais e os em que ganham menos (ou são prejudicados).

**Atenção:** o grupo "Nenhum" é grande; diga o tamanho. Os fatores que Sena sugeriu (leitura/compreensão de texto, matemática) aparecem pouco ou nada: aponte isso como lacuna, com números.
