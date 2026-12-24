# Núcleo TI — MVP 0.1

Projeto integrador de Rafael Marques, em implementação incremental. Este primeiro recorte reúne login, inventário, chamados, dashboard e API REST com persistência SQLite e controle de acesso por usuário. Interface inicial Django, NÃO Angular ainda. Escopo completo: [projeto integrador](../docs/PROJETO_INTEGRADOR.md).

## Rodar localmente
Python 3.12 recomendado. Dados fictícios exclusivamente.

```sh
python -m venv .venv
# Ative o ambiente conforme o seu sistema
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
```

Acesse http://127.0.0.1:8000, entre como gestor (superusuário de teste), e crie contas fictícias pelo Django Admin. Solicitantes comuns veem apenas seus ativos/chamados; staff atua como técnico, superusuário como gestor. O painel mostra contagens do escopo autorizado. Use os links da API para cadastrar ativos como gestor, criar chamados e testar transições aberto → em atendimento → resolvido como técnico. A autenticação usa sessão e CSRF. Não há exclusão destrutiva. A configuração é só para laboratório local. Use uma chave de ambiente própria; não exponha o servidor.

```sh
python manage.py makemigrations --check --dry-run
python manage.py check
python manage.py test
```

### Limites
Sem Angular, RAG, agentes, observabilidade integrada, SLA, documentos ou cadeia de custódia nesta versão. Permissões de técnicos abrangem a organização fictícia única; não é segregação multiempresa nem segurança de produção. Sem hospedagem pública do backend, sem APIs pagas. Não declarar testes aprovados até a execução.

## English
Incremental IT management MVP: session login, asset inventory, tickets, scoped dashboard, REST API and SQLite. The initial frontend uses Django templates; Angular and advanced AI/governance modules remain planned. Use the setup and tests above with fictional local data. No production deployment or institutional claims.
