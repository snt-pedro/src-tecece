# Resumo geral da triagem de viabilidade (artigos 01 a 52)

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
| 24 | R | P | R | R | R | R | N | N |
| 26 | R | R | R | R | R | R | P | N |
| 28 | R | R | P | R | R | R | N | N |
| 32 | R | R | R | P | P | N | N | N |
| 33 | R | R | R | R | R | P | N | R |
| 34 | R | R | P | P | P | R | P | N |
| 35 | R | R | R | R | P | R | R | R |
| 37 | N | R | P | R | N | R | N | R |
| 38 | R | R | R | P | R | R | R | R |
| 39 | R | R | R | P | P | N | R | N |
| 40 | R | R | R | P | R | R | N | R |
| 41 | R | P | R | R | R | R | P | R |
| 42 | R | R | R | R | P | R | N | R |
| 43 | R | R | P | R | R | R | N | N |
| 44 | R | R | R | P | R | N | N | N |
| 46 | N | R | R | R | P | R | N | N |
| 47 | R | R | R | P | R | R | P | N |
| 48 | R | R | R | R | R | R | P | R |
| 51 | R | R | R | P | R | N | P | N |
| 52 | R | P | R | P | R | R | N | R |

Legenda: R = RESPONDIVEL, P = PARCIAL, N = NAO_RESPONDIVEL, — = não processado (pastas vazias, download não realizado).

## 2. Totais por QP (40 artigos processados)

| QP | R | P | N |
|---|---|---|---|
| QP1 | 28 | 7 | 5 |
| QP2 | 29 | 10 | 1 |
| QP3 | 31 | 8 | 1 |
| QP4 | 23 | 15 | 2 |
| QP5 | 19 | 17 | 4 |
| QP6 | 22 | 4 | 14 |
| QP7 | 4 | 14 | 22 |
| QP8 | 14 | 0 | 26 |

## 3. Itens mais problemáticos (AMBIGUO + INCOMPLETO + AUSENTE)

| Item | Nº de artigos | AMBIGUO | INCOMPLETO | AUSENTE |
|---|---|---|---|---|
| Mudança de conteúdo declarada | 37 de 40 | 3 | 4 | 30 |
| Mudança de avaliação declarada | 36 de 40 | 7 | 2 | 27 |
| Dependência investigada | 33 de 40 | 17 | 0 | 16 |
| Efeito diferencial reportado | 27 de 40 | 1 | 3 | 23 |
| Fatores do estudante analisados | 26 de 40 | 5 | 11 | 10 |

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

**Artigo 24** — DevCoach: Supporting Students Learning the Software Development Life Cycle with a Generative AI Powered Multi-Agent System
- ilegível: Figura 2 (p. 991): capturas da interface com texto muito pequeno; não é necessária para nenhum item
- Dependência investigada (AMBIGUO): Confiança dos alunos nos agentes é analisada nas entrevistas, mas overreliance só aparece como risco na Discussão; não é objeto de medição.
- Desempenho medido sem LLM (AMBIGUO): O pós-quiz parece feito sem a ferramenta, mas o texto não diz explicitamente; o baseline também tinha acesso ao ChatGPT, então não há grupo sem LLM.

**Artigo 26** — Empirical insights into the influence of ChatGPT-facilitated programming on primary learners' performances: a mixed methods approach
- Dependência investigada (AMBIGUO): A dependência aparece como interpretação na Discussão, apoiada nos logs de comportamento, mas não é objetivo nem análise explícita do estudo (RQs não a incluem). Conservadoramente AMBIGUO.
- Fatores do estudante analisados (AMBIGUO): Gênero, idade e experiência prévia (todos novatos) são só descritos; nível de desempenho é usado só na amostragem das entrevistas. Nenhuma análise por esses fatores.

**Artigo 28** — Enhancing High School Programming Education Through LLM-Based Hint Generation
- ilegível: Fig. 2 (p. 441): rótulos do eixo x pequenos/cortados ('Pre'/'Post' quase ilegíveis); valores aproximados pelo eixo y, mas o texto não dá médias numéricas de pré/pós-teste
- Versão ou variante (AMBIGUO): Informa a variante 'Mini', mas a denominação 'ChatGPT 4.0 Mini' não é um nome oficial de modelo e não há snapshot/data; admite mais de uma leitura.
- Mudança de avaliação declarada (AMBIGUO): Sugere uso do histórico na avaliação, mas não descreve alteração do método de avaliar os alunos; a avaliação do estudo é pré/pós-teste tradicional.
- Dependência investigada (AMBIGUO): Overreliance aparece como motivação de design e na revisão (p. 438), mas não é examinado no estudo; o artigo também não declara explicitamente que não investigou.
- Desempenho medido sem LLM (AMBIGUO): Há grupo de controle sem LLM (Group 2, instrução tradicional), mas não se informa se o pós-teste do grupo PythonTutor foi feito sem acesso à ferramenta.

**Artigo 32** — Evaluating ChatGPT-driven Automated Test Generation for Personalized Programming Education
- Versão ou variante (AMBIGUO): O único modelo nomeado aparece num código apresentado como ilustração ('how one might use'); o texto chama a ferramenta só de 'ChatGPT'. Não fica claro se foi o modelo de fato usado no sistema avaliado.
- Avaliação de impacto (AMBIGUO): O artigo afirma efeito sobre a aprendizagem, mas o que mede são notas em provas diferentes (geradas por ChatGPT vs manuais) e percepção. Não há pré-teste; não fica claro se é impacto na aprendizagem ou diferença de dificuldade entre os instrumentos.
- Atividade do aprendiz mediada (AMBIGUO): A LLM é usada pelo instrutor para gerar provas; o aluno apenas responde aos testes, sem interagir com a LLM. A mediação de atividades do processo de programar é indireta (avaliação), o que admite mais de uma leitura.
- Grau de restrição (AMBIGUO): Há controle do instrutor (parâmetros de tópico, dificuldade, tipo e revisão das questões), mas o artigo não diz explicitamente se os alunos tinham ou não acesso a LLM; isso só se infere da arquitetura.
- Competência-alvo (AMBIGUO): Só há referência genérica a conhecimento/compreensão de conceitos de Java; nenhuma competência-alvo é definida.
- Desempenho medido sem LLM (AMBIGUO): Os alunos fazem provas (aparentemente sem acesso à LLM), mas a comparação é entre provas geradas por LLM e manuais, não entre alunos com e sem LLM. O artigo não declara as condições de acesso durante a prova.

**Artigo 33** — Evaluating ChatGPT Impact on the Programming Learning Outcomes of Students in a Big Data Course
- Desempenho medido sem LLM (AMBIGUO): Não fica claro se o pós-teste foi feito sem acesso ao ChatGPT; a frase admite a leitura de que o teste foi feito com ajuda da ferramenta. Não há grupo de controle sem LLM ('It will be necessary to conduct a study with a control and an experimental group').

**Artigo 34** — Evaluating Usability and Cognitive Load in Programming Education with ChatGPT Integration
- Limitações reportadas (AMBIGUO): A limitação ('improper use of the tool can lead to superficial learning', no resumo) vem da literatura, não de dado observado no estudo. A outra limitação é do próprio estudo (resultados parciais), e não da abordagem.
- Papel da LLM (AMBIGUO): O papel é descrito de forma genérica como 'support tool'; a Introdução fala em 'a form of intelligent tutoring'. Os usos listados sugerem explicador, gerador de código e auxiliar de depuração, mas o papel não é definido de forma única.
- Desempenho medido sem LLM (AMBIGUO): Há grupo de controle sem LLM que fez as avaliações, mas não se diz se o grupo experimental podia usar o ChatGPT nas avaliações, e os resultados de desempenho não foram reportados.

**Artigo 35** — Examining the Usage of Generative AI Models in Student Learning Activities for Software Programming
- Grau de restrição (AMBIGUO): Só se restringe a ferramenta (nenhum outro recurso); não se declara explicitamente se houve orientação/limites de uso. Os padrões (cópia do enunciado inteiro) sugerem uso livre, mas isso é inferência.

**Artigo 37** — Generative AI and Knowledge Mapping in Programming Education: Student Learning and Engagement
- Benefícios reportados (AMBIGUO): Benefícios existem (nota total, Cqu e Ref maiores com IA), mas há contradições entre seções: o Resumo e a Discussão dizem que a IA teve maior facilidade de uso, enquanto a Seção 3.2.3 reporta Eu maior para Mytelemap (4.47 vs 3.60); a Discussão atribui melhoras em Reflection e Code Quality ao Mytelemap, mas a Tabela 4 mostra médias maiores para a IA nesses componentes.
- Atividade do aprendiz mediada (AMBIGUO): Não fica claro se a IA foi usada para escrever código, explicar conceitos ou gerar mapas de conhecimento; o questionário pergunta se a ferramenta 'was easy to use for generating knowledge mappings', sugerindo uso para mapeamento.
- Papel da LLM (AMBIGUO): Sugere papel de explicador/tutor e de sugestor de conteúdos de estudo (itens Ahs, Ars, Ats), mas o papel não é definido no desenho do estudo.
- Dependência investigada (AMBIGUO): A frase está na revisão (Seção 2.3), descrevendo uma 'recent experimental research' sem citação que parece ser o próprio estudo; porém Métodos e Resultados não examinam dependência. Por regra, menção na revisão não conta.
- Desempenho medido sem LLM (AMBIGUO): Na condição Mytelemap os alunos fizeram tarefas sem a IA (comparação intra-sujeitos), mas o artigo não afirma que a IA estava proibida nessas sessões, e não há prova final sem ferramenta.

**Artigo 38** — Generative AI in Introductory Programming Instruction: Examining the Assistance Dilemma with LLM-Based Code Generators
- Versão ou variante (AMBIGUO): GPT-3.5 Turbo aparece como exemplo na introdução e GPT-3.5 como exemplo na política do curso; não há confirmação de qual versão os alunos de fato usaram (falas citam só 'ChatGPT').
- Avaliação de impacto (AMBIGUO): Compara desempenho em trabalhos entre quem dependeu ou não da IA (grupos autosselecionados, observacional), e trata os trabalhos como 'transfer test', mas admite não avaliar aquisição de conhecimento. Não fica claro se conta como avaliação de impacto na aprendizagem.
- Mudança de avaliação declarada (AMBIGUO): Há política de IA (permitida nos trabalhos, proibida nas somativas) e questionário de reflexão no ReadMe, mas o artigo não declara explicitamente que a avaliação foi alterada por causa da LLM.

**Artigo 39** — Generative AI in Programming Education: An Empirical Analysis of Student Performance and Assessment Challenges in the LLM Era
- Método de avaliação (AMBIGUO): Não se explica como cada estudante foi alocado em Self-Sufficient/AI-Reliant. Os N (89 e 129) coincidem com a coorte Pré-Watershed (NLP, 89) e a soma das turmas Pós de NLP e Python (69+60), sugerindo comparação entre coortes, não por nível individual de uso. Também usa 't-test' para comparar proporções de uso (p. 28).
- Resultados reportados (AMBIGUO): Médias coincidem, mas os desvios-padrão divergem entre texto e Tabela 4 (tabela: 0.131 para Self-Sufficient e 0.109 para AI-Reliant). Nenhum teste estatístico é reportado para a diferença em prova ('statistically negligible').
- Grau de restrição (AMBIGUO): Nas provas o uso era proibido ('access to any external tool, including LLMs, was strictly prohibited'); nos assignments, apenas a declaração de uso era obrigatória no Pós-Watershed. Não fica explícito se o uso nos assignments era livre ou guiado; 'open' admite mais de uma leitura.
- Competência-alvo (AMBIGUO): O estudo não busca desenvolver uma competência com a LLM; examina o efeito do uso sobre 'computational thinking' / 'fundamental programming skills', medidos só por MSR em prova.
- Mudança de conteúdo declarada (AMBIGUO): É proposta/recomendação dos autores, não mudança implementada nos cursos estudados.
- Mudança de avaliação declarada (AMBIGUO): Propostas não implementadas. A única mudança efetiva citada é que declarar o uso de IA virou parte obrigatória da submissão no Pós-Watershed ('reporting the use of generative AI was made a mandatory component').
- Retenção (AMBIGUO): Fala em 'retention', mas a medida é a prova do curso; não há pós-teste tardio nem follow-up após intervalo definido.

**Artigo 40** — Help-Seeking in LLM-Assisted Learning: Behavioral Pathways and Their Limited Association with Subsequent Coding Process Efficiency
- ilegível: Figura 2 (p. 6): capturas de tela das interfaces em resolução baixa e com texto em chinês; o conteúdo relevante está descrito no texto, sem prejuízo para a triagem
- Avaliação de impacto (AMBIGUO): O estudo avalia a associação das trajetórias de clarificação com eficiência de processo na tarefa seguinte (e reporta taxa de aprovação), mas os próprios autores dizem que isso não mede aprendizagem; não há pré/pós-teste nem grupo sem LLM. Dá para ler como 'sim' (proxy) ou 'não' (aprendizagem).
- Mudança de avaliação declarada (AMBIGUO): A avaliação do curso usa MCQs geradas pela LLM com gate de domínio (80%) e correção do código pela LLM + monitor, mas o artigo não a apresenta como mudança em relação a um método anterior.
- Desempenho medido sem LLM (AMBIGUO): Desempenho no desafio de código é medido, mas o artigo não diz se a interface LLM estava acessível nessa fase; a análise de variabilidade sugere possível uso de IA externa. Não há grupo sem LLM.
- Efeito diferencial reportado (AMBIGUO): Há análise de subgrupo por variabilidade do código (comportamento no episódio, não característica prévia), com efeitos pequenos e ICs cruzando zero; não é efeito diferencial por fator do estudante.

**Artigo 41** — How Does LLM-powered Coding Assistance Shape Incidental Learning? Exploring Cognitive Forcing Strategies in Programming Education
- Nível de ensino (AMBIGUO): Educação Superior, mas mistura graduação e pós-graduação (e alunos não-CS) sem informar a distribuição; classificação LDB única não é possível.
- Dependência investigada (AMBIGUO): Overreliance/perda de habilidade motiva o design (cognitive forcing), mas o estudo não mede ou analisa dependência explicitamente; mede só aprendizagem sem IA no pós-teste.

**Artigo 42** — Impact of Constructive and Blended Video-Based Learning for Programming Using Generative AI
- Atividade do aprendiz mediada (AMBIGUO): Os alunos não interagem com a LLM; ela só produz o material (enunciados, textos, vídeos). A mediação é indireta, então não fica claro qual atividade do aluno ela medeia.
- Grau de restrição (AMBIGUO): Há restrições no prompt e revisão humana do lado docente, mas não existe uso da LLM pelos alunos; o item, pensado para o uso pelo aluno, admite mais de uma leitura.
- Dependência investigada (AMBIGUO): Dependência é citada só como preocupação, sem análise. Como os alunos não usam a LLM, o item não se aplica diretamente; não conta como investigado.
- Desempenho medido sem LLM (AMBIGUO): Os alunos nunca usaram LLM, então todas as medidas são, de fato, sem LLM; mas o artigo não trata essa condição e não diz se havia ferramentas nas provas.

**Artigo 43** — Improving students' programming performance: an integrated mind mapping and generative AI chatbot learning approach
- Limitações reportadas (AMBIGUO): As limitações reportadas são do estudo (duração, amostra, método de avaliação). Limitações da abordagem com LLM aparecem só como motivação citando a literatura ('Over-reliance on these chatbots may weaken students' ability to think independently'), sem dados próprios; o grupo só-chatbot teve desempenho inferior, o que pode ser lido como limitação do uso sem andaime.
- Mudança de conteúdo declarada (AMBIGUO): Houve ensino do uso do chatbot nas primeiras semanas, mas o artigo não apresenta isso como mudança curricular; afirma que os grupos tiveram 'the same content'. Não há declaração explícita de conteúdo acrescentado ou removido por causa da LLM.
- Dependência investigada (AMBIGUO): A dependência excessiva motiva o desenho (o mapa mental 'will also avoid the tendency of students to get their answers directly from the GenAI chatbot'), mas nenhuma RQ, medida ou análise examina dependência. Leitura mais provável: não investigada; o artigo não declara isso explicitamente.
- Desempenho medido sem LLM (AMBIGUO): Há pós-teste de conhecimento de programação, mas o artigo não diz se foi feito sem acesso ao chatbot. Todos os grupos (inclusive controle) usaram o chatbot, logo não há grupo sem LLM.

**Artigo 44** — Improving Young Learners with Copilot: The Influence of Large Language Models (LLMs) on Cognitive Load and Self-Efficacy in K-12 Programming Education
- Avaliação de impacto (AMBIGUO): Há avaliação pré/pós de carga cognitiva e autoeficácia, mas não de desempenho/aprendizagem em programação; a conclusão diz que pesquisas futuras devem explorar efeitos no desenvolvimento de habilidades. Se 'impacto na aprendizagem' incluir construtos afetivo-cognitivos, seria 'sim'.
- Competência-alvo (AMBIGUO): Os construtos-alvo declarados são carga cognitiva e autoeficácia; competência de programação aparece apenas de forma genérica ('programming knowledge'), e a avaliação inicial cita 'computational thinking questions' sem que seja alvo explícito.
- Mudança de conteúdo declarada (AMBIGUO): Conteúdo sobre LLMs e prompts foi incluído como parte da intervenção, mas não é apresentado como mudança curricular decorrente da LLM.

**Artigo 46** — Integrating a Scaffolding-Based, LLM-Driven Chatbot into Programming Education: A University Case Study
- Atividade do aprendiz mediada (AMBIGUO): A Seção III.A fala em exercícios de programação (questões técnicas), enquanto III.C/III.E descrevem o chatbot apoiando a prática de MCQs; a Fig. 2 mostra usos autorrelatados (explicar sintaxe/conceitos, depurar, revisar código). Duas leituras possíveis da atividade mediada.
- Dependência investigada (AMBIGUO): Overreliance aparece apenas como preocupação autorrelatada em questionário; não há análise de comportamento de dependência ou perda de habilidade. Pode ou não contar como investigação.
- Desempenho medido sem LLM (AMBIGUO): Há pós-teste, mas o artigo não informa se foi feito sem acesso ao chatbot; não há grupo sem LLM (ambos usaram chatbot).

**Artigo 47** — Integrating Conversational Large Language Models into Student Learning: A Case Study of ChatGPT in Software Engineering Education
- Resultados reportados (AMBIGUO): Resultados existem, mas há contradições internas: 21/27 não é 67% e 1 aluno não é 19%; 19/27 é rotulado 67%. No Q4/Q6 o texto fala em 'very helpful or helpful', mas a Fig. 6 usa 'Very Helpful/Somewhat Helpful'. O valor agregado de 81% bate com as figuras.
- Mudança de avaliação declarada (AMBIGUO): A entrega do histórico do chat é exigida, mas o artigo não diz se ela entra na nota nem declara alteração no método de avaliação da disciplina.

**Artigo 51** — KOGI: A Seamless Integration of ChatGPT into Jupyter Environments for Programming Education
- Avaliação de impacto (AMBIGUO): Há comparação antes/depois, mas a medida é a proporção de alunos com erros não resolvidos auto-relatados, não aprendizagem; os autores chamam os achados de preliminares.
- Competência-alvo (AMBIGUO): Competência descrita genericamente ('programming skills', 'overcome difficulties with basic errors'); não há competência-alvo específica definida.
- Dependência investigada (AMBIGUO): Analisam frequência de uso (preocupação com uso excessivo), mas não examinam dependência ou perda de habilidade em si.
- Fatores do estudante analisados (AMBIGUO): Proficiência é inferida pelo curso (2o vs 3o ano), não medida individualmente; comparação é por curso.

**Artigo 52** — Learning by teaching with ChatGPT: The effect of teachable ChatGPT agent on programming education
- ilegível: Nenhuma página ilegível. Observação: o Appendix citado no texto (prompt usado no ChatGPT e logs das conversas) não está no PDF; consta como 'Supporting Information' online (p. 184).
- ilegível: Tabela 3 (p. 175) tem rótulo duplicado: a terceira dimensão aparece como 'Clearness' em vez de 'Readability'; os marcadores de significância da tabela (***) também divergem do texto (p < 0.01).
- Nível de ensino (AMBIGUO): Claramente Educação Superior, mas não diz se são estudantes de graduação ou de pós-graduação (faixa 18–27 anos admite ambos).
- Resultados reportados (AMBIGUO): Resultados de conhecimento (Tabela 2) e SRL (Tabela 4) são claros. Na Tabela 3 a linha de legibilidade está rotulada como 'Clearness' (duplicada), o texto cita um só F para clareza e legibilidade e a significância diverge (texto p<0.01; tabela ***p<0.001).
- Desempenho medido sem LLM (AMBIGUO): O pós-teste (conhecimento e pseudocódigo) é separado da intervenção e o GC nunca usou LLM, mas o artigo não afirma explicitamente que o GE fez o pós-teste sem acesso ao ChatGPT. O texto cita só 'knowledge test and an SRL test', enquanto a Figura 3 inclui o teste de pseudocódigo.

**Vereditos que divergem da regra dos itens-chave**

A matriz acima mantém o veredito gravado no JSON. Nestes casos, o veredito gravado não bate com o que a regra da Parte B dá a partir dos itens-chave; na maioria, o subagente rebaixou a QP por causa de um item complementar (versão da LLM ou mudanças declaradas). Vale revisar antes de usar os totais.

| Artigo | QP | No JSON | Pela regra | Justificativa do subagente |
|---|---|---|---|---|
| 02 | QP1 | P | N | Só 'GenAI' genérica, sem modelo nem versão; a LLM usada pelos alunos não é identificada. |
| 03 | QP1 | P | R | LLM identificada (Doubao via Coze), mas sem versão; item-chave suficiente. |
| 05 | QP1 | P | R | ChatGPT identificado, mas versão não informada. |
| 07 | QP1 | P | R | ChatGPT identificado com clareza, mas sem versão ou modelo. |
| 07 | QP6 | P | R | Competências-alvo claras (HOTS, lógica de programação); sem mudança de conteúdo ou avaliação declarada, que é complementar. |
| 08 | QP6 | P | R | Competência-alvo é proficiência em programação/OOP; nada sobre mudanças de conteúdo ou avaliação. |
| 18 | QP1 | P | R | ChatGPT identificado, mas versão do modelo não informada. |
| 19 | QP1 | P | R | ChatGPT é claramente identificado, mas a versão não está no texto (só em captura ilegível). |
| 20 | QP1 | P | R | ChatGPT claramente identificado, mas sem versão. |
| 22 | QP6 | P | R | Competências-alvo claras (decomposição, pensamento algorítmico, crítico), mas sem mudanças declaradas de conteúdo ou avaliação. |
| 23 | QP5 | P | N | Atividade e papel apenas inferíveis; restrição de uso ausente. |
| 33 | QP6 | P | R | Competência-alvo é dada de forma genérica (habilidades de programação/digitais); mudanças de conteúdo e de avaliação não são mencionadas. |

- Artigos 10, 11 e 15: pastas vazias, download não realizado, não processados.
