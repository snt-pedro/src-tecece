# Resolução dos itens de revisão humana (05/11/2026)

Obs.: a regra de dependência foi revista depois — vale para os 64 artigos, não só para os itens da revisão: 54 ficam Sim ([analisada] 12, [citada] 42) e 10 ficam Não (08, 19, 23, 31, 32, 44, 45, 48, 60, 66), por não mencionarem o tema.

Todos os campos AMBÍGUO/INCOMPLETO dos lotes 1, 2 e 3 (291 itens). Para cada item: estado anterior → novo estado e valor. O valor anterior completo fica no bloco `revisao` do campo, no JSON do artigo.

## Uso da LLM pouco descrito (atividade, papel, tarefa, grau de restrição) (51)

Regra: O que o artigo descreve fica (OK); o que foi inferido pelo extrator vira NÃO INFORMADO. LLM não usada pelo aluno: NÃO SE APLICA.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 02 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 08 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 12 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 13 | Atividade do aprendiz mediada | AMBÍGUO | OK | escrita de código; depuração (segundo a percepção dos alunos) |
| 17 | Atividade do aprendiz mediada | AMBÍGUO | OK | depuração; escrita de código; compreensão do problema/solução (leitura e ordenação de blocos) |
| 19 | Atividade do aprendiz mediada | AMBÍGUO | OK | revisão/refatoração; depuração; reflexão/metacognição |
| 33 | Atividade do aprendiz mediada | AMBÍGUO | OK | explicação/compreensão de código |
| 37 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 39 | Atividade do aprendiz mediada | AMBÍGUO | OK | escrita de código |
| 42 | Atividade do aprendiz mediada | AMBÍGUO | OK | outra — a LLM não interage com o aluno; atua na autoria de materiais (textos explicativos e enunciados de exercícios) usados pelos alunos para compreender co... |
| 44 | Atividade do aprendiz mediada | AMBÍGUO | OK | explicação/compreensão de código; reflexão/metacognição; outra (prática com questões geradas pela LLM; geração de diálogos/textos para animações em Scratch) |
| 46 | Atividade do aprendiz mediada | AMBÍGUO | OK | compreensão do problema; explicação/compreensão de código; depuração; revisão/refatoração; reflexão/metacognição |
| 49 | Atividade do aprendiz mediada | AMBÍGUO | OK | depuração; explicação/compreensão de código (Estudo 2); Estudo 1: NÃO INFORMADO |
| 59 | Atividade do aprendiz mediada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 01 | Grau de restrição | AMBÍGUO | OK | restrito |
| 02 | Grau de restrição | AMBÍGUO | OK | orientado |
| 08 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 12 | Grau de restrição | AMBÍGUO | OK | orientado |
| 13 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 14 | Grau de restrição | AMBÍGUO | OK | orientado (Estudo 1); livre (Estudo 2) |
| 16 | Grau de restrição | AMBÍGUO | OK | livre |
| 21 | Grau de restrição | AMBÍGUO | OK | livre |
| 27 | Grau de restrição | AMBÍGUO | OK | orientado (G3); livre (G2) |
| 39 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 42 | Grau de restrição | AMBÍGUO | NÃO SE APLICA | NÃO SE APLICA |
| 43 | Grau de restrição | AMBÍGUO | OK | restrito |
| 46 | Grau de restrição | AMBÍGUO | OK | restrito (Grupo B); orientado (Grupo A) |
| 49 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 51 | Grau de restrição | AMBÍGUO | OK | restrito |
| 57 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 60 | Grau de restrição | AMBÍGUO | OK | orientado |
| 61 | Grau de restrição | AMBÍGUO | OK | orientado |
| 63 | Grau de restrição | AMBÍGUO | OK | orientado |
| 64 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 67 | Grau de restrição | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 02 | Papel da LLM | AMBÍGUO | OK | Mediador cognitivo / colaborador ("cognitive mediator"); ferramenta de baixo código que entrega resultado imediato (análise de sentimentos pré-configurada); ... |
| 07 | Papel da LLM | AMBÍGUO | OK | Assistente de programação sob demanda (ChatGPT) usado como andaime cognitivo/par de diálogo, com roteiro Plan-Monitor-Reflect no grupo experimental |
| 08 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 13 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 14 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 37 | Papel da LLM | AMBÍGUO | OK | apoio à aprendizagem com feedback adaptativo (“learning support”, “AI-driven adaptive feedback”) |
| 59 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 64 | Papel da LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 02 | Tarefa pedagógica | AMBÍGUO | OK | análise de sentimentos de avaliações de e-commerce como caso de ensino (execução de código pronto/mínimo); apoio a estudantes iniciantes na execução de códig... |
| 08 | Tarefa pedagógica | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Tarefa pedagógica | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 13 | Tarefa pedagógica | AMBÍGUO | OK | Apoio à escrita de código em tarefas de laboratório de C (funções e estruturas) |
| 37 | Tarefa pedagógica | INCOMPLETO | OK | apoio à realização de tarefas de programação (explicações e exemplos sob demanda); sugestão de conteúdos/materiais de estudo; apoio à construção de mapas de ... |
| 59 | Tarefa pedagógica | AMBÍGUO | OK | Apoio de uso livre às tarefas de casa de programação (tarefas específicas não informadas) |

## Fronteira das definições de Sim/Não (impacto, dependência) (35)

Regra: Avaliação de impacto: mantido o enquadramento dos autores; a natureza da medida (correlacional, com LLM disponível, autorrelato) fica em obs. Dependência: Sim quando o artigo cita dependência excessiva, atalhos cognitivos ou perda de habilidade, mesmo só como risco ou motivação; Não só quando o tema nem é mencionado. O valor marca [analisada] (há análise nos resultados) ou [citada] (só menção).

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 05 | Avaliação de impacto | AMBÍGUO | OK | Sim — pós-teste de múltipla escolha após cada sessão (desempenho por perfil de interação), sem comparação do efeito do ChatGPT versus condição sem ChatGPT |
| 18 | Avaliação de impacto | AMBÍGUO | OK | Sim — pré e pós-teste de HOTS (pensamento crítico, resolução de problemas, criatividade) |
| 20 | Avaliação de impacto | AMBÍGUO | OK | Sim — avaliação do efeito em competências cognitivas (4Cs) por pré e pós-questionário |
| 25 | Avaliação de impacto | AMBÍGUO | OK | Sim — relação (correlacional) entre frequência/utilidade percebida do uso de IA e as notas em provas de programação, exame e total do curso |
| 31 | Avaliação de impacto | AMBÍGUO | OK | Sim — desempenho na prática de programação comparado entre três grupos a partir dos logs de submissão |
| 32 | Avaliação de impacto | AMBÍGUO | OK | Sim |
| 34 | Avaliação de impacto | AMBÍGUO | OK | Sim — duas avaliações práticas de programação em Java aplicadas a ambos os grupos para medir compreensão e resolução de problemas, mas sem resultados apresen... |
| 37 | Avaliação de impacto | AMBÍGUO | OK | Sim — desempenho em tarefas semanais de programação pontuadas por rubrica, comparado entre ferramentas e encontros |
| 38 | Avaliação de impacto | AMBÍGUO | OK | Sim — relação entre uso de código gerado por IA e desempenho (notas dos trabalhos e avaliações somativas de leitura e escrita de código) |
| 40 | Avaliação de impacto | AMBÍGUO | OK | Sim — associação entre trajetórias de busca de ajuda e eficiência no desafio de programação seguinte |
| 47 | Avaliação de impacto | AMBÍGUO | OK | Sim — notas do projeto (modelagem FSP e implementação Java) avaliadas por critérios ABET, com ChatGPT disponível e sem grupo controle |
| 49 | Avaliação de impacto | AMBÍGUO | OK | Não — o estudo não avaliou o efeito do uso da LLM na aprendizagem; o Estudo 1 mede percepções e o Estudo 2 compara o desempenho em provas na correção de códi... |
| 50 | Avaliação de impacto | AMBÍGUO | OK | Sim — desempenho (pontuação) e tempo de programação na tarefa comparados entre grupo com Chat GLM e grupo sem |
| 51 | Avaliação de impacto | AMBÍGUO | OK | Não — avaliaram frequência e tipo de pedidos de ajuda e a proporção de alunos que relataram erros não resolvidos no feedback semanal, não a aprendizagem |
| 53 | Avaliação de impacto | AMBÍGUO | OK | Sim — desempenho nos exercícios de programação comparado entre grupos (ChatGPT-4, Copilot, ambos) |
| 56 | Avaliação de impacto | AMBÍGUO | OK | Sim — qualidade de código/PC nos projetos (Dr.Scratch), avaliação de especialistas e escala de habilidades de PC pré/pós em 3 alunos |
| 57 | Avaliação de impacto | AMBÍGUO | OK | Sim — associação entre padrões de uso de GenAI, conhecimento prévio e resultado no exame final |
| 64 | Avaliação de impacto | AMBÍGUO | OK | Sim — comparação da taxa de sucesso (aprovação) das disciplinas antes e depois da popularização dos LLMs |
| 65 | Avaliação de impacto | AMBÍGUO | OK | Sim — desempenho na resolução de problemas (corretude e tempo) com vs. sem Copilot |
| 66 | Avaliação de impacto | AMBÍGUO | OK | Sim |
| 06 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — sobredependência é discutida, mas não foi medida diretamente |
| 07 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — mencionada no texto, sem medida própria (ver obs) |
| 21 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — risco citado, mas não medido como objetivo; examinou-se apenas se alunos usariam o ChatGPT sem hesitação (frequência de uso) |
| 22 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — análise do uso na condição baseline (cópia de respostas) e da confiança nos erros do sistema |
| 26 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — mencionada no texto, sem medida própria (ver obs) |
| 29 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — por meio da segmentação pela frequência de uso do PyTutor (mediana 56 usos) na análise do pós-teste |
| 34 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — mencionada no texto, sem medida própria (ver obs) |
| 36 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — inferida da análise de frequência e sequência de comportamentos (perguntar/ler respostas da GenAI × depurar/executar) |
| 38 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — frequência de uso (reliance) de código gerado por IA e sua relação com ano, curso e proficiência prévia |
| 46 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — apenas percepção de preocupação com dependência excessiva no questionário |
| 49 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — só a percepção dos alunos sobre o risco de dependência foi medida (item 14 do questionário), não a dependência em si |
| 50 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — mencionada no texto, sem medida própria (ver obs) |
| 55 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — análise de logs da frequência de pedidos de solução e de prompts de processo/metacognitivos |
| 57 | Dependência investigada | AMBÍGUO | OK | Sim [citada] — mencionada como risco nas conclusões; o padrão de uso 'gerar soluções sem rastreá-las' foi registrado |
| 63 | Dependência investigada | AMBÍGUO | OK | Sim [analisada] — surgiu como tema ('Dependency Challenges') na análise temática das entrevistas |

## Competência-alvo genérica ou não especificada (33)

Regra: Competência genérica (“aprendizagem geral de programação”) vira NÃO INFORMADO; competência declarada pelos autores fica, mesmo sem medida própria.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 02 | Competência-alvo | AMBÍGUO | OK | pensamento computacional; confiança/sensação de realização em programação; colaboração com a GenAI e pensamento crítico |
| 05 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 06 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 08 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 12 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 13 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 16 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 17 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 21 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 23 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 25 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 28 | Competência-alvo | AMBÍGUO | OK | resolução de problemas independente |
| 29 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 31 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 32 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 33 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 34 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 37 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 39 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 40 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 42 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 44 | Competência-alvo | AMBÍGUO | OK | autoeficácia em programação; redução da carga cognitiva |
| 48 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 50 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 51 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 53 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 57 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 59 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 61 | Competência-alvo | AMBÍGUO | OK | desempenho em programação; experiência de fluxo; autoeficácia |
| 64 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 65 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 67 | Competência-alvo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |

## Rótulo dos autores diferente do desenho (tipo de estudo) (32)

Regra: Vale a autodeclaração dos autores. Sem autodeclaração: NÃO INFORMADO. Se declaram desenho e abordagem (ex.: “mixed-methods quasi-experimental”), usa-se o desenho. “Pilot study” vira “outro (estudo piloto)”. Artigos que se apresentam como sistema/ferramenta mantêm “estudo de desenvolvimento de ferramenta com avaliação”.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 02 | Tipo de estudo | AMBÍGUO | OK | outro (estudo piloto) |
| 03 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 04 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 08 | Tipo de estudo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Tipo de estudo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 14 | Tipo de estudo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 16 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 24 | Tipo de estudo | AMBÍGUO | OK | estudo de desenvolvimento de ferramenta com avaliação |
| 25 | Tipo de estudo | AMBÍGUO | OK | métodos mistos |
| 26 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 27 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 28 | Tipo de estudo | AMBÍGUO | OK | outro (estudo piloto) |
| 29 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 31 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 34 | Tipo de estudo | AMBÍGUO | OK | outro (estudo comparativo) |
| 38 | Tipo de estudo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 39 | Tipo de estudo | AMBÍGUO | OK | métodos mistos |
| 41 | Tipo de estudo | AMBÍGUO | OK | outro (estudo piloto intra-sujeitos) |
| 42 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 46 | Tipo de estudo | AMBÍGUO | OK | estudo de caso |
| 49 | Tipo de estudo | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 50 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 51 | Tipo de estudo | AMBÍGUO | OK | estudo de desenvolvimento de ferramenta com avaliação |
| 52 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 55 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 58 | Tipo de estudo | AMBÍGUO | OK | outro (estudo piloto formativo controlado) |
| 60 | Tipo de estudo | AMBÍGUO | OK | relato de experiência |
| 62 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 63 | Tipo de estudo | AMBÍGUO | OK | quase-experimento |
| 64 | Tipo de estudo | AMBÍGUO | OK | estudo observacional/exploratório |
| 65 | Tipo de estudo | AMBÍGUO | OK | experimento |
| 66 | Tipo de estudo | AMBÍGUO | OK | estudo de desenvolvimento de ferramenta com avaliação |

## Silêncio sobre as condições da medida (acesso à LLM no pós-teste) (29)

Regra: Se o artigo não diz se o aluno tinha acesso à LLM na medida: NÃO INFORMADO. Fica Sim/Não só quando as condições são claras (aluno sem LLM no desenho, prova declarada sem ferramenta, ou nenhuma medida sem LLM).

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 01 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 04 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — avaliação final com o assistente de IA desativado; as notas dessa avaliação não são reportadas separadamente das tarefas de simulação |
| 07 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 08 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 09 | Desempenho medido sem LLM | AMBÍGUO | OK | Não — as notas dos alunos nas tarefas e a autoavaliação não foram relacionadas ao uso/ausência da LLM |
| 12 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — pós-teste e tarefas de programação avaliados individualmente, sem materiais de referência ou ajuda externa; turmas de controle sem ChatGPT |
| 16 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — os quizzes de fim de módulo foram feitos sem assistência do ChatGPT; o grupo ChatGPT superou os demais |
| 18 | Desempenho medido sem LLM | AMBÍGUO | OK | Não — pós-teste é escala Likert autorrelatada de HOTS; o CG não usou LLM, mas a medida é de percepção |
| 19 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — o pós-teste de conhecimento (questionário e cinco questões de múltipla escolha) e a nota do produto de programação foram aplicados aos dois grupos; o g... |
| 23 | Desempenho medido sem LLM | AMBÍGUO | OK | Não |
| 24 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 26 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 27 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 31 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — grupo A (modo adaptativo, sem GenAI) teve as mesmas medidas de log; teve menos submissões corretas (68,59%) e mais erradas e sem lógica que os grupos c... |
| 32 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 33 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 34 | Desempenho medido sem LLM | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 37 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 40 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 42 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — os alunos não usaram LLM diretamente; pré e pós-testes de múltipla escolha aplicados a todos, e grupo de controle sem COVIA (sem conteúdo gerado por Ge... |
| 44 | Desempenho medido sem LLM | AMBÍGUO | OK | Não |
| 45 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 48 | Desempenho medido sem LLM | AMBÍGUO | OK | Sim — pós-teste computadorizado aplicado a ambos os grupos, fora do GBPLS; o grupo controle não usou a LLM. Resultado: vantagem do grupo experimental condici... |
| 51 | Desempenho medido sem LLM | AMBÍGUO | OK | Não |
| 53 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 54 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 55 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 58 | Desempenho medido sem LLM | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 64 | Desempenho medido sem LLM | AMBÍGUO | OK | Não |

## Fatores prévios usados só como controle; efeito diferencial sem resposta (24)

Regra: Covariável na análise conta como fator analisado; uso só para equilibrar grupos ou checar linha de base = “Nenhum”. Efeito diferencial: fatores analisados sem relato de diferença = NÃO INFORMADO; sem fatores = NÃO SE APLICA.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 03 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 07 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 12 | Efeito diferencial reportado | INCOMPLETO | NÃO SE APLICA | NÃO SE APLICA |
| 13 | Efeito diferencial reportado | INCOMPLETO | NÃO SE APLICA | NÃO SE APLICA |
| 14 | Efeito diferencial reportado | AMBÍGUO | NÃO SE APLICA | NÃO SE APLICA |
| 18 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 19 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 28 | Efeito diferencial reportado | INCOMPLETO | NÃO SE APLICA | NÃO SE APLICA |
| 36 | Efeito diferencial reportado | AMBÍGUO | NÃO SE APLICA | NÃO SE APLICA |
| 51 | Efeito diferencial reportado | AMBÍGUO | OK | Alunos do Curso A (menos proficientes, segundo os autores) pediram mais ajuda dos tipos 'Error' e 'FIX'; alunos do Curso D (mais proficientes) pediram mais '... |
| 52 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 54 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 63 | Efeito diferencial reportado | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 12 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 13 | Fatores do estudante analisados | INCOMPLETO | OK | Nenhum |
| 14 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 16 | Fatores do estudante analisados | INCOMPLETO | OK | Nenhum |
| 28 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 31 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 36 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 42 | Fatores do estudante analisados | AMBÍGUO | OK | Nenhum |
| 51 | Fatores do estudante analisados | AMBÍGUO | OK | proficiência prévia em Python (inferida pelo curso/ano: Curso A, 2º ano × Curso D, 3º ano) |
| 52 | Fatores do estudante analisados | AMBÍGUO | OK | conhecimento prévio (pré-teste) usado como covariável na ANCOVA |
| 63 | Fatores do estudante analisados | AMBÍGUO | OK | Engajamento prévio (pré-teste SEI) usado como covariável no ANCOVA; nível de engajamento pós-teste usado para estratificar entrevistados |

## Ferramenta ou versão não identificada, ou citada só como exemplo (24)

Regra: Ferramenta ou versão não nomeada, ou citada só como exemplo: NÃO INFORMADO. Versão parcial: registrada por ferramenta, com NÃO INFORMADO onde falta.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 01 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 02 | LLM utilizada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 08 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 23 | LLM utilizada | AMBÍGUO | OK | Modelo próprio (modelo de compreensão de código baseado em Transformer e modelo de linguagem pré-treinado para geração de feedback) |
| 25 | LLM utilizada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 37 | LLM utilizada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 38 | LLM utilizada | AMBÍGUO | OK | ChatGPT |
| 46 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 49 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 55 | LLM utilizada | AMBÍGUO | OK | ChatGPT (condição “Freeform”, Tabela 2); modelo do GAIDCS: NÃO INFORMADO (GPT-4 citado só como exemplo) |
| 57 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 63 | LLM utilizada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 17 | Versão ou variante | INCOMPLETO | OK | GPT-4 |
| 21 | Versão ou variante | AMBÍGUO | OK | GPT-3.5 |
| 22 | Versão ou variante | INCOMPLETO | OK | GPT-4o (DBox; temperatura 0.8); ChatGPT e Copilot (baseline): NÃO INFORMADO |
| 24 | Versão ou variante | INCOMPLETO | OK | gpt-4o (DevCoach); ChatGPT (baseline): NÃO INFORMADO |
| 32 | Versão ou variante | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 33 | Versão ou variante | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 38 | Versão ou variante | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 53 | Versão ou variante | INCOMPLETO | OK | ChatGPT-4 (GPT-4); Microsoft Copilot: NÃO INFORMADO |
| 55 | Versão ou variante | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |
| 58 | Versão ou variante | INCOMPLETO | OK | gpt-5-mini; gpt-5; ChatGPT (baseline): NÃO INFORMADO |
| 60 | Versão ou variante | INCOMPLETO | OK | ChatGPT: versão gratuita (3.5); Copilot e Bard: NÃO INFORMADO |
| 66 | Versão ou variante | INCOMPLETO | OK | GPT-3.5 Turbo (com fine-tuning); GPT-4; LLM do grupo controle: NÃO INFORMADO |

## Inconsistências internas e dados parciais (resultados, benefícios, limitações, retenção) (19)

Regra: Valem os números das tabelas/seção de resultados; divergências do artigo ficam em obs. Direção ou intervalo não declarados: NÃO INFORMADO.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 09 | Benefícios reportados | AMBÍGUO | OK | [percebido] melhora autorrelatada do conhecimento em programação ao longo do curso (mediana 2 para 3; média 2,2 para 3,04), sem ser atribuída especificamente... |
| 34 | Benefícios reportados | INCOMPLETO | OK | [percebido] maior usabilidade percebida (SUS preliminar: experimental M=78,5, DP=10,2 vs controle M=65,4, DP=12,6); [percebido] clareza das explicações e uti... |
| 37 | Benefícios reportados | AMBÍGUO | OK | [medido] nota total média maior com IA generativa (80,6) do que com Mytelemap (76,8), p<0,001, d=0,77; [medido] melhor qualidade de código (Cqu 3,98 vs 3,72)... |
| 57 | Benefícios reportados | INCOMPLETO | OK | [percebido pelos autores] a maioria das tarefas pode ser resolvida pelo ChatGPT e o feedback gerado para erros é excelente; [medido, associação] estudantes q... |
| 09 | Limitações reportadas | INCOMPLETO | OK | [LLM] desempenho inferior em tarefas complexas (Tarefa 2: código não compilou, 11/23, percentil 25); [LLM] pode induzir iniciantes ao erro; [estudantes] risc... |
| 32 | Limitações reportadas | INCOMPLETO | OK | [LLM] imprecisões nas questões geradas (60% dos instrutores relataram); [LLM] suporte limitado a tipos de questões complexas (70% gostariam de mais suporte);... |
| 55 | Limitações reportadas | INCOMPLETO | OK | [LLM] uso não estruturado leva a dependência excessiva e copiar-colar de código, contornando o esforço cognitivo; [LLM] uso livre de IA teve efeito negativo/... |
| 12 | Resultados reportados | INCOMPLETO | OK | Direção: positivo. Médias (Fig. 3): CC1Mb 6,98; CC1Md 7,21; CC1Ma 6,54; CC1Mc 6,57. Melhora pré-pós significativa em ambos os grupos (p ≤ 0,05); pós-teste de... |
| 16 | Resultados reportados | AMBÍGUO | OK | Direção: positivo. ChatGPT: β=0,7 (EP 0,087; t=8,011; p<0,001); Stack Overflow: β=0,486 (EP 0,285; t=2,386; p<0,05); Etapa: 0,182 (t=4,647). ANOVA: ChatGPT F... |
| 34 | Resultados reportados | INCOMPLETO | OK | misto/inconclusivo — desempenho de aprendizagem não reportado (análise pendente); apenas dados preliminares de percepção: SUS experimental M=78,5 (DP=10,2) v... |
| 35 | Resultados reportados | AMBÍGUO | OK | misto — Desempenho (média de testes aprovados de 500): iniciante c/ ChatGPT 410,7; iniciante s/ ChatGPT 80,7 (diferença significativa, p = 0,015); intermediá... |
| 39 | Resultados reportados | AMBÍGUO | OK | misto — Tarefas: MSR 0,803 (SD=0,094; n=2352) com IA × 0,644 (SD=0,179; n=1172) sem IA, p < .01 (positivo). Tempo: TtC 0,855 (SD=0,109) × 0,872 (SD=0,131), r... |
| 43 | Resultados reportados | AMBÍGUO | OK | positivo (com resultados mistos nas subdimensões). Pré-teste equivalente (F=0,341; p=0,712; médias 59,75/60,06/58,64). Desempenho no pós-teste: F=13,1, p<0,0... |
| 45 | Resultados reportados | INCOMPLETO | OK | positivo — erros totais: controle M=18,633 (DP=11,879) vs experimental M=10,289 (DP=8,153), t=3,839, p<0,001; compilação: 11,980 vs 7,378, t=2,418, p=0,018; ... |
| 47 | Resultados reportados | AMBÍGUO | OK | positivo (segundo o autor) — N=27; modelagem: 19 alunos (67%) com 90–100 e 3 (19%) com 80–89, total 81% ≥80; implementação: 21 alunos com 90–100, 81% ≥80; cr... |
| 55 | Resultados reportados | AMBÍGUO | OK | positivo — Pós-teste (de 100): experimental 82.3 (decomposição), 78.9 (lógica algorítmica), 76.5 (depuração) vs controle 58.7, 55.1, 51.2; pré-testes: experi... |
| 57 | Resultados reportados | AMBÍGUO | OK | Direção: NÃO INFORMADO (os autores não rotulam a direção) — Padrão (1) gerar soluções sem rastrear: 2 estudantes, nenhum aprovado; (5) não usar GenAI: 37 est... |
| 59 | Resultados reportados | AMBÍGUO | OK | Iniciantes: negativo nas provas — intermediária 5,950 (DP 3,457) com ChatGPT × 8,333 (DP 2,916) sem; t=−3,333; p=0,001; d=0,745; final 5,610 (DP 2,399) × 6,6... |
| 08 | Retenção | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |

## Mudança “efetivada” × “recomendada”, ou não motivada pela LLM (16)

Regra: Só recomendação: [recomendada]. Mudança que os autores não atribuem à LLM, ou que é parte do desenho da pesquisa: NÃO INFORMADO. Aplicação incerta: [recomendada].

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 02 | Mudança de avaliação declarada | AMBÍGUO | OK | [recomendada] sistema de avaliação de processo proposto no framework: 30% conclusão, 40% log de colaboração humano-GenAI, 30% apresentação oral (a avaliação ... |
| 03 | Mudança de avaliação declarada | AMBÍGUO | OK | [recomendada] uso dos logs de prompts como fluxo de avaliação formativa para o professor identificar quem precisou de ajuda, detectar aceitação com baixo esf... |
| 04 | Mudança de avaliação declarada | AMBÍGUO | OK | [efetivada] avaliação final com o assistente de IA desativado, para garantir resolução independente de problemas (alunos mantêm acesso aos arquivos dos proje... |
| 14 | Mudança de avaliação declarada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 25 | Mudança de avaliação declarada | AMBÍGUO | OK | [recomendada] tarefas que levem os alunos a comparar soluções geradas por IA com as próprias e a gerar múltiplas abordagens |
| 39 | Mudança de avaliação declarada | AMBÍGUO | OK | [recomendada] avaliação orientada a processo em vez de só pelo resultado final (MSR); [recomendada] defesa oral obrigatória do código (sem crédito se não exp... |
| 40 | Mudança de avaliação declarada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 43 | Mudança de avaliação declarada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 49 | Mudança de avaliação declarada | AMBÍGUO | OK | [efetivada] as provas de Operations Research e Cryptography passaram a incluir tarefas de correção de código gerado por LLM junto às questões tradicionais, c... |
| 59 | Mudança de avaliação declarada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 25 | Mudança de conteúdo declarada | AMBÍGUO | OK | [recomendada] treinar os estudantes a avaliar criticamente soluções geradas por IA e a identificar e lidar com erros da IA; integrar a IA à instrução em sala |
| 26 | Mudança de conteúdo declarada | AMBÍGUO | OK | [recomendada] ensinar os alunos a interagir com o ChatGPT, a projetar prompts, a interpretar as respostas e a avaliar criticamente sua precisão |
| 36 | Mudança de conteúdo declarada | AMBÍGUO | OK | [recomendada] treinamento de estratégias metacognitivas e integração do ensino de programação apoiado por GenAI ao referencial teórico de SRL |
| 51 | Mudança de conteúdo declarada | AMBÍGUO | OK | [recomendada] dedicar mais tempo a ensinar os alunos a usar IA ao programar |
| 57 | Mudança de conteúdo declarada | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 64 | Mudança de conteúdo declarada | INCOMPLETO | NÃO INFORMADO | NÃO INFORMADO |

## Contexto incompleto (duração, N por fase) ou com números divergentes (14)

Regra: Partes ausentes ficam como NÃO INFORMADO no próprio valor; divergências do artigo ficam em obs.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 08 | Disciplina ou contexto | INCOMPLETO | OK | Programação orientada a objetos (linguagem livre; Java preferida por 70,2%); Department of Industrial Management, University of Kelaniya, Sri Lanka; N=57; du... |
| 09 | Disciplina ou contexto | INCOMPLETO | OK | Curso introdutório de programação para estudantes de não-computação (University of Dundee, 2023/2024); comparação em 2 tarefas (N=53 alunos na Tarefa 1); sur... |
| 12 | Disciplina ou contexto | INCOMPLETO | OK | Disciplina inicial de Ciência da Computação (turmas CC1Ma, CC1Mb, CC1Mc, CC1Md); N=160 (4 turmas de 40); duração NÃO INFORMADA |
| 13 | Disciplina ou contexto | INCOMPLETO | OK | CS1 (programação introdutória em C); N=27 (6 mulheres, 21 homens; Grupo A n=14, B n=13); duas atividades de laboratório (funções e estruturas); duração total... |
| 28 | Disciplina ou contexto | INCOMPLETO | OK | Curso introdutório de Python no ensino médio (Grécia); N=18 estudantes (10 com PythonTutor, 8 controle) e 3 professores; 9 unidades de aprendizagem, 194 exer... |
| 29 | Disciplina ou contexto | AMBÍGUO | OK | Curso obrigatório de programação Python introdutória para alunos de cursos não-STEM (variáveis, tipos, strings, listas, condicionais, laços: C1-C5), integrad... |
| 31 | Disciplina ou contexto | INCOMPLETO | OK | Prática de programação em sistema adaptativo (ADVENTURE), estudantes de 1º e 2º ano de Tecnologia da Informação, Tailândia; N=87 (29 por grupo); 15 dias, com... |
| 32 | Disciplina ou contexto | AMBÍGUO | OK | Cursos de programação Java em plataforma eLearning; avaliação: 3 instrutores e 70 pós-graduandos (opinião); comparação de desempenho com N=140 (70 testes ger... |
| 38 | Disciplina ou contexto | INCOMPLETO | OK | Programação introdutória (CS1) em Java com biblioteca Processing; uso da IA em três trabalhos (assignments) fora de sala; N=86 matriculados (55, 46 e 45 resp... |
| 47 | Disciplina ou contexto | INCOMPLETO | OK | Engenharia de software — CIS 461 Formal Methods for Software Engineering (University of Massachusetts Dartmouth, outono de 2023); projeto opcional (crédito b... |
| 51 | Disciplina ou contexto | AMBÍGUO | OK | Dois cursos introdutórios de Python em Google Colab/Jupyter: Algorithm (Curso A; problemas AtCoder) e Data Science (Curso D; labs semanais de 60 min com Pand... |
| 59 | Disciplina ou contexto | INCOMPLETO | OK | Duas disciplinas de Python numa universidade da Coreia do Sul, semestre de outono de 2023 (4 set.–16 dez.; 15 semanas): (1) Introductory Programming and Prac... |
| 61 | Disciplina ou contexto | AMBÍGUO | OK | Programação em C++ em aulas expositivas no ensino médio (escola feminina, norte de Taiwan); N=153 (6 turmas; ~77 vs ~76); 6 semanas, 2 sessões/semana, sendo ... |
| 66 | Disciplina ou contexto | INCOMPLETO | OK | cursos de programação de cursos universitários da área de computação (Departamento de Ciência da Computação); Exp. 1 (Seção 3.3): N=40 alunos do 2º ano, 4 pr... |

## Mapeamento do nível de ensino (10)

Regra: Mapeamento pela série/idade (LDB); “university” → graduação; sem série nem idade: NÃO INFORMADO.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 09 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação |
| 12 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação |
| 13 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação |
| 26 | Nível de ensino | AMBÍGUO | OK | Ensino Fundamental – anos finais |
| 36 | Nível de ensino | AMBÍGUO | OK | Ensino Fundamental – anos finais |
| 50 | Nível de ensino | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 52 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação |
| 53 | Nível de ensino | AMBÍGUO | OK | Outro / formação livre |
| 55 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação |
| 59 | Nível de ensino | AMBÍGUO | OK | Educação Superior – graduação; Educação Superior – pós-graduação |

## Identificação (data de publicação, ordem dos nomes) (4)

Regra: Ano do volume/fascículo (regra já dominante no corpus); sem data no artigo: NÃO INFORMADO. Nomes na ordem dada pela editora.

| Art. | Campo | Antes | Depois | Valor final |
| --- | --- | --- | --- | --- |
| 09 | Ano | AMBÍGUO | NÃO INFORMADO | NÃO INFORMADO |
| 14 | Ano | AMBÍGUO | OK | 2026 |
| 62 | Ano | AMBÍGUO | OK | 2025 |
| 50 | Autores | AMBÍGUO | OK | Wei, D.; Fangxuan, Z.; Nengbao, Y.; Quan, Z. |
