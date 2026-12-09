# QP5 — Divisão de trabalho aluno–LLM: em quais atividades do processo de programar a LLM intervém, que papel ela assume e o que permanece a cargo do estudante?

Fonte dos números: `sintese/scripts/QP5.py` (rode na raiz do projeto). Codificação artigo a artigo: `sintese/QP5-codificacao.csv`. N = 64. Os campos são de resposta múltipla: quando uma tabela soma mais de 64, isso é dito.

## Resposta curta

A LLM entra sobretudo na parte "de baixo" do ato de programar: depuração (43/64, 67,2%), escrita de código (40/64, 62,5%) e explicação de código (38/64, 59,4%). Entra bem menos em planejar (19/64, 29,7%), refletir (14/64, 21,9%) e testar (6/64, 9,4%). Os papéis mais comuns são explicar (31/64) e avaliar/dar feedback (30/64). Gerar o código aparece em 19/64, e o andaime pedagógico (dicas ou perguntas, sem dar a resposta) em 17/64. O uso costuma ser disciplinado: 29/64 são "restritos" e 20/64 "orientados". Só 5/64 têm o uso livre como condição principal. No que sobra ao aluno, em 38/64 (59,4%) ele continua autor do código. Em 10/64 (15,6%) a LLM escreve o código e o aluno revisa ou só supervisiona. Em 16/64 o uso não está descrito, varia de aluno para aluno ou a tarefa não envolve escrever código.

## Cobertura

**Matriz de viabilidade (coluna QP5):** R = 27 (42,2%), P = 33 (51,6%), N = 4 (6,2%: 08, 09, 13, 37). Os quatro N são os mesmos quatro artigos em que a extração não diz o que restou ao aluno (ver adiante).

**Estado dos campos (64 artigos):**

| Campo | OK | NÃO INFORMADO | NÃO SE APLICA | revisados à mão | revisados que viraram NI | artigos NI |
|---|---|---|---|---|---|---|
| Atividade do aprendiz mediada | 58 | 6 | 0 | 15 | 6 | 02, 08, 09, 12, 37, 59 |
| Papel da LLM | 58 | 6 | 0 | 9 | 6 | 08, 09, 13, 14, 59, 64 |
| Grau de restrição | 54 | 9 | 1 | 21 | 7 | 08, 09, 13, 37, 39, 49, 57, 64, 67 |

- **13/64 (20,3%)** têm ao menos um dos três campos como NÃO INFORMADO (02, 08, 09, 12, 13, 14, 37, 39, 49, 57, 59, 64, 67). Em 6/64 faltam dois ou mais (08, 09, 13, 37, 59, 64). Em 2/64 faltam os três (08, 09).
- Quase todo o NÃO INFORMADO da QP5 veio da revisão humana. O extrator tinha inferido um valor, e a regra "Uso da LLM pouco descrito" de `categorias.md` mandou apagá-lo: o que foi descrito fica, o que foi inferido vira NI. Os 6 NI de atividade e os 6 de papel foram todos decididos assim, e 7 dos 9 NI de grau também. Só 09 e 37 já vieram NI no grau.
- **15/64 (23,4%)** descrevem atividade e papel a partir do uso que os alunos relataram ou que foi observado em logs, e não do desenho (05, 06, 13, 14, 21, 25, 35, 38, 39, 46, 50, 51, 57, 64, 67). Nesses casos, a divisão de trabalho é um retrato do que os alunos fizeram, não uma regra do curso.
- O único NÃO SE APLICA é o 42. A LLM só foi usada pelos professores para escrever o material.

## Resultados

### Atividades do aprendiz mediadas pela LLM

Campo múltiplo. A soma é 222 (média de 3,7 atividades entre os 58 artigos com atividade descrita).

| Atividade | n | % de N | artigos |
|---|---|---|---|
| Depuração | 43 | 67,2% | 01, 03, 04, 05, 06, 07, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 28, 31, 34, 35, 36, 38, 41, 43, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 61, 62, 63, 64, 66, 67 |
| Escrita de código | 40 | 62,5% | 01, 04, 05, 06, 07, 13, 14, 15, 16, 17, 20, 21, 22, 23, 24, 25, 27, 28, 29, 34, 35, 36, 38, 39, 41, 43, 47, 50, 51, 52, 53, 55, 56, 57, 61, 62, 63, 64, 65, 67 |
| Explicação/compreensão de código | 38 | 59,4% | 01, 03, 04, 05, 06, 07, 14, 16, 21, 23, 25, 26, 27, 28, 29, 31, 33, 34, 35, 36, 38, 44, 46, 48, 49, 50, 51, 52, 53, 56, 57, 60, 61, 62, 63, 64, 66, 67 |
| Compreensão do problema | 21 | 32,8% | 01, 03, 05, 14, 15, 16, 17, 20, 24, 25, 34, 36, 41, 43, 46, 47, 50, 55, 62, 64, 67 |
| Outra | 20 | 31,2% | 25, 26, 31, 32, 35, 38, 40, 42, 44, 45, 48, 51, 56, 57, 58, 60, 61, 64, 66, 67 |
| Planejamento/decomposição | 19 | 29,7% | 03, 04, 05, 07, 14, 20, 22, 24, 25, 27, 29, 36, 38, 41, 43, 47, 52, 55, 56 |
| Revisão/refatoração | 15 | 23,4% | 05, 14, 19, 20, 21, 23, 35, 38, 46, 47, 50, 57, 60, 64, 66 |
| Reflexão/metacognição | 14 | 21,9% | 03, 07, 18, 19, 22, 24, 41, 43, 44, 46, 52, 54, 55, 60 |
| Teste | 6 | 9,4% | 07, 22, 24, 26, 35, 58 |
| NÃO INFORMADO | 6 | 9,4% | 02, 08, 09, 12, 37, 59 |

O que há em "Outra" (subcódigos; um artigo pode ter mais de um):

| Outra | n | artigos |
|---|---|---|
| Dúvidas sobre conceitos ou teoria, fora do código | 10 | 25, 26, 35, 40, 51, 57, 58, 61, 64, 66 |
| Resolver questões ou exercícios gerados ou sequenciados pela LLM | 5 | 31, 32, 40, 44, 48 |
| Consultar sintaxe, API ou bibliotecas | 4 | 35, 38, 61, 67 |
| Conteúdo que não é código (diálogos, imagens, sons) ou material do professor | 3 | 42, 44, 56 |
| Outros (tradução de código, mensagens de erro, detecção de *code smells*) | 3 | 25, 45, 60 |

As três atividades do topo (depurar, escrever, explicar código) aparecem em cerca de 6 de cada 10 estudos. As atividades de antes de escrever (entender o problema, planejar) e as de depois (testar, revisar, refletir) aparecem bem menos. Teste quase não aparece (6/64).

O uso costuma ser amplo: 33/58 artigos com atividade descrita citam quatro ou mais atividades. Só 6 citam uma única atividade: 32, 40 e 42 (outra), 33 (explicação), 39 e 65 (escrita). Em 15/64 a LLM acompanha o ciclo inteiro de planejar, escrever e depurar (04, 05, 07, 14, 20, 22, 24, 25, 36, 38, 41, 43, 47, 52, 55).

Em 18/64 a LLM **não** entra na escrita do código. Ela fica antes ou depois: explica, dá feedback, gera questões ou faz o relatório de erros (03, 18, 19, 26, 31, 32, 33, 40, 42, 44, 45, 46, 48, 49, 54, 58, 60, 66). Ao contrário, em 13/64 a LLM entra na escrita, mas não no planejamento, na compreensão do problema nem na reflexão (06, 13, 21, 23, 28, 35, 39, 51, 53, 57, 61, 63, 65). É o perfil de "assistente de código".

### Papel da LLM

Campo múltiplo. A soma é 124.

| Papel | n | % de N | artigos |
|---|---|---|---|
| Explicar (conceitos, código, erros; tutor de perguntas e respostas) | 31 | 48,4% | 01, 03, 04, 05, 12, 15, 16, 20, 25, 26, 27, 28, 33, 34, 35, 36, 38, 40, 43, 44, 47, 50, 51, 53, 56, 57, 58, 61, 62, 63, 66 |
| Avaliar/dar feedback sobre o código ou trabalho do aluno | 30 | 46,9% | 01, 04, 05, 15, 18, 19, 20, 22, 23, 24, 25, 26, 28, 31, 34, 36, 38, 40, 43, 45, 46, 47, 50, 53, 54, 57, 60, 62, 63, 66 |
| Gerar a resposta/código | 19 | 29,7% | 05, 06, 17, 20, 25, 27, 29, 34, 35, 38, 39, 41, 51, 52, 53, 56, 57, 60, 65 |
| Dar dicas ou passos graduais, sem a solução | 13 | 20,3% | 01, 05, 17, 18, 22, 24, 28, 29, 41, 46, 50, 55, 66 |
| Gerar exercícios, questões ou material | 8 | 12,5% | 23, 31, 32, 40, 42, 44, 48, 49 |
| Questionar (socrático, coach metacognitivo) | 7 | 10,9% | 03, 20, 41, 46, 54, 55, 56 |
| Assistente geral, sem papel específico descrito | 5 | 7,8% | 07, 21, 37, 46, 67 |
| Outro (aluno simulado, membro de equipe, mediador) | 5 | 7,8% | 02, 24, 44, 52, 56 |
| NÃO INFORMADO | 6 | 9,4% | 08, 09, 13, 14, 59, 64 |

O papel mais comum não é "fazer pelo aluno". É explicar e corrigir: a LLM funciona como um tutor que responde perguntas e aponta erros. Em 34/64 o papel descrito não inclui gerar código nem é um "assistente geral" sem papel definido.

Gerar código aparece em 19/64. Em 3 deles é o único papel: 06, 39 e 65, todos com uso livre, orientado ou não informado. O andaime pedagógico propriamente dito (dicas graduais ou perguntas que fazem o aluno pensar) aparece em 17/64 (01, 03, 05, 17, 18, 20, 22, 24, 28, 29, 41, 46, 50, 54, 55, 56, 66). O questionamento socrático é raro (7/64).

Há papéis que fogem do esquema "tutor × gerador". No 52 a LLM faz o papel de aluno e o estudante a ensina. No 24 ela simula membros de uma equipe de desenvolvimento. Em 8/64 ela gera exercícios ou material, e em vários desses casos o aluno nem conversa com ela (32, 42, 48, 49).

### Grau de restrição

| Grau (todos os braços com LLM) | n | % de N | artigos |
|---|---|---|---|
| restrito | 29 | 45,3% | 01, 03, 04, 17, 18, 19, 22, 23, 24, 26, 28, 29, 31, 32, 36, 40, 41, 43, 45, 46, 48, 51, 52, 54, 55, 56, 58, 62, 66 |
| orientado | 21 | 32,8% | 02, 05, 07, 12, 14, 15, 20, 25, 27, 33, 34, 38, 44, 46, 47, 50, 53, 60, 61, 63, 65 |
| livre | 9 | 14,1% | 05, 06, 07, 14, 16, 21, 27, 35, 59 |
| NÃO INFORMADO | 9 | 14,1% | 08, 09, 13, 37, 39, 49, 57, 64, 67 |
| NÃO SE APLICA | 1 | 1,6% | 42 |

A soma é 69: cinco artigos têm braços ou fases com graus diferentes (05, 07, 14, 27: orientado e livre; 46: restrito e orientado). Pelo grau **mais restrito** de cada artigo, que é a regra usada nos cruzamentos, ficam assim: restrito 29 (45,3%), orientado 20 (31,2%), livre 5 (7,8%: 06, 16, 21, 35, 59), NI 9 (14,1%), NSA 1.

O uso livre como condição principal é raro (5/64). Mas ele aparece como braço de comparação em mais estudos do que o campo mostra. Outros 5 artigos têm um grupo de base com ChatGPT livre que só está na `obs` (22, 24, 55, 58, 66), e o 17 compara com uma condição em que a LLM dá a solução direta. Somando tudo, 14/64 têm algum grupo com uso livre.

"Restrito" quase sempre quer dizer **ferramenta construída pelos autores**: prompt de sistema, botões fixos, RAG, bloqueio de cópia. Os 8 estudos de desenvolvimento de ferramenta são todos "restritos". Mas o rótulo esconde vazamentos. Em **9 dos 29** "restritos", a `obs` registra que a LLM entrega ou pode entregar código ou solução (01, 04, 26, 29, 31, 43, 51, 52, 66). Alguns exemplos: no 29 a 3ª dica é a solução completa; no 51 o pedido "fix the code" devolve o código corrigido; no 52 o código final submetido é o que a LLM gerou.

### O que restou ao aluno (lido na `obs` do Grau de restrição)

| O que restou ao aluno | n | % de N | artigos |
|---|---|---|---|
| Escreve todo o código; a LLM só orienta, explica ou dá feedback | 19 | 29,7% | 03, 18, 19, 22, 23, 24, 26, 28, 31, 36, 40, 41, 42, 44, 45, 54, 55, 62, 66 |
| Escreve o código e pede ajuda quando precisa; a LLM pode dar trechos ou correções | 19 | 29,7% | 01, 04, 12, 15, 16, 17, 20, 21, 25, 29, 33, 34, 43, 47, 50, 51, 56, 61, 63 |
| Revisa, integra ou corrige código gerado pela LLM | 8 | 12,5% | 02, 07, 38, 39, 49, 53, 60, 65 |
| Só formula pedidos, guia e verifica; o código final é da LLM | 2 | 3,1% | 27, 52 |
| Tarefa sem escrita de código (responde questões, estuda conceitos) | 4 | 6,2% | 32, 46, 48, 58 |
| Varia por aluno (uso livre: de escrever tudo a colar a resposta) | 8 | 12,5% | 05, 06, 14, 35, 57, 59, 64, 67 |
| Não descrito | 4 | 6,2% | 08, 09, 13, 37 |

Em **38/64 (59,4%)** o aluno continua autor do código. Metade desses (19) está em desenhos em que a LLM não deveria entregar código. Mesmo assim, em 3 deles a `obs` diz que às vezes entregou (26, 31, 66). Nos outros 19, a LLM pode dar trechos quando o aluno pede.

Em **10/64 (15,6%)** a autoria se inverte: a LLM escreve e o aluno revisa, integra, corrige (8) ou só guia e verifica (2). São desenhos que assumem a LLM como produtora de código e treinam o aluno a avaliá-lo: refatorar com ChatGPT e analisar o resultado (60), corrigir código gerado com erros (49), treinar *prompts* para gerar código (27), ensinar um "aluno simulado" que escreve o código (52).

Em 8/64 a divisão **varia por aluno**. São os estudos de uso livre ou naturalístico em que os autores relatam alunos que colam o enunciado e submetem a resposta (06, 35) ao lado de alunos que só pedem partes ou explicações.

### Forma de contato (dimensão extra)

| Contato | n | % de N | artigos |
|---|---|---|---|
| Uso direto quando o aluno quer (chat ou assistente no editor) | 47 | 73,4% | (ver CSV) |
| Acionamento sem conversa livre (botões, dicas ou relatório automáticos) | 8 | 12,5% | 17, 18, 22, 23, 31, 48, 54, 55 |
| Indireto: a LLM é usada pelo professor ou pela equipe, e o aluno recebe o artefato | 6 | 9,4% | 19, 29, 32, 42, 45, 49 |
| Não descrito | 3 | 4,7% | 08, 09, 37 |

Em 14/64 o aluno nunca conversa livremente com a LLM. Nesses casos, "divisão de trabalho" quer dizer outra coisa: a LLM trabalha nos bastidores (feedback em vídeo no 19, mensagens de erro pré-geradas no 45, questões no 32 e no 48).

## Cruzamentos

### Grau de restrição × papel (grau mais restrito; célula = nº de artigos)

| Papel | restrito (29) | orientado (20) | livre (5) | NI (9) | NSA (1) | total |
|---|---|---|---|---|---|---|
| Gerar a resposta/código | 6 | 9 | 2 | 2 | 0 | 19 |
| Dar dicas | 11 | 2 | 0 | 0 | 0 | 13 |
| Explicar | 13 | 15 | 2 | 1 | 0 | 31 |
| Questionar | 6 | 1 | 0 | 0 | 0 | 7 |
| Avaliar/feedback | 18 | 11 | 0 | 1 | 0 | 30 |
| Gerar exercícios/material | 5 | 1 | 0 | 1 | 1 | 8 |
| Assistente geral | 1 | 1 | 1 | 2 | 0 | 5 |
| Outro | 3 | 2 | 0 | 0 | 0 | 5 |
| NÃO INFORMADO | 0 | 1 | 1 | 4 | 0 | 6 |

Dar dicas (11/13) e questionar (6/7) quase só existem nos desenhos restritos. Gerar código se concentra no uso orientado (9/19): 05, 20, 25, 27, 34, 38, 53, 60, 65. Uma leitura possível é que "orientar" o uso, na maior parte desses estudos, quer dizer ensinar a pedir código bem, e não evitar que a LLM o escreva. Os 6 restritos que geram código (17, 29, 41, 51, 52, 56) o fazem de forma controlada: puzzle, dica final, tradução do pseudocódigo do aluno, aluno simulado.

### Grau de restrição × o que restou ao aluno

| O que restou | restrito | orientado | livre | NI | NSA | total |
|---|---|---|---|---|---|---|
| Escreve todo o código | 17 | 1 | 0 | 0 | 1 | 19 |
| Escreve e pede ajuda | 7 | 10 | 2 | 0 | 0 | 19 |
| Revisa código da LLM | 0 | 6 | 0 | 2 | 0 | 8 |
| Só guia e verifica | 1 | 1 | 0 | 0 | 0 | 2 |
| Sem escrita de código | 4 | 0 | 0 | 0 | 0 | 4 |
| Varia por aluno | 0 | 2 | 3 | 3 | 0 | 8 |
| Não descrito | 0 | 0 | 0 | 4 | 0 | 4 |

O grau prevê bem o que sobra ao aluno. No restrito, ele escreve tudo (17/29). No orientado, escreve e pede ajuda (10/20) ou revisa código da LLM (6/20). No livre, depende do aluno (3/5). Todos os casos de "revisa código da LLM" com grau conhecido são orientados (02, 07, 38, 53, 60, 65).

### Atividade × grau de restrição

| Atividade | restrito (29) | orientado (20) | livre (5) | NI (9) | NSA (1) |
|---|---|---|---|---|---|
| Compreensão do problema | 10 | 8 | 1 | 2 | 0 |
| Planejamento/decomposição | 11 | 8 | 0 | 0 | 0 |
| Escrita de código | 16 | 15 | 4 | 5 | 0 |
| Depuração | 23 | 13 | 3 | 4 | 0 |
| Teste | 4 | 1 | 1 | 0 | 0 |
| Explicação de código | 16 | 14 | 4 | 4 | 0 |
| Revisão/refatoração | 4 | 7 | 2 | 2 | 0 |
| Reflexão/metacognição | 11 | 3 | 0 | 0 | 0 |
| Outra | 10 | 5 | 1 | 3 | 1 |
| NÃO INFORMADO | 0 | 2 | 1 | 3 | 0 |

Com uso livre, a LLM entra na escrita (4/5) e nunca no planejamento nem na reflexão (0/5). Com uso restrito, a escrita mediada cai para 16/29, e a reflexão (11/29) e o planejamento (11/29) sobem. A reflexão mediada pela LLM é quase exclusiva das ferramentas restritas: 11 dos 14 casos.

### Grau × direção do resultado (QP4), só estudos com medida sem LLM

Base: os 14 estudos com natureza (a) na codificação da QP4, isto é, prova ou pós-teste feitos sem a ferramenta. **Contagem de votos, não peso de evidência.**

| Grau | n | positivo | misto | sem diferença | negativo | artigos |
|---|---|---|---|---|---|---|
| restrito | 6 | 4 | 0 | 2 | 0 | 17, 19, 22, 41, 48, 62 |
| orientado | 3 | 1 | 1 | 0 | 1 | 05, 12, 25 |
| livre | 3 | 1 | 1 | 1 | 0 | 16, 21, 59 |
| NÃO INFORMADO | 1 | 0 | 0 | 1 | 0 | 39 |
| NÃO SE APLICA | 1 | 1 | 0 | 0 | 0 | 42 |

Pelo que restou ao aluno, nessa mesma base: "escreve todo o código" tem 4 positivos e 1 sem diferença (19, 22, 41, 42, 62). "Escreve e pede ajuda" tem 2 positivos, 2 sem diferença e 1 negativo (12, 16, 17, 21, 25). "Varia por aluno" tem 2 mistos (05, 59). "Revisa código da LLM" tem 1 sem diferença (39).

A tendência vai na direção esperada: quando o aluno escreve tudo, mais resultados positivos sem a LLM. Mas a base é pequena e frágil. Dos 4 positivos restritos, o 41 não tem grupo de comparação (N = 19), o 22 tem comparador não descrito e o 48 não envolve escrita de código (a LLM gera as questões de um jogo). Só o 62 (N = 215) compara com um grupo sem LLM e mede escrita de código sem a ferramenta. Os dois restritos sem diferença (17, 19) pesam tanto quanto eles.

### Grau × direção geral (QP4, 55 estudos com avaliação)

| Grau | n | positivo | misto | sem dif. | negativo | NI | não positivos |
|---|---|---|---|---|---|---|---|
| restrito | 27 | 19 | 5 | 3 | 0 | 0 | 03, 17, 19, 26, 29, 40, 52, 58 |
| orientado | 16 | 7 | 3 | 3 | 2 | 1 | 05, 14, 15, 20, 25, 38, 53, 61 |
| livre | 4 | 1 | 2 | 1 | 0 | 0 | 21, 35, 59 |
| NI | 7 | 4 | 2 | 0 | 0 | 1 | 13, 39 |
| NSA | 1 | 1 | 0 | 0 | 0 | 0 | — |

Nesta base, os restritos têm mais resultados positivos (19/27, contra 7/16 dos orientados) e nenhum negativo. **Cautela:** a base mistura medidas com a LLM aberta e autorrelato (ver QP4). Além disso, o grau anda junto com o tipo de estudo. Todos os 8 estudos de desenvolvimento de ferramenta são restritos, e neles quem avalia é quem construiu a ferramenta. Os dois negativos (25, 61) são orientados e usam chat comercial.

### Comparações de grau dentro do mesmo estudo

São só 11 estudos que comparam graus diferentes no próprio desenho: 05, 07, 14, 27 e 46 (dois graus no valor); 22, 24, 55, 58 e 66 (grupo de base com LLM livre); 17 (grupo de base com solução direta). Em 7 deles, a direção geral codificada na QP4 é positiva para a condição mais restrita ou mais orientada (07, 22, 24, 27, 46, 55, 66). O 58 deu sem diferença, e no 17 a medida sem LLM também não mostrou diferença. O 05 e o 14 deram misto, mas não são comparações manipuladas. No 55, o comparador codificado na QP4 é "sem LLM", embora a `obs` cite um controle com ChatGPT livre. Na maioria desses 7, a medida foi feita com a LLM disponível ou em condição não informada (natureza B ou NI na QP4). Só o 22 mediu sem LLM, e seu comparador não está descrito.

## Achados principais

1. **A LLM entra mais no "fazer" do que no "pensar antes".** Depuração 43/64 (67,2%), escrita 40/64 (62,5%) e explicação de código 38/64 (59,4%), contra planejamento 19/64 (29,7%), reflexão 14/64 (21,9%) e teste 6/64 (9,4%). (Tabela de atividades; ex.: 06, 13, 35, 39, 65 para o perfil de assistente de código; 03, 41, 55 para o ciclo completo.)
2. **O aluno continua autor do código na maioria dos estudos.** 38/64 (59,4%): escreve tudo em 19 (03, 22, 41, 55, 62…) e escreve pedindo ajuda em 19 (01, 15, 21, 50…). A LLM é autora do código em 10/64 (02, 07, 27, 38, 39, 49, 52, 53, 60, 65).
3. **Explicar e corrigir são os papéis dominantes; o andaime pedagógico é minoria.** Explicar 31/64 e avaliar 30/64. Dicas ou questionamento em 17/64, o socrático em só 7/64 (03, 20, 41, 46, 54, 55, 56).
4. **O grau de restrição organiza a divisão de trabalho.** No restrito, o aluno escreve tudo em 17/29, e dicas e questionamento quase só existem aí (11/13 e 6/7). No orientado, a LLM gera código em 9/20 e o aluno revisa código da LLM em 6/20. No livre, a divisão varia por aluno em 3/5.
5. **"Restrito" não garante que a LLM não entregue código.** Em 9/29 restritos a `obs` registra entrega ou possível entrega de código ou solução (01, 04, 26, 29, 31, 43, 51, 52, 66).
6. **Um em cada cinco estudos não descreve bem como a LLM foi usada.** 13/64 (20,3%) têm algum dos três campos NI, e 4/64 não dizem nada sobre o que restou ao aluno (08, 09, 13, 37). Outros 15/64 só descrevem o uso pelo que os alunos relataram, não pelo desenho.
7. **Quanto mais o aluno escreve, mais resultados positivos sem a LLM, mas a evidência é fina.** Entre os 14 com medida sem LLM, "escreve todo o código" tem 4/5 positivos (19, 22, 41, 42, 62), contra 2/5 em "escreve e pede ajuda" (12, 16, 17, 21, 25) e 0/2 em "varia por aluno" (05, 59). Só o 62 sustenta isso com controle sem LLM e N grande.

## Casos que destoam

- **25 (orientado, N = 231):** o curso orientava pedir explicações e não depender demais. Mesmo assim, o uso mais frequente se associou a notas piores em provas feitas sem IA. É o único negativo com medida sem LLM. Mostra que orientar sem restringir não basta para proteger o aluno.
- **61 (orientado):** resultado negativo. Os alunos relatam que a LLM "gave me direct answers". O rótulo "orientado" pode ser lido como "livre" (ver Pontos a conferir).
- **17 e 19 (restritos, sem diferença sem LLM):** no 17, a solução virava puzzle de Parsons em vez de vir pronta, e não houve diferença no pós-teste sem ajuda em relação ao grupo com solução direta. No 19, o feedback gerado pela LLM não mudou o pós-teste em relação ao grupo sem LLM. Os dois contrariam a ideia de que restringir, por si só, melhora a aprendizagem.
- **58 (restrito, tutor por voz):** sem diferença contra o ChatGPT livre.
- **52 (restrito, mas a LLM é autora):** o aluno ensina um "aluno simulado", e o código submetido é o da LLM. Mostra que "restrito" e "o aluno escreve o código" não são a mesma coisa.
- **06 e 35 (livres):** a maioria dos alunos, ou parte deles, colou o enunciado e submeteu a resposta da LLM com poucas edições. São o retrato do que acontece sem desenho.
- **21 (livre, sem diferença em provas em papel):** o uso era livre, mas o curso protegeu a avaliação com tarefas difíceis de resolver pela LLM, defesa oral e provas em papel. Mostra que a restrição pode estar na avaliação, e não na ferramenta.
- **Uso indireto (19, 29, 32, 42, 45, 49):** o aluno nunca conversa com a LLM. Esses estudos entram na contagem de "uso de LLM", mas não dizem nada sobre a divisão de trabalho no ato de programar.

## Lacunas

- **Ninguém mede quanto tempo ou esforço vai para cada atividade.** É a pergunta original de Sena ("tempo escrevendo / debugando / lendo código / refatorando"). A extração registra em quais atividades a LLM entra, nunca a proporção. O 39 é o único que fala em tempo gasto, e a explicação ("integração/depuração do código gerado") é inferência dos autores.
- **Teste e revisão quase não aparecem.** Teste em 6/64, revisão/refatoração em 15/64. "Comparar e avaliar soluções", uma etapa citada no texto da QP5, não tem rótulo próprio no formulário. Aparece só de forma indireta (07, 50, 60).
- **A reflexão mediada pela LLM depende de ferramenta própria.** 11 dos 14 casos são restritos. Com chat comercial ela quase não ocorre.
- **A divisão real raramente é medida.** 15/64 a descrevem a partir de relatos ou logs, e poucos cruzam o perfil de uso com o desempenho (05, 25, 39, 50; ver QP7). Na maioria, a divisão de trabalho é a que o desenho previa, não a que de fato aconteceu.
- **Faltam comparações de grau dentro do mesmo estudo com medida sem LLM.** Das 11 comparações internas, só o 22 e o 17 medem sem a ferramenta.

## Ameaças e cautelas

- **"O que restou ao aluno", "forma de contato" e os subcódigos de papel são codificação de um único codificador** sobre texto livre (`obs`). As fronteiras mais discutíveis estão marcadas no script: entre "escreve tudo" e "escreve e pede ajuda" (04, 17, 21, 47), e entre "revisa" e "só supervisiona" (27, 65).
- **Os NI da QP5 são decisões da revisão humana** (regra "Uso da LLM pouco descrito", `categorias.md`: 51 itens nessa categoria, 29 OK, 21 NI, 1 NSA). Um critério mais tolerante com a inferência reduziria os 13 artigos com NI, mas misturaria o que o artigo diz com o que o extrator supôs.
- **O vocabulário de grau não é o do formulário.** O formulário previa "livre · guiado · restrito". Os extratores usaram "orientado" no lugar de "guiado" e chegaram a usar "substitutivo", que a revisão eliminou (49 passou de "substitutivo" a NI). A fronteira entre orientado e livre é frouxa: 12 e 61 foram classificados como orientados com pouca orientação descrita.
- **Grau mais restrito como regra de cruzamento.** Em 5 artigos com braços diferentes, o grau usado é o do braço mais restrito. Os grupos de base com uso livre que só estão na `obs` (17, 22, 24, 55, 58, 66) não mudam o grau do artigo.
- **Confusão entre grau e tipo de estudo.** Os 8 estudos de desenvolvimento de ferramenta são restritos e avaliados pelos próprios autores. Qualquer vantagem dos restritos na direção do resultado pode ser efeito desse viés.
- **Os cruzamentos com a QP4 herdam a codificação da QP4** (`QP4.py`, dicionário `C`) e são contagem de votos com bases muito pequenas (n de 1 a 6 por célula).

## Sugestões para o relatório

1. **Gráfico de barras horizontais das atividades** (eixo y: as 9 atividades e NI; eixo x: n de artigos). Separe por cor o "antes de escrever" (compreensão, planejamento), o "escrever/corrigir" (escrita, depuração, explicação) e o "depois" (teste, revisão, reflexão). Fonte: tabela de atividades. Mostra o achado 1 numa olhada.
2. **Mapa de calor grau × papel e grau × o que restou** (linhas: papel ou o que restou; colunas: restrito, orientado, livre, NI). Fonte: cruzamentos acima. É a figura central da QP5.
3. **Barra empilhada "quem escreve o código"** (aluno escreve tudo; aluno com ajuda; LLM escreve e aluno revisa; LLM escreve e aluno guia; varia; sem código; não descrito). Fonte: tabela "O que restou ao aluno".
4. **Quadro com os casos que destoam** (25, 61, 17, 19, 52, 06/35, 21), com grau, o que restou e o resultado.
5. **Ligações com outras QPs:**
   - QP2: a tarefa pedagógica (visão do professor) contra a atividade (visão do aluno). Ex.: tutoria na QP2 vira depuração e explicação na QP5.
   - QP4: grau × direção, com a ressalva da natureza da medida.
   - QP6: o uso orientado que ensina a pedir código (27, 38, 53, 65) conversa com a competência "colaboração com IA/*prompting*" e com a pergunta de Sena sobre o "engenheiro de *prompt*".
   - QP7: as ferramentas restritas são, na prática, a mitigação implementada contra a dependência. O caso 25 é o principal dado sobre dependência em uso orientado.

## Pontos a conferir

| Artigo | Campo | Problema |
|---|---|---|
| 14 | Grau de restrição | O valor diz "orientado (Estudo 1); livre (Estudo 2)", mas a `obs` começa com "Estudo 1: uso livre, sem restrição" e só depois cita a "leve orientação". |
| 19, 29, 32, 45 × 42 × 49 | Grau de restrição | A LLM não é usada pelo aluno em nenhum deles. O 42 recebeu NÃO SE APLICA, o 49 NÃO INFORMADO, e 19, 29, 32 e 45 ficaram "restrito". A regra de `categorias.md` ("LLM não usada pelo aluno: NÃO SE APLICA") não foi aplicada de modo uniforme. |
| 23 | Atividade, Papel, Grau | A viabilidade aponta que, pela regra, a QP5 seria N ("atividade e papel apenas inferíveis; restrição de uso ausente"). A extração tem os três campos OK (grau "restrito"). |
| 37 | Papel da LLM | O papel ficou OK com descrição genérica ("learning support", "AI-driven adaptive feedback"), enquanto atividade e grau viraram NI. Pela mesma regra, o papel talvez devesse ser NI. |
| 02, 12 | Atividade do aprendiz | A atividade é NI, mas a `obs` do grau descreve com detalhe o que o aluno fazia: no 02, executar e modificar o código, perguntar à IA e justificar; no 12, formular perguntas e interpretar respostas. |
| 12, 61 | Grau de restrição | "Orientado" com pouca orientação descrita. No 12 a única restrição é a mediação do professor (valor anterior: "livre"). No 61 a `obs` admite que "pode ser lido como livre". |
| 01, 04, 26, 29, 31, 43, 51, 52, 66 | Grau de restrição | "Restrito", mas a `obs` registra que a LLM entrega ou pode entregar código ou solução. Vale decidir se o rótulo se mantém ou se recebe uma nota. |
| 17, 22, 24, 55, 58, 66 | Grau de restrição | O grupo de comparação com LLM livre (ou com solução direta, no 17) só aparece na `obs`. O valor registra apenas o braço experimental. |
| 55 | Grau de restrição × QP4 | A `obs` do grau diz que "a Tabela 2 menciona controle com ChatGPT de uso livre", mas a codificação da QP4 trata o comparador como condição sem LLM. |
| 39 | Atividade × Grau | A atividade só tem "escrita de código" (as outras foram removidas por serem inferência dos autores), mas a `obs` do grau diz que restava ao aluno "verificar, integrar e depurar" o código gerado. |
