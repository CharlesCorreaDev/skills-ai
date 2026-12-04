<a id="pkg_resources-deprecation-and-migration-guide"></a>

# Descontinuação do pkg_resources e guia de migração

<a id="background"></a>

## Contexto

A partir do setuptools 81.0.0, a API `pkg_resources` está obsoleta e será removida. Isso afeta vários pacotes do ecossistema Python.

<a id="current-status"></a>

## Situação atual

<a id="superset-codebase"></a>

### Código do Superset

O código do Superset já migrou do `pkg_resources` para a API moderna `importlib.metadata`:

- `superset/db_engine_specs/__init__.py` — usa `from importlib.metadata import entry_points`
- Todo o carregamento de entry points usa a API moderna

<a id="production-dependencies"></a>

### Dependências de produção

Algumas dependências de terceiros ainda podem usar `pkg_resources`. Monitore sua árvore de dependências em busca de pacotes que ainda não migraram.

<a id="migration-path"></a>

## Caminho de migração

<a id="short-term-solution"></a>

### Solução de curto prazo

Fixe o setuptools na versão 80.x para evitar quebras:

```python
# requirements/base.in
setuptools<81
```

Isso evita a remoção do `pkg_resources` enquanto os pacotes dependentes são atualizados.

<a id="long-term-solution"></a>

### Solução de longo prazo

Atualize todas as dependências para usar `importlib.metadata` em vez de `pkg_resources`:

<a id="migration-example"></a>

#### Exemplo de migração

**Antigo (obsoleto):**

```python
import pkg_resources

version = pkg_resources.get_distribution("package_name").version
entry_points = pkg_resources.iter_entry_points("group_name")
```

**Novo (recomendado):**

```python
from importlib.metadata import version, entry_points

pkg_version = version("package_name")
eps = entry_points(group="group_name")
```

<a id="action-items"></a>

## Ações

<a id="for-superset-maintainers"></a>

### Para mantenedores do Superset

1. O código do Superset já usa `importlib.metadata`
2. Monitore atualizações das dependências de terceiros
3. Atualize a fixação do setuptools quando o ecossistema estiver pronto

<a id="for-extension-developers"></a>

### Para desenvolvedores de extensões

1. **Atualize seus pacotes** para usar `importlib.metadata` em vez de `pkg_resources`
2. **Teste com setuptools >= 81.0.0** quando todos os pacotes tiverem migrado

<a id="references"></a>

## Referências

- [Aviso de descontinuação do pkg_resources no setuptools](https://setuptools.pypa.io/en/latest/pkg_resources.html)
- [Documentação do importlib.metadata](https://docs.python.org/3/library/importlib.metadata.html)
- [Guia de migração](https://setuptools.pypa.io/en/latest/deprecated/pkg_resources.html)
