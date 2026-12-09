# Campos para revisão humana (AMBÍGUO / INCOMPLETO)

## Artigo 01 — 1-A_Comparative_Study_on_the_Effectiveness_of_Generative_AI_Tools_and_Pair_Programming_in_College_Students_Programming_Learning.pdf

- **LLM utilizada** [INCOMPLETO]: Fig. 1 mostra logos de LLMs, mas o texto não nomeia modelo nem ferramenta.
- **Grau de restrição** [AMBÍGUO]: Ferramenta com três módulos de orientação hierárquica, projetada para evitar respostas completas (II.B); porém não é detalhado se há bloqueio de código. Aos alunos restou escrever o código inicial, testar e depurar com apoio da IA; os alunos tiveram familiarização com a ferramenta na 1ª semana.
- **Desempenho medido sem LLM** [AMBÍGUO]: O artigo não diz se o pós-teste foi feito com ou sem a IA. Embora o grupo de pareamento humano seja comparação, o grupo PP também não usou LLM, mas o grupo IA não é medido sem LLM de forma explícita.

## Artigo 02 — 2-A_Pedagogical_Design_Framework_for_Applying_GenAI_in_Python_Programming_Teaching.pdf

- **Tipo de estudo** [AMBÍGUO]: Proposta de framework de design pedagógico com estudo piloto descritivo, sem grupo controle; poderia ser classificado como relato de experiência. Autores dizem 'pilot study'.
- **LLM utilizada** [AMBÍGUO]: O artigo fala genericamente em 'GenAI' e não nomeia o modelo/ferramenta generativa usada pelos alunos. PaddleNLP Taskflow e Hugging Face são ferramentas de PLN usadas no caso; ChatGPT e DeepSeek aparecem apenas como exemplos de uso geral na introdução.
- **Tarefa pedagógica** [AMBÍGUO]: O artigo é um framework; o papel concreto da GenAI na tarefa (além do código de análise de sentimento) é descrito de modo geral, sem detalhar prompts ou tarefa específica.
- **Atividade do aprendiz mediada** [AMBÍGUO]: O desenho não detalha em que etapa exata a GenAI intervém; inferência a partir do desenho de ensino (execução de código pronto, explicação gradual, registro de interações).
- **Papel da LLM** [AMBÍGUO]: Papel descrito de forma conceitual; o texto também cita questionamento socrático como possibilidade (p. 2), mas não como configuração do estudo.
- **Grau de restrição** [AMBÍGUO]: Uso guiado pelo professor: código mínimo (<=10 linhas) em ambiente pré-configurado, 'primeiro rodar, depois entender', log obrigatório de interações, proibição de cópia sem compreensão e verificação oral. Ao aluno cabe executar/modificar o código, formular perguntas à IA, registrar modificações e justificá-las e apresentar oralmente a lógica. Classificação inferida.
- **Competência-alvo** [AMBÍGUO]: A competência é declarada, mas o piloto não a mediu (sem escalas de pensamento computacional); a medida foi interesse.
- **Mudança de avaliação declarada** [AMBÍGUO]: Não está claro se o sistema de avaliação da Tabela II foi aplicado no piloto ou é parte do framework proposto; a verificação oral é apresentada como prática docente (Seção IV.C).

## Artigo 03 — 3-Adaptive vs. planned metacognitive scaffolding for computational.pdf

- **Tipo de estudo** [AMBÍGUO]: Autores declaram quase-experimental pré/pós-teste com três grupos e também 'mixed-methods' (resumo); porém houve atribuição aleatória aos grupos, o que se aproxima de experimento. Mantido o rótulo declarado.
- **Mudança de avaliação declarada** [AMBÍGUO]: Trata-se de implicação prática para o professor, não de mudança de método de avaliar estudantes efetivada no estudo.
- **Efeito diferencial reportado** [INCOMPLETO]: Pré-teste foi covariável; não há análise de interação nem segmentação por nível prévio. Observação isolada: 'novice support' é mencionada na discussão (p. 17), sem dado do estudo.

## Artigo 04 — 4-Advancing_Robotics_Programming_Education_With_AI_Virtual_Simulation_and_LLM-Assisted_Learning.pdf

- **Tipo de estudo** [AMBÍGUO]: Divisão em dois grupos no ciclo de 2025 (a seção de resumo fala em randomized experimental and control groups; a análise longitudinal compara coortes de anos anteriores sem LLM). Não há detalhe do procedimento de randomização no corpo do texto; também inclui survey TAM e desenvolvimento de plataforma. Rótulo alternativo: estudo de desenvolvimento de ferramenta com avaliação.
- **Mudança de avaliação declarada** [AMBÍGUO]: Não fica claro se foi mudança motivada pela LLM e se as notas da Tabela I vêm desta avaliação ou das tarefas de simulação.
- **Desempenho medido sem LLM** [AMBÍGUO]: O texto descreve avaliação final com a IA desativada, mas as pontuações reportadas (Table I) são das 'simulation tasks' com 'AI assistant remains active'. Não fica claro se há medida sem LLM nos resultados. O grupo controle (sem LLM) foi comparado na mesma pontuação, mas as tarefas de simulação são o contexto de uso da LLM; marcado Não por precaução.

## Artigo 05 — 5-AI in the classroom Exploring students’ interaction with ChatGPT in programming learning.pdf

- **Avaliação de impacto** [AMBÍGUO]: Mediu aprendizagem (pós-testes), mas RQ4 trata de associação entre perfis e desempenho; RQ2 avalia efeito das intervenções nos perfis de interação, não na aprendizagem. Não há linha de base de aprendizagem nem grupo sem ChatGPT.
- **Competência-alvo** [AMBÍGUO]: O foco é o comportamento de interação e o desempenho em conceitos Python (variáveis, laços, listas, arquivos); a competência não é formulada como objetivo de aprendizagem.

## Artigo 06 — 6-An Australian cross-sectional study exploring the potential role of generative AI in high school computer programming education.pdf

- **Competência-alvo** [AMBÍGUO]: O estudo mede a capacidade de completar tarefas de programação; fala de pensamento computacional e resolução de problemas na discussão, mas sem medir essas competências diretamente.
- **Dependência investigada** [AMBÍGUO]: Sobredependência aparece na discussão como interpretação da análise qualitativa de prompts (n=7) e da queda de desempenho nas tarefas avançadas, e figura na conclusão; não foi hipótese nem medida planejada. Por isso, ambíguo: a análise qualitativa de prompts toca o tema, mas sem instrumento específico.

## Artigo 07 — 7-An experimental study of structured generative AI integration to mitigate pedagogical, cognitive, and ethical barriers in programming education.pdf

- **Papel da LLM** [AMBÍGUO]: O artigo não nomeia um papel único (tutor, par etc.); 'scaffold' é o termo mais próximo.
- **Dependência investigada** [AMBÍGUO]: Não há medida explícita de dependência ou perda de habilidade. Os índices CEI/PASI medem comportamentos de aceitação passiva versus engajamento ativo e o texto menciona 'shallow reliance' e 'overreliance' (p. 2) como motivação; leitura mais provável: risco tratado como motivação e interpretação dos logs, não como objeto investigado.
- **Desempenho medido sem LLM** [AMBÍGUO]: O artigo não informa se o pós-teste foi feito sem acesso ao ChatGPT; ambos os grupos usaram ChatGPT nas atividades e não há grupo sem LLM.
- **Efeito diferencial reportado** [INCOMPLETO]: Sem análise de interação por nível prévio; homogeneidade de inclinações testada apenas como pressuposto (p. 9).

## Artigo 08 — 8-Analyzing_the_Learning_Effectiveness_of_Generative_AI_for_Software_Development_for_Undergraduates_in_Sri_Lanka.pdf

- **Tipo de estudo** [AMBÍGUO]: Grupo único com pré, meio e pós-teste, sem grupo controle; os autores não declaram o tipo de estudo.
- **LLM utilizada** [INCOMPLETO]: O artigo não nomeia a ferramenta usada pelos participantes; ChatGPT, code-davinci-002 e gpt-3.5-turbo aparecem só na revisão de literatura.
- **Tarefa pedagógica** [AMBÍGUO]: O artigo não descreve com precisão o que a ferramenta fez.
- **Disciplina ou contexto** [INCOMPLETO]: Duração da intervenção e intervalo entre os testes não informados.
- **Atividade do aprendiz mediada** [AMBÍGUO]: O artigo não detalha em que etapas a ferramenta interveio.
- **Papel da LLM** [AMBÍGUO]: Papel não descrito explicitamente.
- **Grau de restrição** [AMBÍGUO]: Não há descrição de restrições ou orientação sobre o uso; o aluno resolveu a questão do teste intermediário com a ferramenta disponível. O que restou ao aluno não é descrito.
- **Competência-alvo** [AMBÍGUO]: 
- **Desempenho medido sem LLM** [AMBÍGUO]: O artigo não afirma explicitamente que o pós-teste foi feito sem a ferramenta, mas o descreve como semelhante ao pré-teste e avaliando habilidades 'post-Generative AI intervention'.
- **Retenção** [AMBÍGUO]: Os autores falam em retenção, mas não informam o intervalo após a intervenção; não é possível confirmar medida tardia.

## Artigo 09 — 9-Beyond Code Leveraging ChatGPT to Enhance (Not Replace) TraditionalProgramming Education.pdf

- **Ano** [AMBÍGUO]: O artigo não traz data de publicação explícita; 2024 é inferido pelas referências mais recentes (2024) e pelo curso 2023/2024.
- **Tipo de estudo** [AMBÍGUO]: Combina revisão de literatura, comparação de desempenho de ChatGPT com notas de alunos e survey de percepção; sem intervenção nem grupo de controle. Poderia ser estudo observacional/exploratório.
- **Tarefa pedagógica** [AMBÍGUO]: O estudo não implementa uma tarefa pedagógica com a LLM; ela é avaliada como solucionadora de tarefas e como recurso percebido. Tutoria/explicação aparecem apenas na literatura revisada e em recomendações.
- **Nível de ensino** [AMBÍGUO]: Termo original 'university programming course' / 'non-computing students'; mapeado para graduação, não há menção explícita a 'undergraduate'.
- **Disciplina ou contexto** [INCOMPLETO]: N da Tarefa 2 não informado; duração da disciplina não detalhada além de 'semestre'.
- **Benefícios reportados** [AMBÍGUO]: Os benefícios dos alunos com ChatGPT não foram medidos diretamente; os dados de melhora são do curso como um todo. Parte das afirmações vem da literatura revisada.
- **Limitações reportadas** [INCOMPLETO]: Não há seção de limitações do estudo; limitações do estudo (N=24, sem demografia, sem medida de uso) foram inferidas apenas parcialmente do que o texto declara.
- **Atividade do aprendiz mediada** [AMBÍGUO]: Estudo não fez intervenção; atividades descritas na discussão e na literatura (Brender et al.) sobre como alunos usam o ChatGPT.
- **Papel da LLM** [AMBÍGUO]: Papel não definido por desenho de intervenção.
- **Competência-alvo** [AMBÍGUO]: Foco em habilidades fundamentais e compreensão conceitual, sem competência única especificada no desenho.
- **Desempenho medido sem LLM** [AMBÍGUO]: Há notas de alunos (sem informar se usaram ou não ChatGPT), mas não como medida de desempenho sem LLM em desenho controlado.

## Artigo 12 — 12-Challenging_the_Confirmation_Bias_Using_ChatGPT_as_a_Virtual_Peer_for_Peer_Instruction_in_Computer_Programming_Education.pdf

- **Nível de ensino** [AMBÍGUO]: Termo original: 'Computer Science classes' / 'computer science students' / 'initial' (CC1 = introdução à computação). O artigo não diz explicitamente 'undergraduate'; o mapeamento para graduação é inferido do contexto de disciplina inicial de Ciência da Computação em universidade.
- **Disciplina ou contexto** [INCOMPLETO]: Duração da intervenção não informada (apenas 'same period' e 'study duration was limited'). Universidade Federal do Espírito Santo (Brasil). N=160 calculado a partir de 4 x 40.
- **Resultados reportados** [INCOMPLETO]: 'Group A' não é definido formalmente (presumivelmente CC1Ma e CC1Mc). Média na Fig. 3 não é identificada como nota de qual avaliação. Não há médias de pré/pós nem tamanhos de efeito.
- **Atividade do aprendiz mediada** [AMBÍGUO]: O artigo não especifica em quais etapas do ato de programar o ChatGPT interveio; é inferência a partir do uso como 'par de estudo' que responde dúvidas.
- **Grau de restrição** [AMBÍGUO]: Não há configuração do ChatGPT nem roteiro de prompts descritos; a única restrição é a mediação do professor, que validava interações e intervinha quando faltavam habilidades básicas ou a IA falhava. O que restou ao aluno: realizar as atividades e avaliações individualmente, formular perguntas ao ChatGPT e interpretar as respostas. As avaliações foram individuais, sem materiais de referência ou ajuda externa (p. 4, Seção III.F).
- **Competência-alvo** [AMBÍGUO]: O estudo mira habilidades de programação e compreensão conceitual sem especificar uma competência mais precisa; a Introdução fala em aprendizagem ativa e pensamento de ordem superior apenas em referência à literatura.
- **Desempenho medido sem LLM** [AMBÍGUO]: As avaliações foram individuais e sem ajuda externa, o que implica sem LLM; porém as tarefas de programação ('assignments') podem ter sido feitas com o ChatGPT nas turmas CC1Mb/CC1Md, o artigo não esclarece. Resultado: pós-teste maior nas turmas com ChatGPT (p ≤ 0,01).
- **Fatores do estudante analisados** [AMBÍGUO]: O diagnóstico foi usado para formar as duplas nas turmas CC1Ma e CC1Mc, não como fator de análise de efeito. O professor relata que os alunos careciam de habilidades básicas (p. 6), de forma qualitativa.
- **Efeito diferencial reportado** [INCOMPLETO]: Não é análise de ganho por perfil; é observação geral sobre estudantes iniciantes.

## Artigo 13 — 13-ChatGPT in Introductory Programming Counterbalanced Evaluation of CodeQuality.pdf

- **Tarefa pedagógica** [AMBÍGUO]: O desenho só dá acesso ao ChatGPT nas tarefas; as tarefas pedagógicas específicas vêm das percepções.
- **Nível de ensino** [AMBÍGUO]: Termo original: 'students enrolled in the CS1 course at a large university', 'first-semester freshmen'; inferência por university.
- **Disciplina ou contexto** [INCOMPLETO]: Duração da intervenção em semanas não informada.
- **Atividade do aprendiz mediada** [AMBÍGUO]: Depuração aparece na percepção dos alunos; o desenho não especifica etapas.
- **Papel da LLM** [AMBÍGUO]: O artigo não descreve formalmente um papel; inferido do uso relatado.
- **Grau de restrição** [AMBÍGUO]: Não há descrição de configuração, roteiro de prompts ou restrições; o aluno poderia usar o ChatGPT à vontade nas tarefas. O que restou ao aluno não é detalhado.
- **Competência-alvo** [AMBÍGUO]: Foco em qualidade de código, eficiência e compreensão conceitual; sem competência específica declarada.
- **Fatores do estudante analisados** [INCOMPLETO]: Os fatores foram comparados entre grupos como linha de base; não foram usados para segmentar efeitos. Os autores também citam que não controlaram experiência prévia (5.1).
- **Efeito diferencial reportado** [INCOMPLETO]: Fatores analisados só como linha de base; nenhuma análise de efeito diferencial por característica.

## Artigo 14 — 14-ChatGPT in Programming Education An Empirical Study on Its Impact onStudent Performance, Creativity, and Teamwork.pdf

- **Ano** [AMBÍGUO]: Publicado online em 23/12/2025, mas a citação da revista indica volume 2026. Usada a data de publicação.
- **Tipo de estudo** [AMBÍGUO]: Estudo 1 é survey correlacional (N=56); Estudo 2 é experimento crossover contrabalanceado com 9 alunos, avaliação de projetos e grupo focal. Os autores não rotulam o tipo de estudo; combinação quanti+quali em dois estudos.
- **Papel da LLM** [AMBÍGUO]: Papel não definido por desenho; os papéis vêm do uso relatado pelos alunos. Na conclusão os autores recomendam o papel de consultor.
- **Grau de restrição** [AMBÍGUO]: Estudo 1: uso livre, sem restrição. Os alunos receberam instrução inicial sobre prompts e uso responsável (leve orientação). Estudo 2: acesso à versão gratuita padrão e livre, alternando com condição sem ChatGPT. O aluno desenvolvia o projeto inteiro, podendo aceitar código pronto da LLM.
- **Mudança de avaliação declarada** [AMBÍGUO]: A defesa prática já existia e foi descrita como forma de avaliar habilidades mesmo com uso de ChatGPT; não é mudança declarada causada por LLM de forma explícita. Exame oral é citado na introdução como recomendação geral de professores, não dos autores.
- **Fatores do estudante analisados** [AMBÍGUO]: A nota final é desfecho do curso, não característica prévia; não foram analisados nível prévio, gênero ou familiaridade com IA. Os autores discutem que alunos de alto desempenho usam menos e interpretam como nível de preparação.
- **Efeito diferencial reportado** [AMBÍGUO]: Relaciona uso com desempenho posterior (nota final), sem efeito diferencial sobre ganhos por fator prévio; interpretação dos autores sem apoio estatístico.

## Artigo 16 — 16-Code suggestions and explanations in programming learning Use ofChatGPT and performance.pdf

- **Tipo de estudo** [AMBÍGUO]: Autores declaram métodos mistos e 'experimento controlado'. Mas os grupos vieram de turmas/semestres distintos (set-dez 2022 e mar-jun 2023), sem atribuição aleatória, o que se aproxima de quase-experimento. Mantido o rótulo declarado (quantitativo de notas + entrevistas com AHP).
- **Resultados reportados** [AMBÍGUO]: Texto e tabela divergem em detalhes: o texto cita que C vs B não diferiu em Reading/Writing Semantics, mas a Tabela 7 mostra ChatGPT 57,92 vs SO 51,14 e 59,04 vs 41,72; rótulos de grupos inconsistentes; o texto diz 'difference of 3,36' para Writing Templates enquanto a tabela dá 64,48 vs 42,40.
- **Grau de restrição** [AMBÍGUO]: Estudantes usaram a versão gratuita do ChatGPT sem treinamento de prompts, apenas informados dos riscos de alucinação; em uma aula foi abordado o uso do ChatGPT (Fig. 1 referenciada, mas a figura trata de população escolar). Não está claro se havia restrições durante os quizzes (o texto diz que não recebiam assistência do ChatGPT durante os quizzes). O aluno escreve os scripts R e usa o ChatGPT como consulta.
- **Competência-alvo** [AMBÍGUO]: Estudo visa proficiência em dplyr em quatro etapas (Reading/Writing Semantics e Templates), sem competência transversal específica.
- **Desempenho medido sem LLM** [AMBÍGUO]: Autores afirmam que não havia ChatGPT durante os quizzes; não fica explícito se os alunos usaram recursos externos. Resultado: ChatGPT 60,04% vs base 46,04% e SO 52,6%.
- **Fatores do estudante analisados** [INCOMPLETO]: GPA anterior e experiência prévia em programação são descritos por grupo e usados para argumentar homogeneidade/diferenças entre turmas (e a experiência prévia 'afeta negativamente' o desempenho nas entrevistas sobre Stack Overflow, p. 12), mas não foram usados como moderadores ou controles na regressão. Entrevistados são descritos como novatos. Conclusão: nenhum fator formalmente analisado.

## Artigo 17 — 17-CodeTailor LLM-Powered Personalized Parsons Puzzles for EngagingSupport While Learning Programming.pdf

- **Versão ou variante** [INCOMPLETO]: Informa 'GPT-4' mas não o snapshot/data nem parâmetros.
- **Atividade do aprendiz mediada** [AMBÍGUO]: A LLM intervém quando o aluno trava ao escrever código com erros (depuração/correção); o aluno resolve o puzzle; também 'explicação/compreensão de código' discutida em 7.3.
- **Competência-alvo** [AMBÍGUO]: O estudo mira aprendizagem de programação com apoio ativo; pensamento algorítmico é tratado só em trabalhos futuros (7.3).

## Artigo 18 — 18-Coding Error-Based Reflective Learning with ChatGPT A Study on Higher-order Thinking Skills in Programming Education.pdf

- **Avaliação de impacto** [AMBÍGUO]: O instrumento é escala Likert autorrelatada de HOTS, não teste de desempenho em programação; tratado como medida de habilidade pelos autores.
- **Desempenho medido sem LLM** [AMBÍGUO]: O grupo de controle fez a reflexão tradicional sem ChatGPT, porém a medida é autorrelato, não desempenho.
- **Efeito diferencial reportado** [INCOMPLETO]: Nenhuma análise de efeito diferencial por nível inicial; sem interação reportada. Conclusão cita 'novice and experienced programmers' sem dado.

## Artigo 19 — 19-Comparing_the_Effects_of_Instructor_Manual_Feedback_and_ChatGPT_Intelligent_Feedback_on_Collaborative_Programming_in_Chinas_Higher_Education.pdf

- **Atividade do aprendiz mediada** [AMBÍGUO]: O feedback avalia o código já escrito e sugere melhorias, o que se aproxima de revisão/depuração; o artigo fala em monitoramento e reflexão estimulados (p. 9). A LLM não interveio na escrita do código em si.
- **Desempenho medido sem LLM** [AMBÍGUO]: O artigo não diz se o pós-teste foi feito sem acesso ao ChatGPT; como os estudantes não interagiam diretamente com a LLM, interpretei que as medidas ocorreram sem LLM disponível, mas não está explícito.
- **Efeito diferencial reportado** [INCOMPLETO]: O conhecimento prévio foi usado como controle e para pareamento, e o artigo não analisa se o efeito do feedback variou conforme esse fator.

## Artigo 20 — 20-Comparing the Impact of Individual- and Team-Based ChatGPT Collaborationon High School Students' Cognitive Competencies in Programming Education.pdf

- **Avaliação de impacto** [AMBÍGUO]: As medidas são questionários Likert autorrelatados de pensamento crítico, solução de problemas, criatividade e comunicação, não desempenho em programação. Marcado Sim por avaliar mudança pré-pós em competências, mas é autopercepção; os próprios autores reconhecem a limitação.

## Artigo 21 — 21-Computer_Science_Education_in_ChatGPT_Era_Experien.pdf

- **Versão ou variante** [AMBÍGUO]: Versão recomendada/usada era GPT-3.5, mas os autores admitem que alguns alunos podem ter usado GPT-4 e não controlaram isso.
- **Grau de restrição** [AMBÍGUO]: Uso livre pelo aluno, sem treinamento ou roteiro de prompts. Mas o desenho restringiu o contexto: tarefas elaboradas para dificultar respostas diretas do ChatGPT, defesa interativa, extensão sem ChatGPT em laboratório e provas em papel. Ao aluno restou escrever, entender e defender o código.
- **Competência-alvo** [AMBÍGUO]: A avaliação mede desempenho em programação; competências como pensamento crítico são citadas como justificativa da defesa, não medidas.
- **Dependência investigada** [AMBÍGUO]: Uma das motivações é verificar uso sem hesitação (Fig. 4: 21 de 69 usaram regularmente) e a perda de habilidades é discutida como preocupação; porém não há medida de dependência ou de perda de habilidade. Direção futura: "students' reliance on technology" (p. 19).

## Artigo 22 — 22-DBox Scaffolding Algorithmic Programming Learning through Learner-LLMCo-Decomposition.pdf

- **Versão ou variante** [INCOMPLETO]: Sem versão para ChatGPT e Copilot usados no baseline.
- **Dependência investigada** [AMBÍGUO]: Não há medida formal de dependência; a análise de cópia/atalhos no baseline e de reação a erros do DBox (todos os 16 que viram erros os identificaram) é qualitativa/descritiva. Pode ser lido como Não.

## Artigo 23 — 23-Design and Empirical Research of Personalized Programming Teaching System Based on Generative AI.pdf

- **LLM utilizada** [AMBÍGUO]: Nenhum LLM comercial nomeado; sistema próprio de 'generative AI'.
- **Competência-alvo** [AMBÍGUO]: Sem competência específica; abstract cita habilidade de programação.
- **Desempenho medido sem LLM** [AMBÍGUO]: Medidas feitas com o sistema; não há avaliação sem o sistema.

