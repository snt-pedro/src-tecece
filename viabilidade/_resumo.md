# Resumo da triagem de viabilidade

## 1. Matriz artigo × QP

| Artigo | QP1 | QP2 | QP3 | QP4 | QP5 | QP6 | QP7 | QP8 |
|---|---|---|---|---|---|---|---|---|
| 01 | N | R | R | P | P | N | N | N |
| 02 | P | P | R | N | P | R | P | N |
| 03 | P | R | R | R | R | R | N | N |
| 04 | R | R | R | P | R | R | N | R |
| 05 | P | R | P | P | R | N | R | R |
| 06 | R | P | R | R | P | N | P | R |
| 07 | P | P | R | R | P | P | N | N |
| 08 | N | P | P | R | N | P | N | R |
| 09 | R | N | N | N | N | N | N | R |
| 10 | — | — | — | — | — | — | — | — |
| 11 | — | — | — | — | — | — | — | — |
| 12 | R | P | R | P | P | N | P | N |
| 13 | R | P | P | R | N | N | N | N |
| 14 | R | R | R | R | P | R | P | N |
| 15 | — | — | — | — | — | — | — | — |
| 16 | R | R | P | P | P | R | P | N |
| 17 | R | R | R | R | R | N | P | N |
| 18 | P | R | R | R | P | R | N | N |
| 19 | P | R | R | R | R | N | N | N |
| 20 | P | R | R | R | P | R | N | N |
| 21 | R | R | R | R | P | N | P | N |
| 22 | R | R | R | R | R | P | P | N |
| 23 | N | P | R | P | P | N | N | N |

Legenda: R = RESPONDIVEL, P = PARCIAL, N = NAO_RESPONDIVEL, — = não processado (artigos 10, 11 e 15: download não realizado).

## 2. Totais por QP

| QP | R | P | N |
|---|---|---|---|
| QP1 | 10 | 7 | 3 |
| QP2 | 12 | 7 | 1 |
| QP3 | 15 | 4 | 1 |
| QP4 | 12 | 6 | 2 |
| QP5 | 6 | 11 | 3 |
| QP6 | 7 | 3 | 10 |
| QP7 | 1 | 8 | 11 |
| QP8 | 5 | 0 | 15 |

## 3. Itens mais problemáticos (AMBIGUO + INCOMPLETO + AUSENTE)

| Item | Nº de artigos |
|---|---|
| Mudança de conteúdo declarada | 20 de 20 |
| Mudança de avaliação declarada | 18 de 20 |
| Dependência investigada | 17 de 20 |
| Versão ou variante | 16 de 20 |
| Fatores do estudante analisados | 15 de 20 |

## 4. Pontos de atenção

**Artigo 01** — A Comparative Study on the Effectiveness of Generative AI Tools and Pair Programming in College Students' Programming Learning
- Resultados reportados (AMBIGUO): Resultados numéricos completos, mas há inconsistências: na Tabela I a diferença do grupo PP é 0.16 enquanto 25.47-25.59 = -0.12; na Seção IV.C (interesse) o texto conclui sobre 'self-efficacy' e cita η²=0.171 sem os demais valores claros. Não há ANCOVA para desempenho.
- Competência-alvo (AMBIGUO): Foco em desempenho de programação, autoeficácia e interesse (resultados medidos); competência específica (ex.: depuração, raciocínio) não é declarada como alvo.
- Desempenho medido sem LLM (AMBIGUO): Há pós-teste de desempenho para ambos os grupos, mas o texto não diz se o grupo IA realizou o pós-teste sem acesso à IA.
- Fatores do estudante analisados (AMBIGUO): Habilidade prévia, idade e autoeficácia só usados para verificar homogeneidade e como covariável (pré-teste) na ANCOVA, não como moderadores.

**Artigo 02** — A Pedagogical Design Framework for Applying GenAI in Python Programming Teaching
- Avaliação de impacto (AMBIGUO): Piloto descritivo mede execução do código e interesse; o artigo diz que não estabelece causalidade e não mede aprendizagem diretamente.
- Papel da LLM (AMBIGUO): Papel conceitual (mediador cognitivo, questionamento socrático); o papel efetivo no piloto não é descrito.
- Desempenho medido sem LLM (AMBIGUO): Sem grupo de controle; a apresentação oral pode ocorrer sem a GenAI, mas o artigo não diz.

**Artigo 03** — Adaptive vs. planned metacognitive scaffolding for computational thinking: Evidence from generative AI-supported programming in elementary education
- ilegível: Materiais suplementares (Tabelas S1-S7, Figs. S1-S3) não estão no PDF
- Desempenho medido sem LLM (AMBIGUO): Não é dito se Conbot/agentes estavam disponíveis nos pós-testes ou no projeto final; todos os grupos tinham Conbot nas aulas; não há grupo sem LLM.

**Artigo 04** — Advancing Robotics Programming Education With AI: Virtual Simulation and LLM-Assisted Learning
- Método de avaliação (AMBIGUO): Resumo diz 'randomized experimental and control groups', mas o texto não descreve a randomização. Não está claro se a nota da simulação foi obtida com ou sem o assistente (a avaliação final é descrita com a IA desativada).
- Mudança de avaliação declarada (AMBIGUO): A desativação da IA na avaliação final é descrita como parte do desenho, não declarada explicitamente como mudança causada pela LLM.
- Desempenho medido sem LLM (AMBIGUO): Não fica claro se os escores da Tabela I/Fig. 3 vêm dessa avaliação sem IA ou da prática com IA.

**Artigo 05** — AI in the classroom: Exploring students’ interaction with ChatGPT in programming learning
- Benefícios reportados (AMBIGUO): Benefícios do uso de ChatGPT em si não são reportados claramente (sem grupo sem IA); benefícios ligados a perfis de uso e às intervenções.
- Avaliação de impacto (AMBIGUO): Avalia associação perfil-desempenho, não impacto da LLM/intervenção na aprendizagem; sem grupo de controle nem pré/pós comparável.
- Retenção (AMBIGUO): Quiz logo após cada sessão; não há follow-up tardio (p. 12702 cita impacto de longo prazo como trabalho futuro).

**Artigo 06** — An Australian cross-sectional study exploring the potential role of generative AI in high school computer programming education
- Nível de ensino (AMBIGUO): Séries 9-11 australianas abrangem Fundamental II e Médio na LDB; mapeamento não é unívoco.
- Papel da LLM (AMBIGUO): Enquadramento ZPD (par mais capaz), mas na prática usada como gerador de código; papel não definido de forma unívoca.
- Competência-alvo (AMBIGUO): Estudo não busca desenvolver competência; pensamento crítico/resolução de problemas citados só como implicações.
- Dependência investigada (AMBIGUO): Seção própria, mas baseada em subamostra de 7 prompts e inferência; não é objetivo medido.

**Artigo 07** — An experimental study of structured generative AI integration to mitigate pedagogical, cognitive, and ethical barriers in programming education
- Tarefa pedagógica (AMBIGUO): ChatGPT apoia atividades semanais de programação e um projeto final, mas a tarefa pedagógica (exercícios, depuração, explicação) não é nomeada de forma única.
- Papel da LLM (AMBIGUO): Papel descrito como andaime/ferramenta de apoio; sem rótulo claro (tutor, par, etc.); ChatGPT usado por prompts dos alunos.
- Dependência investigada (AMBIGUO): Overreliance motiva o estudo e é aproximada por logs (CEI, validação), mas não há análise explícita de dependência ou perda de habilidade.
- Desempenho medido sem LLM (AMBIGUO): Não é dito se o pós-teste foi feito sem acesso ao ChatGPT; ambos os grupos usaram LLM no estudo.

**Artigo 08** — Analyzing the Learning Effectiveness of Generative AI for Software Development for Undergraduates in Sri Lanka
- Limitações reportadas (AMBIGUO): São limitações do estudo (amostra, variáveis, avaliação), não limitações da abordagem com LLM.
- Atividade do aprendiz mediada (AMBIGUO): Fala em resolução de problemas/qualidade da solução; atividade específica (escrever, depurar) não é descrita.
- Desempenho medido sem LLM (AMBIGUO): Pré-teste sem GenAI, mas é linha de base; o pós-teste não informa se foi sem GenAI.

**Artigo 09** — Beyond Code: Leveraging ChatGPT to Enhance (Not Replace) Traditional Programming Education.
- ilegível: Figs. 1 e 2 (boxplots, p. 4) estao com baixa resolucao; rotulos dos eixos mal legiveis, mas as legendas trazem as notas (22/23 e 11/23). Os boxplots parecem identicos entre si.
- Tarefa pedagógica (AMBIGUO): ChatGPT e avaliada resolvendo tarefas avaliativas; o uso pelos alunos e apenas percebido (survey). A tarefa pedagogica apoiada nao e definida; tipologia de uso vem da literatura.
- Benefícios reportados (AMBIGUO): Beneficios derivam em grande parte da literatura e de proposta; dados proprios (survey) mostram ChatGPT como menos util (media 2,7).
- Limitações reportadas (AMBIGUO): Limitacoes da ChatGPT sao citadas; limitacoes do proprio estudo (N=24, sem dados demograficos) nao sao discutidas em secao propria.
- Avaliação de impacto (AMBIGUO): Objetivo declarado de analisar impacto na aprendizagem, mas so ha autoavaliacao do curso, nao do efeito do uso de ChatGPT; sem teste de aprendizagem.
- Atividade do aprendiz mediada (AMBIGUO): Atividades vem da literatura (Brender et al.), nao dos alunos do estudo.
- Papel da LLM (AMBIGUO): Papel descrito de forma geral/da literatura; no estudo proprio ChatGPT atua como resolvedor de atribuicoes.
- Competência-alvo (AMBIGUO): Compreensao conceitual/conhecimento procedural citados de forma geral; nao ha competencia-alvo definida.
- Dependência investigada (AMBIGUO): Overreliance e motivacao e aparece na literatura; o estudo nao mede dependencia, so percepcao de utilidade.
- Desempenho medido sem LLM (AMBIGUO): Notas de 53 alunos nas atribuicoes sao comparadas, mas nao se informa se usaram ChatGPT; nao ha comparacao com/sem LLM.

**Artigo 12** — Challenging the Confirmation Bias: Using ChatGPT as a Virtual Peer for Peer Instruction in Computer Programming Education
- Nível de ensino (AMBIGUO): Nível superior apenas inferido (universidade, Ethical Concil); não declarado explicitamente nem se é graduação.
- Método de avaliação (AMBIGUO): Texto diz 't-tests or ANOVA' sem especificar; resultados citam qui-quadrado e p-valores. Quasi-experimento com 4 turmas.
- Competência-alvo (AMBIGUO): Genérico ('programming skills'), sem competência específica definida.

**Artigo 13** — ChatGPT in Introductory Programming: Counterbalanced Evaluation of Code Quality, Conceptual Learning, and Student Perceptions
- ilegível: Figura 1 (p. 184): barras empilhadas pequenas, valores percentuais lidos apenas aproximadamente; não afeta os vereditos.
- Competência-alvo (AMBIGUO): Foco em qualidade de código e compreensão conceitual de funções/estruturas; não declara competências-alvo no sentido da QP6.
- Dependência investigada (AMBIGUO): Overreliance é motivação, e há comentário isolado sobre 'reliance', mas não há análise explícita de dependência/perda de habilidade.
- Desempenho medido sem LLM (AMBIGUO): Há condição sem ChatGPT em tarefas de lab (contrabalançada), mas não é claro se o pós-teste conceitual foi feito sem acesso; não é avaliação final isolada.

**Artigo 14** — ChatGPT in Programming Education: An Empirical Study on Its Impact on Student Performance, Creativity, and Teamwork
- Papel da LLM (AMBIGUO): Papéis aparecem de forma dispersa (gerador de código, explicador, consultor recomendado) sem caracterização explícita do papel no estudo.
- Mudança de avaliação declarada (AMBIGUO): Exame prático individual descrito, mas não declarado como mudança causada pela LLM; introdução menciona exames orais como recomendação geral.
- Desempenho medido sem LLM (AMBIGUO): Condição sem ChatGPT em Study 2 (n=9) mede desempenho sem LLM, mas não é avaliação final de habilidade retida; Study 1 não informa se o exame final foi sem LLM.
- Fatores do estudante analisados (AMBIGUO): Fator é nota final (desfecho), não proficiência prévia; nenhum outro fator (gênero, idade, experiência) analisado.

**Artigo 16** — Code suggestions and explanations in programming learning: Use of ChatGPT and performance
- Resultados reportados (AMBIGUO): Rotulagem dos grupos inconsistente: texto diz Group C = ChatGPT, Group B = Stack Overflow e Group A = base, mas a Tabela 5 dá Group A-1 base, A-2 Stack Overflow e B ChatGPT; o texto também diz 'Group A, utilizing ChatGPT'. Algumas médias por etapa e o texto da Seção 4.1 não batem de forma clara.
- Atividade do aprendiz mediada (AMBIGUO): Mediação aparece em estudo e codificação (explicar código, exemplos, depuração de erros), mas o artigo não delimita em quais atividades o ChatGPT foi usado em sala.

**Artigo 17** — CodeTailor: LLM-Powered Personalized Parsons Puzzles for Engaging Support While Learning Programming
- Competência-alvo (AMBIGUO): Objetivo é engajamento ativo e habilidades básicas de programação; competência específica não é declarada como alvo (algorithmic thinking só em trabalhos futuros).
- Dependência investigada (AMBIGUO): Over-reliance é motivação/projeto e discutida; não medida diretamente; preferência pelo baseline (2 alunos) relatada.

**Artigo 18** — Coding Error-Based Reflective Learning with ChatGPT: A Study on Higher-order Thinking Skills in Programming Education
- Dependência investigada (AMBIGUO): Overreliance é motivação e é declarado mitigado pelo desenho, mas não há medida ou análise de dependência.
- Desempenho medido sem LLM (AMBIGUO): Pós-teste é escala Likert de HOTS autorrelatada; não se diz se foi sem LLM nem há medida de desempenho em programação.

**Artigo 19** — Comparing the Effects of Instructor Manual Feedback and ChatGPT Intelligent Feedback on Collaborative Programming in China's Higher Education
- ilegível: Fig. 4(b): texto da captura de tela do ChatGPT (possível 'GPT-3.5') em resolução muito baixa
- Competência-alvo (AMBIGUO): Não há declaração explícita de competência-alvo; conhecimento de programação, autorregulação e aprendizagem colaborativa aparecem como desfechos.
- Desempenho medido sem LLM (AMBIGUO): Teste pós-curso para ambos os grupos, mas o artigo não diz se foi feito sem acesso ao ChatGPT; estudantes não interagiam diretamente com a ferramenta.

**Artigo 20** — Comparing the Impact of Individual- and Team-Based ChatGPT Collaboration on High School Students' Cognitive Competencies in Programming Education
- Grau de restrição (AMBIGUO): O uso é estruturado pelo modelo CIDI, mas não há detalhe de prompts/restrições (ex.: proibição de código pronto); obs sobre nível de liberdade não explícita.
- Fatores do estudante analisados (AMBIGUO): Pré-teste usado só como covariável; gênero (turmas só de meninas) e experiência discutidos, mas não analisados como fatores.

**Artigo 21** — Computer Science Education in ChatGPT Era: Experiences from an Experiment in a Programming Course for Novice Programmers
- Versão ou variante (AMBIGUO): Versão recomendada/usada é GPT-3.5, mas os autores admitem que não controlaram se alunos usaram GPT-4.
- Dependência investigada (AMBIGUO): Preocupação com uso cego é motivação e é testada indiretamente via desempenho em provas em papel; não há medida direta de dependência/perda de habilidade.

**Artigo 22** — DBox: Scaffolding Algorithmic Programming Learning through Learner-LLM Co-Decomposition
- Dependência investigada (AMBIGUO): Examina cópia de respostas e sensação de trapaça no baseline e confiança em erros do sistema, mas não como objetivo de overreliance/perda de habilidade; leitura ambígua.

**Artigo 23** — Design and Empirical Research of Personalized Programming Teaching System Based on Generative AI
- Método de avaliação (AMBIGUO): Desenho com grupo de controle claro, mas não explica como 'knowledge point mastery' foi medido (instrumento, prova); sem teste estatístico para a maioria das métricas.
- Papel da LLM (AMBIGUO): Comporta-se como tutor adaptativo/gerador de exercícios e feedback, mas o papel não é nomeado nem discutido.
- Competência-alvo (AMBIGUO): Só 'programming ability' genérica; sem competência específica.

- Artigos 10, 11 e 15: pastas vazias (download não realizado), não processados.
