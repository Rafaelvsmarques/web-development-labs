# Inventário de equipamentos — Django REST Framework
CRUD autenticado de ativos sintéticos, código patrimonial único, filtros, busca e paginação. Banco SQLite por padrão; PostgreSQL opcional via POSTGRES_DB, POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_HOST e POSTGRES_PORT. Nenhuma credencial real no repositório. Não é um inventário de produção (não há RBAC detalhado, logs de auditoria nem TLS).
```sh
python -m venv .venv
python -m pip install -r requirements.txt
python manage.py makemigrations --check --dry-run
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 127.0.0.1:8000
python manage.py test
```
Ative o ambiente virtual antes de instalar. Acesse /api/assets/ e autentique-se pela interface DRF após iniciar o servidor. Credenciais locais apenas; DEBUG habilitado para laboratório.
