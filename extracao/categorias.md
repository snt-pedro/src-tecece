# Categorias de problemas da revisão humana (lotes 1, 2 e 3)

Contagem dos campos marcados AMBÍGUO ou INCOMPLETO nos 64 artigos extraídos, agrupados pela causa do problema. Cada item foi atribuído a uma única categoria, pelo campo em que aparece. Todos os 291 itens foram resolvidos em 05/11/2026; o detalhe item a item está em `_resolucao-revisao.md` e no bloco `revisao` de cada campo nos JSONs.

| Categoria | Lotes 1+2 | Lote 3 | Total | Exemplos (lote 3) | Resultado |
| --- | ---: | ---: | ---: | --- | --- |
| Uso da LLM pouco descrito (atividade, papel, tarefa, grau de restrição) | 38 | 13 | 51 | 27, 49, 57, 59 | OK 29; NÃO INFORMADO 21; NÃO SE APLICA 1 |
| Fronteira das definições de Sim/Não (impacto, dependência) | 18 | 17 | 35 | 25, 29, 31, 36 | OK 35 |
| Competência-alvo genérica ou não especificada | 22 | 11 | 33 | 25, 29, 31, 50 | OK 4; NÃO INFORMADO 29 |
| Rótulo dos autores diferente do desenho (tipo de estudo) | 18 | 14 | 32 | 25, 27, 29, 31 | OK 27; NÃO INFORMADO 5 |
| Silêncio sobre as condições da medida (acesso à LLM no pós-teste) | 21 | 8 | 29 | 27, 31, 45, 53 | OK 13; NÃO INFORMADO 16 |
| Fatores prévios usados só como controle; efeito diferencial sem resposta | 18 | 6 | 24 | 31, 36, 54, 63 | OK 12; NÃO INFORMADO 7; NÃO SE APLICA 5 |
| Ferramenta ou versão não identificada, ou citada só como exemplo | 14 | 10 | 24 | 25, 49, 53, 55 | OK 11; NÃO INFORMADO 13 |
| Inconsistências internas e dados parciais (resultados, benefícios, limitações, retenção) | 13 | 6 | 19 | 45, 55, 57, 59 | OK 18; NÃO INFORMADO 1 |
| Mudança “efetivada” × “recomendada”, ou não motivada pela LLM | 9 | 7 | 16 | 25, 36, 49, 57 | OK 10; NÃO INFORMADO 6 |
| Contexto incompleto (duração, N por fase) ou com números divergentes | 9 | 5 | 14 | 29, 31, 59, 61 | OK 14 |
| Mapeamento do nível de ensino | 5 | 5 | 10 | 36, 50, 53, 55 | OK 9; NÃO INFORMADO 1 |
| Identificação (data de publicação, ordem dos nomes) | 2 | 2 | 4 | 50, 62 | OK 3; NÃO INFORMADO 1 |
| **Total** | **187** | **104** | **291** | | |

## Regras de resolução

- **Uso da LLM pouco descrito (atividade, papel, tarefa, grau de restrição)**: O que o artigo descreve fica (OK); o que foi inferido pelo extrator vira NÃO INFORMADO. LLM não usada pelo aluno: NÃO SE APLICA.
- **Fronteira das definições de Sim/Não (impacto, dependência)**: Avaliação de impacto: mantido o enquadramento dos autores; a natureza da medida (correlacional, com LLM disponível, autorrelato) fica em obs. Dependência: Sim quando o artigo cita dependência excessiva, atalhos cognitivos ou perda de habilidade, mesmo só como risco ou motivação; Não só quando o tema nem é mencionado. O valor marca [analisada] (há análise nos resultados) ou [citada] (só menção).
- **Competência-alvo genérica ou não especificada**: Competência genérica (“aprendizagem geral de programação”) vira NÃO INFORMADO; competência declarada pelos autores fica, mesmo sem medida própria.
- **Rótulo dos autores diferente do desenho (tipo de estudo)**: Vale a autodeclaração dos autores. Sem autodeclaração: NÃO INFORMADO. Se declaram desenho e abordagem (ex.: “mixed-methods quasi-experimental”), usa-se o desenho. “Pilot study” vira “outro (estudo piloto)”. Artigos que se apresentam como sistema/ferramenta mantêm “estudo de desenvolvimento de ferramenta com avaliação”.
- **Silêncio sobre as condições da medida (acesso à LLM no pós-teste)**: Se o artigo não diz se o aluno tinha acesso à LLM na medida: NÃO INFORMADO. Fica Sim/Não só quando as condições são claras (aluno sem LLM no desenho, prova declarada sem ferramenta, ou nenhuma medida sem LLM).
- **Fatores prévios usados só como controle; efeito diferencial sem resposta**: Covariável na análise conta como fator analisado; uso só para equilibrar grupos ou checar linha de base = “Nenhum”. Efeito diferencial: fatores analisados sem relato de diferença = NÃO INFORMADO; sem fatores = NÃO SE APLICA.
- **Ferramenta ou versão não identificada, ou citada só como exemplo**: Ferramenta ou versão não nomeada, ou citada só como exemplo: NÃO INFORMADO. Versão parcial: registrada por ferramenta, com NÃO INFORMADO onde falta.
- **Inconsistências internas e dados parciais (resultados, benefícios, limitações, retenção)**: Valem os números das tabelas/seção de resultados; divergências do artigo ficam em obs. Direção ou intervalo não declarados: NÃO INFORMADO.
- **Mudança “efetivada” × “recomendada”, ou não motivada pela LLM**: Só recomendação: [recomendada]. Mudança que os autores não atribuem à LLM, ou que é parte do desenho da pesquisa: NÃO INFORMADO. Aplicação incerta: [recomendada].
- **Contexto incompleto (duração, N por fase) ou com números divergentes**: Partes ausentes ficam como NÃO INFORMADO no próprio valor; divergências do artigo ficam em obs.
- **Mapeamento do nível de ensino**: Mapeamento pela série/idade (LDB); “university” → graduação; sem série nem idade: NÃO INFORMADO.
- **Identificação (data de publicação, ordem dos nomes)**: Ano do volume/fascículo (regra já dominante no corpus); sem data no artigo: NÃO INFORMADO. Nomes na ordem dada pela editora.

A regra de dependência vale para os 64 artigos: 54 Sim ([analisada] 12, [citada] 42) e 10 Não (08, 19, 23, 31, 32, 44, 45, 48, 60, 66).

Regra geral: na dúvida, o campo fica como NÃO INFORMADO (não foi possível encontrar no texto).
