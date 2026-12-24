# Desenvolvimento Web — laboratórios

Sete projetos de prática de frontend e backend, organizados em pastas independentes. Objetivos pequenos, código inspecionável e dados fictícios. Projetos desenvolvidos com assistência de IA para estudo; não representam trabalhos de clientes nem submissões oficiais aos cursos de referência.

| Projeto | Prática |
| --- | --- |
| [Controle de despesas](expense-tracker/) | JavaScript, DOM, LocalStorage |
| [Catálogo de equipamentos](product-catalog/) | React, Vite, componentes e estado |
| [Painel administrativo](admin-dashboard/) | Angular, TypeScript, signals |
| [Consulta de serviços](api-browser/) | Vue, fetch, JSON e estados de erro |
| [Oficina Digital](service-landing/) | HTML, Tailwind CSS, JavaScript |
| [Ordens de serviço](service-orders/) | Django, ORM, sessão, Bootstrap opcional |
| [Inventário](inventory-api/) | Django REST Framework, SQL, PostgreSQL opcional |

Cada pasta possui seu próprio README e instruções. Os projetos são independentes; não instale tudo se quiser estudar apenas um.

## Referências de aprendizagem

- [CS50 Web](https://cs50.harvard.edu/web/) — Python, Django, JavaScript e SQL.
- [The Odin Project](https://github.com/TheOdinProject/curriculum) — progressão de fundamentos a aplicações.
- [Frontend Mentor](https://www.frontendmentor.io/learning-paths) — prática de interface e responsividade; usar desafios gratuitos.
- [Curso em Vídeo](https://www.cursoemvideo.com/) — associação aos estudos de HTML/CSS, Git e JavaScript.

Não copiamos projetos de estudantes; os problemas, dados e implementações são próprios deste laboratório, com assistência de IA declarada.

## Testes

```sh
node --test expense-tracker/logic.test.mjs product-catalog/src/catalog.test.mjs api-browser/src/search.test.mjs service-landing/src/quote.test.mjs
node --experimental-strip-types --test admin-dashboard/src/metrics.test.ts
python -m compileall -q service-orders inventory-api
```

A lógica JavaScript/TypeScript foi validada localmente (7 testes passaram). A compilação sintática Python passou. [CI de 24/12/2026 — 7/7 jobs aprovados](https://github.com/Rafaelvsmarques/web-development-labs/actions/runs/51658278893): testes de despesas, builds e testes React, Angular, Vue e Tailwind, migrações/verificações/testes Django e DRF com SQLite. PostgreSQL opcional, Bootstrap local e navegador ponta a ponta ainda não foram verificados. Sem implantação pública ou compromisso financeiro.

## Próximo passo

[Escopo do projeto integrador](docs/PROJETO_INTEGRADOR.md) · [Trilha de 21 projetos](docs/TRILHA_21_PROJETOS.md) · [Portfólio interativo](https://rafaelvsmarques.github.io/).

## English

Seven independent, documented frontend and backend learning labs with synthetic data and disclosed AI assistance. Each directory has its own instructions; install only the project you want to run. The original references remain credited. The labs are not client projects, classroom submissions or production deployments. See the CI evidence, the 21-project learning path and the proposed integrated IT management project above.

## Fundamentos de Python / Python fundamentals

[Calculadora, conversor e controle de notas](python-basics/) — três práticas iniciantes independentes, com biblioteca padrão e testes. Three beginner learning exercises with standard-library Python and tests.

[Continuação da trilha acadêmica: 24 itens](docs/CONTINUACAO_24_PROJETOS.md) · [Continuation of the learning path](docs/CONTINUACAO_24_PROJETOS.md).

## Núcleo TI — MVP incremental

[Primeiro recorte funcional em implementação](nucleo-ti/) — login, ativos, chamados, API REST e dashboard Django/SQLite. Angular e demais módulos permanecem no planejamento. See the MVP instructions and limitations.
