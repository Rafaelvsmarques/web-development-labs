# Ordens de serviço — Django
Forms, views, templates, ORM, sessão, autenticação e CSRF. Estudo de CRUD parcial com criação, consulta e finalização; sem divisão por usuário ou SLA. Uso local com dados fictícios. Python 3.11+:
```sh
python -m venv .venv
python -m pip install -r requirements.txt
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
python manage.py test
```
Ative o ambiente virtual antes de instalar. O modo DEBUG e a chave de demonstração não são apropriados para produção. Bootstrap 5 é uma opção local: execute `npm install && npm run assets` na pasta antes de iniciar o servidor. Sem esse passo o CSS próprio mantém a interface utilizável. Sem CDN ou conta externa.

## English

Django forms, views, templates, ORM, sessions, authentication and CSRF. Partial CRUD (create, inspect and complete), no per-user isolation or SLA. Local synthetic data only. Activate the virtual environment before installing; DEBUG and the demo key are not production settings. Bootstrap is optional; use the commands above.
