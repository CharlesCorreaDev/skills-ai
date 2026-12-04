<a id="dao-style-guidelines-and-best-practices"></a>

# Diretrizes de estilo e boas práticas de DAO

Um Data Access Object (DAO) é um padrão que oferece uma interface abstrata sobre o ORM (Object Relational Mapper) do SQLAlchemy. Os DAOs são críticos porque formam o bloco básico da aplicação, encapsulado pelos commands e endpoints RESTful associados.

Há inúmeras inconsistências e violações do princípio DRY no código no que diz respeito a DAOs e ORMs — commits desnecessários, transações não ACID etc. —, o que deixa o código desnecessariamente complexo e confuso. Resolver os problemas de base dos DAOs _deve_ ajudar a simplificar as operações seguintes e melhorar a experiência de desenvolvimento.

Para garantir consistência, as seguintes regras devem ser seguidas:

<a id="core-rules"></a>

## Regras principais

1. **Todas as operações de banco (inclusive em testes) devem ser definidas dentro de um DAO**, ou seja, não deve haver chamadas explícitas a `db.session.add`, `db.session.merge` etc. fora de um DAO.

2. **Um DAO deve usar os termos `create`, `update`, `delete`, `upsert`** — operações típicas de banco, que garantem consistência com os commands — em vez de termos baseados em ação como `save`, `saveas`, `override` etc.

3. **As sessões devem ser gerenciadas por um [context manager](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html#begin-once)** que faz commit automático em caso de sucesso e rollback em caso de falha, ou seja, não deve haver chamadas explícitas a `db.session.commit` ou `db.session.rollback` dentro do DAO.

4. **Deve haver uma única transação atômica representando a operação inteira**, ou seja, ao criar um dataset com colunas e métricas associadas, ou todas as mudanças têm sucesso quando a transação é efetivada, ou todas são desfeitas quando ela sofre rollback. O SQLAlchemy suporta [transações aninhadas](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html#nested-transaction) pelo método `begin_nested`, que pode ser aninhado — em linha com a forma como os DAOs são invocados.

5. **A camada de banco deve adotar uma mentalidade "shift left"**, ou seja, restrições de unicidade/chave estrangeira, relacionamentos, cascatas etc. devem ser definidos na camada de banco, e não impostos na camada de aplicação.

6. **Validação baseada em exceções**: peça perdão em vez de permissão. Tente executar a operação e confie nas restrições do banco para verificar se o model é aceitável, em vez de pré-validar condições.

7. **Operações em lote**: ofereça métodos `create`, `update` e `delete` em lote, quando aplicável, para otimizar o desempenho.

8. **Atualizações esparsas**: atualizações devem modificar apenas os atributos definidos explicitamente.

9. **Transações em testes**: os testes devem usar transações aninhadas que sofrem rollback no teardown, em vez de excluir objetos.

<a id="dao-implementation-examples"></a>

## Exemplos de implementação de DAO

<a id="basic-dao-structure"></a>

### Estrutura básica de um DAO

```python
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from superset.extensions import db
from superset.models.dashboard import Dashboard

class DashboardDAO:
    """Data Access Object for Dashboard operations"""

    @classmethod
    def find_by_id(cls, dashboard_id: int) -> Optional[Dashboard]:
        """Find dashboard by ID"""
        return db.session.query(Dashboard).filter_by(id=dashboard_id).first()

    @classmethod
    def find_by_ids(cls, dashboard_ids: List[int]) -> List[Dashboard]:
        """Find dashboards by list of IDs"""
        return db.session.query(Dashboard).filter(
            Dashboard.id.in_(dashboard_ids)
        ).all()

    @classmethod
    def create(cls, properties: Dict[str, Any]) -> Dashboard:
        """Create a new dashboard"""
        with db.session.begin():
            dashboard = Dashboard(**properties)
            db.session.add(dashboard)
            db.session.flush()  # Get the ID
            return dashboard

    @classmethod
    def update(cls, dashboard: Dashboard, properties: Dict[str, Any]) -> Dashboard:
        """Update an existing dashboard"""
        with db.session.begin():
            for key, value in properties.items():
                setattr(dashboard, key, value)
            return dashboard

    @classmethod
    def delete(cls, dashboard: Dashboard) -> None:
        """Delete a dashboard"""
        with db.session.begin():
            db.session.delete(dashboard)
```

<a id="complex-dao-operations"></a>

### Operações complexas em DAO

```python
class DatasetDAO:
    """Data Access Object for Dataset operations"""

    @classmethod
    def create_with_columns_and_metrics(
        cls,
        dataset_properties: Dict[str, Any],
        columns: List[Dict[str, Any]],
        metrics: List[Dict[str, Any]]
    ) -> Dataset:
        """Create dataset with associated columns and metrics atomically"""
        with db.session.begin():
            # Create the dataset
            dataset = Dataset(**dataset_properties)
            db.session.add(dataset)
            db.session.flush()  # Get the dataset ID

            # Create columns
            for column_props in columns:
                column_props['dataset_id'] = dataset.id
                column = TableColumn(**column_props)
                db.session.add(column)

            # Create metrics
            for metric_props in metrics:
                metric_props['dataset_id'] = dataset.id
                metric = SqlMetric(**metric_props)
                db.session.add(metric)

            return dataset

    @classmethod
    def bulk_delete(cls, dataset_ids: List[int]) -> int:
        """Delete multiple datasets and return count"""
        with db.session.begin():
            count = db.session.query(Dataset).filter(
                Dataset.id.in_(dataset_ids)
            ).delete(synchronize_session=False)
            return count
```

<a id="query-methods"></a>

### Métodos de consulta

```python
class DashboardDAO:
    @classmethod
    def find_by_slug(cls, slug: str) -> Optional[Dashboard]:
        """Find dashboard by slug"""
        return db.session.query(Dashboard).filter_by(slug=slug).first()

    @classmethod
    def find_by_editor(cls, editor_id: int) -> List[Dashboard]:
        """Find all dashboards editable by a subject"""
        return db.session.query(Dashboard).filter(
            Dashboard.editors.any(id=editor_id)
        ).all()

    @classmethod
    def search(
        cls,
        query: str,
        page: int = 0,
        page_size: int = 25
    ) -> Tuple[List[Dashboard], int]:
        """Search dashboards with pagination"""
        base_query = db.session.query(Dashboard).filter(
            Dashboard.dashboard_title.ilike(f"%{query}%")
        )

        total_count = base_query.count()
        dashboards = base_query.offset(page * page_size).limit(page_size).all()

        return dashboards, total_count
```

<a id="error-handling-in-daos"></a>

### Tratamento de erros em DAOs

```python
from sqlalchemy.exc import IntegrityError
from superset.exceptions import DAOCreateFailedError, DAODeleteFailedError

class DashboardDAO:
    @classmethod
    def create(cls, properties: Dict[str, Any]) -> Dashboard:
        """Create a new dashboard with error handling"""
        try:
            with db.session.begin():
                dashboard = Dashboard(**properties)
                db.session.add(dashboard)
                db.session.flush()
                return dashboard
        except IntegrityError as ex:
            raise DAOCreateFailedError(str(ex)) from ex

    @classmethod
    def delete(cls, dashboard: Dashboard) -> None:
        """Delete a dashboard with error handling"""
        try:
            with db.session.begin():
                db.session.delete(dashboard)
        except IntegrityError as ex:
            raise DAODeleteFailedError(
                f"Cannot delete dashboard {dashboard.id}: {str(ex)}"
            ) from ex
```

<a id="best-practices"></a>

## Boas práticas

<a id="1-use-class-methods"></a>

### 1. Use métodos de classe

Todos os métodos de DAO devem ser métodos de classe (`@classmethod`), e não métodos de instância:

```python
# ✅ Good
class DashboardDAO:
    @classmethod
    def find_by_id(cls, dashboard_id: int) -> Optional[Dashboard]:
        return db.session.query(Dashboard).filter_by(id=dashboard_id).first()

# ❌ Avoid
class DashboardDAO:
    def find_by_id(self, dashboard_id: int) -> Optional[Dashboard]:
        return db.session.query(Dashboard).filter_by(id=dashboard_id).first()
```

<a id="2-use-context-managers-for-transactions"></a>

### 2. Use context managers para transações

Use sempre context managers para garantir o tratamento correto das transações:

```python
# ✅ Good - automatic commit/rollback
@classmethod
def create(cls, properties: Dict[str, Any]) -> Dashboard:
    with db.session.begin():
        dashboard = Dashboard(**properties)
        db.session.add(dashboard)
        return dashboard

# ❌ Avoid - manual commit/rollback
@classmethod
def create(cls, properties: Dict[str, Any]) -> Dashboard:
    try:
        dashboard = Dashboard(**properties)
        db.session.add(dashboard)
        db.session.commit()
        return dashboard
    except Exception:
        db.session.rollback()
        raise
```

<a id="3-use-descriptive-method-names"></a>

### 3. Use nomes de métodos descritivos

Os nomes dos métodos devem indicar claramente a operação:

```python
# ✅ Good - clear CRUD operations
create()
update()
delete()
find_by_id()
find_by_slug()

# ❌ Avoid - ambiguous names
save()
remove()
get()
```

### 4. Type hints

Inclua sempre type hints nos parâmetros e nos valores de retorno:

```python
@classmethod
def find_by_ids(cls, dashboard_ids: List[int]) -> List[Dashboard]:
    """Find dashboards by list of IDs"""
    return db.session.query(Dashboard).filter(
        Dashboard.id.in_(dashboard_ids)
    ).all()
```

<a id="5-batch-operations"></a>

### 5. Operações em lote

Ofereça operações em lote eficientes quando necessário:

```python
@classmethod
def bulk_update_published_status(
    cls,
    dashboard_ids: List[int],
    published: bool
) -> int:
    """Update published status for multiple dashboards"""
    with db.session.begin():
        count = db.session.query(Dashboard).filter(
            Dashboard.id.in_(dashboard_ids)
        ).update(
            {Dashboard.published: published},
            synchronize_session=False
        )
        return count
```

<a id="testing-daos"></a>

## Testando DAOs

<a id="unit-tests-for-daos"></a>

### Testes unitários de DAOs

```python
import pytest
from superset.dashboards.dao import DashboardDAO
from superset.models.dashboard import Dashboard

def test_dashboard_create(session):
    """Test creating a dashboard"""
    properties = {
        "dashboard_title": "Test Dashboard",
        "slug": "test-dashboard"
    }

    dashboard = DashboardDAO.create(properties)

    assert dashboard.id is not None
    assert dashboard.dashboard_title == "Test Dashboard"
    assert dashboard.slug == "test-dashboard"

def test_dashboard_find_by_slug(session):
    """Test finding dashboard by slug"""
    # Create test data
    dashboard = Dashboard(
        dashboard_title="Test Dashboard",
        slug="test-dashboard"
    )
    session.add(dashboard)
    session.commit()

    # Test the DAO method
    found_dashboard = DashboardDAO.find_by_slug("test-dashboard")

    assert found_dashboard is not None
    assert found_dashboard.dashboard_title == "Test Dashboard"

def test_dashboard_delete(session):
    """Test deleting a dashboard"""
    dashboard = Dashboard(dashboard_title="Test Dashboard")
    session.add(dashboard)
    session.commit()
    dashboard_id = dashboard.id

    DashboardDAO.delete(dashboard)

    deleted_dashboard = DashboardDAO.find_by_id(dashboard_id)
    assert deleted_dashboard is None
```

<a id="integration-tests"></a>

### Testes de integração

```python
def test_create_dataset_with_columns_atomic(app_context):
    """Test that creating dataset with columns is atomic"""
    dataset_properties = {"table_name": "test_table"}
    columns = [{"column_name": "col1"}, {"column_name": "col2"}]

    # This should succeed completely or fail completely
    dataset = DatasetDAO.create_with_columns_and_metrics(
        dataset_properties, columns, []
    )

    assert dataset.id is not None
    assert len(dataset.columns) == 2
```
