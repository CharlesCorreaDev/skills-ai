<a id="backend-style-guidelines"></a>

# Diretrizes de estilo de backend

Esta é uma lista de afirmações que descrevem como fazemos desenvolvimento de backend no Superset. Embora possam não valer 100% para todos os arquivos do repositório, representam o padrão-ouro de qualidade e estilo de backend que buscamos.

- Usamos um backend monolítico em Python/Flask/Flask-AppBuilder, com pequenos serviços satélites de responsabilidade única quando necessário.
- Os arquivos geralmente são organizados por funcionalidade ou tipo de objeto. Dentro de cada domínio, podemos ter controllers de API, models, schemas, commands e data access objects (DAO).
  - Veja: [Proposta para melhorar a organização do código Python do Superset](https://github.com/apache/superset/issues/9077)
- Controllers de API usam schemas Marshmallow para serializar/desserializar dados.
- Autenticação e autorização são controladas pelo [security manager](https://github.com/apache/superset/blob/master/superset/security/manager).
- Usamos Pytest para testes unitários e de integração. Eles ficam no diretório `tests`.
- Adicionamos testes para toda nova funcionalidade adicionada ao backend.
- Usamos fixtures do pytest para compartilhar preparação entre testes.
- Usamos SQLAlchemy para acessar tanto o banco da aplicação Superset quanto os bancos analíticos dos usuários.
- Tornamos as mudanças retrocompatíveis sempre que possível.
  - Se uma mudança não puder ser retrocompatível, ela vai para um release major.
  - Veja: [Proposta de versionamento semântico](https://github.com/apache/superset/issues/12566)
- Usamos Swagger para a documentação da API, com a documentação escrita inline no código dos endpoints.
- Preferimos models ORM enxutos, colocando funcionalidades compartilhadas em outros utilitários.
- Vários linters/verificadores são usados para manter estilo de código consistente e segurança de tipos: pylint, mypy, black, isort.
- Os arquivos `__init__.py` são mantidos vazios para evitar dependências implícitas.

<a id="code-organization"></a>

## Organização do código

<a id="domain-driven-structure"></a>

### Estrutura orientada a domínio

Organize o código por domínio de negócio, e não por camadas técnicas:

```
superset/
├── dashboards/
│   ├── api.py          # API endpoints
│   ├── commands/       # Business logic
│   ├── dao.py          # Data access layer
│   ├── models.py       # Database models
│   └── schemas.py      # Serialization schemas
├── charts/
│   ├── api.py
│   ├── commands/
│   ├── dao.py
│   ├── models.py
│   └── schemas.py
```

<a id="api-controllers"></a>

### Controllers de API

Use o Flask-AppBuilder com schemas Marshmallow:

```python
from flask_appbuilder.api import BaseApi
from marshmallow import Schema, fields

class DashboardSchema(Schema):
    id = fields.Integer()
    dashboard_title = fields.String(required=True)
    created_on = fields.DateTime(dump_only=True)

class DashboardApi(BaseApi):
    resource_name = "dashboard"
    openapi_spec_tag = "Dashboards"

    @expose("/", methods=["GET"])
    @protect()
    @safe
    def get_list(self) -> Response:
        """Get a list of dashboards"""
        # Implementation
```

Um endpoint de listagem que alimenta a busca global de uma tela de listagem registra uma subclasse de `BaseAllTextFilter` em `search_filters`. Veja [Busca e filtros em telas de listagem](./frontend/list-view-search-and-filters.md).

<a id="commands-pattern"></a>

### Padrão de commands

Use commands para a lógica de negócio:

```python
from typing import Optional
from superset.commands.base import BaseCommand
from superset.dashboards.dao import DashboardDAO

class CreateDashboardCommand(BaseCommand):
    def __init__(self, properties: Dict[str, Any]):
        self._properties = properties

    def run(self) -> Dashboard:
        self.validate()
        return DashboardDAO.create(self._properties)

    def validate(self) -> None:
        if not self._properties.get("dashboard_title"):
            raise ValidationError("Title is required")
```

### Data Access Objects (DAOs)

Veja: [Diretrizes de estilo e boas práticas de DAO](./backend/dao-style-guidelines.md)

<a id="testing"></a>

## Testes

<a id="unit-tests"></a>

### Testes unitários

```python
import pytest
from unittest.mock import patch
from superset.dashboards.commands.create import CreateDashboardCommand

def test_create_dashboard_success():
    properties = {
        "dashboard_title": "Test Dashboard",
        "editors": [1]
    }

    command = CreateDashboardCommand(properties)
    dashboard = command.run()

    assert dashboard.dashboard_title == "Test Dashboard"

def test_create_dashboard_validation_error():
    properties = {}  # Missing required title

    command = CreateDashboardCommand(properties)

    with pytest.raises(ValidationError):
        command.run()
```

<a id="integration-tests"></a>

### Testes de integração

```python
import pytest
from superset.app import create_app
from superset.extensions import db

@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

def test_dashboard_api_create(app, auth_headers):
    with app.test_client() as client:
        response = client.post(
            "/api/v1/dashboard/",
            json={"dashboard_title": "Test Dashboard"},
            headers=auth_headers
        )
        assert response.status_code == 201
```

<a id="security"></a>

## Segurança

<a id="authorization-decorators"></a>

### Decorators de autorização

```python
from flask_appbuilder.security.decorators import has_access

class DashboardApi(BaseApi):
    @expose("/", methods=["POST"])
    @protect()
    @has_access("can_write", "Dashboard")
    def post(self) -> Response:
        """Create a new dashboard"""
        # Implementation
```

<a id="input-validation"></a>

### Validação de entrada

```python
from marshmallow import Schema, fields, validate

class DashboardSchema(Schema):
    dashboard_title = fields.String(
        required=True,
        validate=validate.Length(min=1, max=500)
    )
    slug = fields.String(
        validate=validate.Regexp(r'^[a-z0-9-]+$')
    )
```

<a id="database-operations"></a>

## Operações de banco de dados

<a id="use-sqlalchemy-orm"></a>

### Use o ORM do SQLAlchemy

```python
from sqlalchemy import Column, Integer, String, Text
from superset.models.helpers import AuditMixinNullable

class Dashboard(Model, AuditMixinNullable):
    __tablename__ = "dashboards"

    id = Column(Integer, primary_key=True)
    dashboard_title = Column(String(500))
    position_json = Column(Text)

    def __repr__(self) -> str:
        return f"<Dashboard {self.dashboard_title}>"
```

<a id="database-migrations"></a>

### Migrações de banco

```python
# migration file
def upgrade():
    op.add_column(
        "dashboards",
        sa.Column("new_column", sa.String(255), nullable=True)
    )

def downgrade():
    op.drop_column("dashboards", "new_column")
```

<a id="error-handling"></a>

## Tratamento de erros

<a id="custom-exceptions"></a>

### Exceções customizadas

```python
class SupersetException(Exception):
    """Base exception for Superset"""
    pass

class ValidationError(SupersetException):
    """Raised when validation fails"""
    pass

class SecurityException(SupersetException):
    """Raised when security check fails"""
    pass
```

<a id="error-responses"></a>

### Respostas de erro

```python
from flask import jsonify
from werkzeug.exceptions import BadRequest

@app.errorhandler(ValidationError)
def handle_validation_error(error):
    return jsonify({
        "message": str(error),
        "error_type": "VALIDATION_ERROR"
    }), 400
```

<a id="type-hints-and-documentation"></a>

## Type hints e documentação

### Use type hints

```python
from typing import List, Optional, Dict, Any
from superset.models.dashboard import Dashboard

def get_dashboards_by_editor(editor_id: int) -> List[Dashboard]:
    """Get all dashboards editable by a specific subject"""
    return db.session.query(Dashboard).filter(
        Dashboard.editors.any(id=editor_id)
    ).all()

def create_dashboard(properties: Dict[str, Any]) -> Optional[Dashboard]:
    """Create a new dashboard with the given properties"""
    # Implementation
```

<a id="api-documentation"></a>

### Documentação da API

```python
from flask_appbuilder.api import BaseApi
from flask_appbuilder.api.schemas import get_list_schema

class DashboardApi(BaseApi):
    @expose("/", methods=["GET"])
    @protect()
    @safe
    def get_list(self) -> Response:
        """Get a list of dashboards
        ---
        get:
          description: >-
            Get a list of dashboards
          parameters:
          - in: query
            schema:
              type: integer
            name: page_size
            description: Number of results per page
          responses:
            200:
              description: Success
              content:
                application/json:
                  schema:
                    $ref: '#/components/schemas/DashboardListResponse'
        """
        # Implementation
```
