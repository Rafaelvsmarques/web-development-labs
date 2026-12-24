# Projeto integrador — Núcleo de Gestão de TI e IA Aplicada (Núcleo TI)

**Proposta original de portfólio de Rafael Marques · Escopo acadêmico · Não implementado nesta fase**

## Problema e proposta de valor

Uma pequena organização precisa centralizar o ciclo de vida de ativos de TI, atendimento técnico, incidentes, documentação e decisões de governança. Informações dispersas dificultam acompanhar custos, SLA, riscos, capacitação e justificativas de decisão. Construir uma plataforma de laboratório, inteiramente local, com dados sintéticos, para demonstrar o ciclo completo do desenvolvimento de sistemas e da gestão de TI. A IA é um módulo opcional de assistência fundamentada; os processos essenciais operam sem LLM. Não é plataforma homologada nem solução comercial pronta.

## Escopo e módulos

| Módulo | Funcionalidade | Evidência de aceite |
|---|---|---|
| Portal | interface responsiva, acessível, autenticação, navegação por permissões | usuário sem permissão não acessa ações administrativas |
| Ativos e inventário | CRUD, criticidade, histórico, ciclo de vida, setores | unicidade patrimonial, filtros e testes de transição |
| Central de atendimento | abertura, classificação, prioridade, fila, SLA de demonstração e aprovação | cenários sintéticos com prazos e estados verificáveis |
| Observabilidade | importação de métricas de serviços locais e incidentes | alerta e recuperação, latência e disponibilidade amostral |
| Gestão de mudanças | solicitação, risco, aprovação humana, plano de reversão | ações auditadas, matriz de risco e segregação de papéis |
| Documentos | extração local e revisão humana, cadastro de políticas | rejeição de arquivos inválidos; exportação só de aprovados |
| Evidências | hash SHA-256, cadeia de custódia fictícia, exportação e âncoras | adulteração detectável, sem promessa jurídica |
| Indicadores e gestão | SLA, backlog, custos simulados, riscos, capacidade, qualidade e relatórios CSV | cálculos reproduzíveis; distinção de dado sintético e real |
| Base de conhecimento | pesquisa lexical inicial, RAG opcional, citações e abstenção | respostas sem fonte não são publicadas; comparação com baseline |
| Agentes controlados | sugestões de procedimentos, aprovação explícita e registro | nenhuma ação externa automática; teste de injeção de prompt |
| Trilhas de aprendizagem | artigos, exercícios e checklist de habilidades | material autoral de prática e feedback manual |

## Arquitetura proposta

- Frontend: Angular/TypeScript (portal administrativo); componentes, acessibilidade, formulários reativos, estados de erro, testes. React é aprofundamento nos laboratórios existentes, não segundo frontend redundante.
- Backend: Python/Django REST Framework, autenticação de sessões, autorização por papéis, CSRF, validações e APIs versionadas. SQL: SQLite na primeira fase, PostgreSQL local opcional posteriormente.
- Serviços auxiliares isolados: importação de métricas Prometheus local, processamento de documentos com limites, registro de evidências sintéticas. Reutilizar funções existentes somente após avaliar licenças, testes e dependências.
- IA local: RAG lexical como fallback, embeddings locais opcionalmente, modelo via Ollama apenas mediante orçamento de memória/CPU e disponibilidade. Fonte identificada, citações verificáveis, abstenção, revisão humana e trilha de decisão. Sem enviar dados a provedores externos.
- Infra: Git, CI, contêineres locais opcionais, credenciais por ambiente (sem segredos no Git), backups testados, logs estruturados e monitoramento. Sem hospedagem paga.

## Requisitos não funcionais

- Todas as rotas de negócio funcionam sem IA; instalação local documentada. Nenhuma dependência obrigatória de serviço pago.
- Autenticação, autorização e validação no servidor; usuário comum, técnico e gestor com escopos distintos. Testes negativos de acesso indevido; isolamento entre áreas até implementação multiempresa explicitamente validada.
- Somente dados fictícios. Minimização de campos, retenção demonstrativa, classificação da informação, proteção de chaves e revisão de ameaças; não incluir dados de processos judiciais.
- Testes unitários, de API, migrações, integração, acessibilidade e execução ponta a ponta. Registrar data, versão, ambiente e resultado real; métricas somente após medição.
- Orçamento em reais simulado, sem transferência ou compra. Estabelecer indicadores reproduzíveis de operação (SLA, MTTR, disponibilidade amostral, custo estimado e capacidade).
- Acessibilidade e responsividade: navegação teclado, nomes acessíveis, contraste e telas pequenas. PT-BR como base; versão EN técnica posteriormente.

## Conexão com formação e cursos

| Formação/curso | Aplicação demonstrável |
|---|---|
| ADS / graduação em TI conforme currículo | requisitos, UML simplificada, arquitetura em camadas, desenvolvimento web, modelagem relacional, testes e versionamento |
| MBA Gestão e Governança de TI | matriz RACI, catálogo de serviços, riscos, indicadores, gestão de mudanças, custo/capacidade, continuidade, controles e plano de melhoria |
| Formação prática Microlins | inventário, manutenção e diagnóstico de equipamentos, redes e documentação |
| Curso em Vídeo HTML5/CSS3 módulo 1 (40h) | interface semântica e responsiva |
| Curso em Vídeo JavaScript (40h) | eventos, formulários, validação e interação |
| Curso em Vídeo Git e GitHub (20h) | commits reais, branches, revisão e CI |
| Curso em Vídeo IA módulo 01 VIP (em andamento no último registro) | avaliação do assistente e limitações |
| DIO Bradesco Agentes de IA do Zero à Prática (55h, em andamento no último registro) | ferramentas controladas, agentes, supervisão humana e guardrails |
| Fundamentos da IA generativa; A Era da IA: Machine Learning, LLMs, IA Generativa e Agentes; O que são IAs Generativas (currículo) | experimentos de recuperação, métricas, comparação de respostas e limites |
| Identidade, Acesso e Segurança (currículo) | credenciais, controles de autorização, revisão de ameaças, logs e testes negativos |
| Experiência em suporte, redes, sistemas e perícia digital | casos de uso, observabilidade, rastreabilidade, cadeia de custódia fictícia, documentação técnica |
| Experiência em ensino, comercial e indicadores | base de conhecimento didática, indicadores operacionais e comunicação de resultados |

Esta matriz cobre as formações e cursos identificados no currículo e nos relatórios de 24/12/2026; não inventa disciplinas, certificados ou conclusões. Acrescentar cursos novos após comprovação no histórico acadêmico. Frameworks novos são práticas propostas, não competências já certificadas.

## Entregas e etapas

1. Definição do produto: personas (técnico, gestor, solicitante), requisitos Mínimo/Importante/Posterior, histórias, critérios de aceite, diagrama C4, modelo relacional e ADRs.
2. MVP de programação: autenticação, cadastro de ativos, chamados, dashboard básico, banco, API, testes.
3. Gestão de TI: catálogo de serviços, SLA demonstrativo, mudanças, riscos, custos, indicadores e relatório.
4. Confiabilidade: métricas locais, controles de arquivos, auditoria e recuperação. Segurança por desenho; relação ameaças-controles-testes.
5. IA aplicada: baseline lexical, conjunto rotulado de 30 casos sintéticos, RAG opcional e agente que sugere sem executar. Medir acerto de referências, abstenção e falhas; nenhum número pré-fabricado.
6. Integração final: revisão de dependências e licenças, migrações, testes end-to-end, instrução de reprodução, demo local filmável e relatório honesto.
7. Publicação: README objetivo, inventário de funcionalidades/limitações, demonstração estática opcional que não simula backend ativo. Sem alteração do site principal sem decisão posterior.

## Critérios de conclusão

- Instalação limpa reproduzível; migração concluída; cenários CRUD e permissões aprovados.
- Requisitos rastreados a implementação e teste. SLA e custos demonstrativos calculados corretamente.
- Testes de carga, segurança e IA somente declarados se realmente executados, com metodologia e limites.
- Dados sintéticos exclusivamente; nenhuma alegação de conformidade, produção, homologação, certificação ou prestação de serviço institucional.
- Demonstração compreensível em 5 minutos: abertura do chamado, inventário associado, triagem, mudança aprovada, métrica e recomendação com fonte.
- Relatório de gestão com backlog, indicadores e plano de melhoria.
- README bilíngue conciso, transparência sobre assistência por IA e fontes. 

## English — integrator scope

Original portfolio proposal: integrated IT and applied AI management platform. It is a scope, not an implemented product. Proposed modules cover asset inventory, service desk, incident tracking, observability, change management, documents, simulated evidence and governance metrics. Optional local AI offers grounded assistance with human review; essential workflows operate without an LLM. Suggested stack: Angular/TypeScript, Django REST, SQLite/PostgreSQL, local observability and reproducible automated tests. Use only synthetic data, no paid services, no production or institutional compliance claims. Acceptance: clean installation, migrations, permissions and CRUD tests, traceability, reproducible metrics, documented AI evaluation when actually run, and a concise bilingual README.

## Implementação incremental — 24/12/2026

[MVP 0.1](../nucleo-ti/) — login, ativos, chamados, painel Django e API REST; migração e testes incluídos. A arquitetura Angular e demais módulos ainda são futuros. Consultar CI antes de declarar aprovação. The first implementation slice is available; the full scope remains planned.
