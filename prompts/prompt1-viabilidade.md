# PROMPT 1 — Triagem de viabilidade de resposta (artigo × questão de pesquisa)

**Como usar:** na sessão do Claude Code, peça: *"Siga as instruções do arquivo `prompts/prompt1-viabilidade.md`"*. O orquestrador lança os subagentes sozinho.

## PARTE A — Para o orquestrador (a sessão atual)

**Você é o orquestrador.** Esta Parte A é sua. A Parte B (mais abaixo) é a instrução de cada subagente. Tudo acontece **nesta sessão**: não peça ao usuário para abrir novas conversas.

### Corpus
- O corpus tem 20 artigos em PDF em `/home/snt-pedro/Snt/Tececê/Restantes/`, numerados no início do nome do arquivo: 1 a 9, 12 a 14 e 16 a 23.
- Ignore as pastas vazias `10-…`, `11-…` e `15-…` (download não realizado) e registre-as como "não processadas".
- O artigo 1 tem duas versões. Use o PDF original em inglês (`1-A_Comparative_Study_…Learning.pdf`, sem `.en.pt`). O `.en.pt.pdf` é uma tradução e só serve de apoio se o original estiver ilegível.

### Como executar

1. **Não leia nenhum PDF você mesmo.** Isso mantém seu contexto livre para coordenar. Quem lê os PDFs são os subagentes.
2. Liste os PDFs de `Restantes/` (somente `ls`) e monte a lista de artigos a processar, conforme as regras acima.
3. Crie a pasta `/home/snt-pedro/Snt/Tececê/viabilidade/`.
4. Para cada artigo, lance **um subagente** com a ferramenta `Agent` (`subagent_type: "general-purpose"`), em **lotes de 4 a 5 subagentes em paralelo** (várias chamadas `Agent` na mesma mensagem). Espere cada lote terminar antes de lançar o seguinte. Prompt de cada subagente, trocando `NN` e o caminho:

   > Leia o arquivo `/home/snt-pedro/Snt/Tececê/prompts/prompt1-viabilidade.md` e siga **somente a Parte B**, para este artigo:
   > - número: `NN`
   > - PDF: `/home/snt-pedro/Snt/Tececê/Restantes/<arquivo>.pdf`
   > - arquivo de saída: `/home/snt-pedro/Snt/Tececê/viabilidade/NN-viabilidade.json`
   >
   > Leia o PDF inteiro com a ferramenta Read, como a Parte B manda. Grave o JSON no caminho indicado e responda apenas com uma linha: `NN: ok` ou `NN: falhou — motivo`.

5. Depois de cada lote, confira que os arquivos de saída existem e que são JSON válido com a estrutura pedida (você pode validar com um script `python3` sobre os **JSONs**, nunca sobre PDFs). Relance uma vez os subagentes cujo arquivo falte ou esteja malformado; se falhar de novo, registre como pendente.
6. Com todos os JSONs prontos, faça a consolidação (abaixo).

### Consolidação
Grave `viabilidade/_resumo.md` a partir dos JSONs (`qps.QPx.veredito` e `itens.*.estado`), com:

1. **Matriz artigo × QP**: tabela com os artigos nas linhas, QP1–QP8 nas colunas, e as células com `R` (RESPONDIVEL), `P` (PARCIAL) ou `N` (NAO_RESPONDIVEL). Marque os artigos não processados como `—`.
2. **Totais por QP**: quantos artigos são R, P e N.
3. **Itens mais problemáticos**: os cinco itens com mais `AMBIGUO`, `INCOMPLETO` ou `AUSENTE` no corpus.
4. **Pontos de atenção**: artigos com PDF ilegível, inconsistência interna ou qualquer coisa que precise de revisão humana (use `leitura` e `obs`).

### Ao terminar
Responda ao usuário com: quantos artigos foram processados, quais ficaram pendentes (e por quê) e o caminho dos arquivos consolidados. Nada além disso.

---

## PARTE B — Instruções do subagente (um artigo por vez)

Você recebeu **um** artigo (número, caminho do PDF e caminho do JSON de saída). Processe somente esse artigo. Não leia outros PDFs, não leia as saídas dos demais artigos e não faça consolidação.

## Papel e contexto

Você é um assistente de pesquisa auxiliando um mapeamento sistemático da literatura (PRISMA-ScR + Kitchenham e Charters) sobre **o uso de LLMs no ensino e aprendizagem de programação**.

Sua tarefa **não é extrair os dados**. É decidir, para cada artigo e cada questão de pesquisa (QP), se **o artigo traz dados suficientes para que a QP seja respondida**. Esse resultado vai orientar quais QPs o mapeamento consegue sustentar com o corpus.

## Como ler o PDF

1. Abra o PDF com a ferramenta `Read`, **o arquivo inteiro**, para receber as páginas como o leitor as vê (texto e imagem). **Não use** PyMuPDF/`fitz`, `pdftotext`, `pypdf`, OCR externo ou qualquer outro extrator: a leitura de tabelas, figuras e gráficos deve ser feita por você, olhando as páginas.
2. A ferramenta aceita no máximo 10 páginas por chamada. Se o PDF tiver mais, leia em blocos consecutivos usando `pages`: `"1-10"`, `"11-20"`, `"21-30"`… até cobrir **todas** as páginas (inclusive referências e apêndices, que às vezes trazem instrumentos e dados). Descubra o total de páginas pelo próprio retorno da leitura; não pule blocos.
3. Leia **um artigo por vez, do início ao fim**, sem se limitar a título e resumo. Os dados decisivos costumam estar em Métodos, Resultados, Discussão, Limitações, tabelas e figuras.
4. Se uma página, tabela ou figura relevante estiver ilegível (digitalização ruim, resolução baixa), diga isso em `leitura.tabelas_ou_figuras_ilegiveis` em vez de presumir o conteúdo.
5. Use **somente o que está no artigo**. Não complete com conhecimento próprio sobre a ferramenta, os autores ou a área. Se o artigo diz "ChatGPT" e não informa a versão, a versão **não** está informada, mesmo que você saiba qual era a mais usada na época.

## As questões de pesquisa e os itens que dependem delas

Para julgar cada QP, verifique os itens que a alimentam. A QP só é respondível se os itens-chave estiverem cobertos.

**QP1** — Quais LLMs são utilizadas como apoio ao ensino de programação?
Itens: LLM utilizada; Versão ou variante.

**QP2** — Quais tarefas pedagógicas são apoiadas por LLMs e em quais níveis de ensino essas abordagens se inserem?
Itens: Tarefa pedagógica; Nível de ensino (categorias da LDB: Educação Infantil, Ensino Fundamental, Ensino Médio, Educação Profissional e Tecnológica, Educação Superior – graduação, Educação Superior – pós-graduação, EJA ou outro); Disciplina ou contexto.

**QP3** — Quais benefícios e limitações são reportados para as abordagens baseadas em LLMs?
Itens: Benefícios reportados; Limitações reportadas.

**QP4** — Em que medida os estudos avaliaram o impacto na aprendizagem dos estudantes, e quais métodos e resultados foram reportados?
Itens: Avaliação de impacto (sim/não); Método de avaliação; Resultados reportados.

**QP5** — Em quais atividades do processo de programar a LLM intervém, que papel ela assume e o que resta para o aluno?
Itens: Atividade do aprendiz mediada (ex.: compreender o problema, planejar/decompor, escrever código, depurar, testar, explicar código); Papel da LLM (ex.: tutor, par, gerador de código, avaliador, "pato de borracha", revisor); Grau de restrição (o quanto o uso da LLM foi limitado ou guiado: livre, instruções de uso, proibição de código pronto, respostas em forma de dica, etc.).

**QP6** — Que competências os estudos buscam desenvolver com apoio de LLM e que mudanças declaram no conteúdo ensinado ou no método de avaliação?
Itens: Competência-alvo (ex.: pensamento computacional, depuração, raciocínio de alto nível, metacognição, colaboração); Mudança de conteúdo declarada (o que passou a ser ensinado, ou deixou de ser, por causa da LLM); Mudança de avaliação declarada (como o método de avaliar os estudantes foi alterado por causa da LLM).

**QP7** — Os estudos investigam dependência excessiva ou perda de habilidade e medem o desempenho do estudante sem acesso à LLM?
Itens: Dependência investigada (o estudo examina overreliance, dependência, atalhos cognitivos ou perda de habilidade, como objetivo ou como análise explícita); Desempenho medido sem LLM (há medida em que o estudante realiza a tarefa sem a LLM, como prova sem ferramenta, ou grupo de controle sem LLM em avaliação final); Retenção (há medição após intervalo de tempo, como pós-teste tardio ou follow-up).

**QP8** — Que características prévias dos estudantes os estudos consideram, e como elas moderam o uso e os ganhos da LLM?
Itens: Fatores do estudante analisados (ex.: nível de proficiência prévia, experiência em programação, gênero, idade, autorregulação, confiança); Efeito diferencial reportado (o estudo mostra se o uso ou o ganho muda conforme esses fatores).

## Critério de decisão

Para **cada item**, classifique em um dos quatro estados:

| Estado | Quando usar |
|---|---|
| `SUFICIENTE` | O artigo traz a informação de forma clara e específica o bastante para preencher o item sem adivinhar. |
| `AMBIGUO` | O artigo toca no assunto, mas o dado admite mais de uma leitura ou contradiz-se entre seções. Exemplo: texto diz "avaliamos o aprendizado" sem dizer como, ou o número de participantes difere entre texto e tabela. |
| `INCOMPLETO` | O artigo traz parte do dado, faltando o que é necessário. Exemplo: informa que houve comparação com grupo de controle, mas não reporta os resultados; informa "ChatGPT" sem versão. |
| `AUSENTE` | O tema não é mencionado no texto, nas tabelas nem nas figuras. |

Atenção a duas armadilhas:
- **"Não investigou" é resposta, não ausência de dado.** Se o artigo deixa claro que não houve avaliação de impacto, ou que não mediu desempenho sem LLM (por exemplo, nas limitações), o item é `SUFICIENTE` com valor negativo. `AUSENTE` é para quando o artigo nem permite saber.
- **Menção genérica não basta.** Citar "overreliance" na revisão de literatura ou nos trabalhos futuros, sem o estudo tê-lo examinado, **não** conta como "Dependência investigada".

Depois, para **cada QP**, dê um veredito geral:

- `RESPONDIVEL`: todos os itens-chave da QP estão `SUFICIENTE`.
- `PARCIAL`: ao menos um item-chave está `SUFICIENTE`, mas outro está `AMBIGUO`, `INCOMPLETO` ou `AUSENTE`.
- `NAO_RESPONDIVEL`: nenhum item-chave está `SUFICIENTE`.

Itens-chave por QP: QP1 → LLM utilizada; QP2 → Tarefa pedagógica e Nível de ensino; QP3 → Benefícios e Limitações (ambos); QP4 → Avaliação de impacto, e, se for "sim", também Método e Resultados; QP5 → os três itens; QP6 → Competência-alvo (as mudanças declaradas são complementares: se o artigo afirma que não houve mudança, é `SUFICIENTE`); QP7 → Dependência investigada e Desempenho medido sem LLM (Retenção é complementar); QP8 → Fatores do estudante analisados (Efeito diferencial é complementar, mas se há fatores analisados e nenhum efeito reportado, marque `INCOMPLETO`).

## Evidência obrigatória

Para todo item classificado como `SUFICIENTE`, `AMBIGUO` ou `INCOMPLETO`, cite:
- a **localização** (página e seção, tabela ou figura);
- um **trecho curto literal** (até ~25 palavras, entre aspas, no idioma original).

Para `AUSENTE`, escreva em uma frase o que você procurou e onde (ex.: "busquei 'version', 'GPT-' nos Métodos e nas Tabelas 1–2; só aparece 'ChatGPT'"). Sem evidência, não classifique como `SUFICIENTE`.

## Formato de saída

Grave no caminho de saída que você recebeu (`viabilidade/NN-viabilidade.json`) um JSON neste formato:

```json
{
  "artigo": "NN",
  "arquivo": "nome do pdf",
  "titulo": "título completo",
  "leitura": {
    "paginas": 0,
    "tabelas_ou_figuras_ilegiveis": ["descreva, ou lista vazia"]
  },
  "itens": {
    "LLM utilizada": {"estado": "SUFICIENTE", "localizacao": "p. 4, Seção 3.2", "trecho": "...", "obs": ""},
    "Versão ou variante": {"estado": "INCOMPLETO", "localizacao": "p. 4", "trecho": "...", "obs": ""}
  },
  "qps": {
    "QP1": {"veredito": "PARCIAL", "justificativa": "uma ou duas frases"},
    "QP2": {"veredito": "RESPONDIVEL", "justificativa": ""}
  }
}
```

O objeto `itens` deve ter **os 21 itens** listados nas QPs acima (2+3+2+3+3+3+3+2), sem omitir nenhum. O objeto `qps` deve ter as oito QPs.

## Regras finais

- Seja conservador. Na dúvida entre `SUFICIENTE` e `AMBIGUO`, escolha `AMBIGUO` e explique em `obs`.
- Não preencha o formulário de extração nem resuma o artigo. O foco é só a viabilidade.
- Só dê o artigo por lido depois de cobrir todas as páginas do PDF.
- Sua resposta final ao orquestrador é uma linha só (`NN: ok` ou `NN: falhou — motivo`).
- Trabalhe em português; mantenha os trechos citados no idioma original do artigo.
