<a id="testing-semantic-providers"></a>

# Testando provedores semânticos

O plugin opcional de pytest `superset_core.semantic_layers.testing` fornece
`semantic_layer_registration` e `SemanticProviderConformance`. Instale o pytest
junto com as dependências do SDK; o import normal do SDK não carrega o pytest.
Rode a suíte em um processo de teste de provedor isolado, sem uma aplicação Superset.

Carregue o plugin antes da coleta de testes, para que o pytest possa reescrever suas asserções:

```bash
pytest -p superset_core.semantic_layers.testing path/to/provider_tests
```

Herde a suíte no seu próprio módulo de testes:

```python
from superset_core.semantic_layers.testing import SemanticProviderConformance

class TestMyProvider(SemanticProviderConformance):
    pass
```

Forneça estas fixtures de pytest com escopo de função. Importe os módulos de provedor decorados
dentro de fixtures que dependam de `semantic_layer_registration`, e não no momento da
coleta. A fixture contorna apenas a decoração; o registro no hospedeiro e o ciclo de vida exigem
testes de integração separados.

| Fixture | Valor e responsabilidade |
| --- | --- |
| `semantic_view` | Uma view real do SDK sobre um pequeno dataset determinístico no backend. |
| `semantic_reloaded_view` | Uma view construída separadamente, do mesmo catálogo e identidade. |
| `semantic_query_cases` | Mapeamento de cada caso obrigatório abaixo para `(SemanticQuery, expected_arrow_table)`. Os resultados esperados devem ser calculados de forma independente, e não obtidos do provedor em teste. |
| `semantic_error_cases` | Mapeamento de `method:kind` para um chamável sem argumentos que executa o método real do provedor contra um resultado controlado do backend. Métodos: `get_table`, `get_values`, `get_row_count`; tipos: `refusal`, `fault`, `incomplete`, `unverified`. Não forneça closures que simplesmente lançam a exceção esperada do SDK. |
| `semantic_capability_cases` | Um `(query, expected_table)` por valor de funcionalidade anunciada, exercitando a funcionalidade. Use offset e limite positivos para `ROW_OFFSET`; um group limit real para `GROUP_LIMIT`/`GROUP_OTHERS`; uma chave de ordenação `AdhocExpression` para `ADHOC_EXPRESSIONS_IN_ORDERBY`. As funcionalidades rodam como casos parametrizados separados; as não anunciadas são puladas. `ADHOC_COLUMN_EXPRESSIONS` é sempre pulada com "no SDK query shape yet": `SemanticQuery.dimensions` só aceita `Dimension`, e o hospedeiro rejeita dimensões ad-hoc. Não é preciso entrada de fixture para essa funcionalidade; o skip é cobertura não verificada, e não uma verificação de capacidade aprovada. |
| `semantic_make_view` | Chamável que recebe um token string opaco e constrói/descobre uma view pelo caminho de vinculação do provedor. Adapte aqui a factory da versão do SDK que você suporta. Um adaptador de teste sem cache pode construir a view diretamente; provedores com cache precisam exercitar o caminho real de vinculação/descoberta. |
| `semantic_change_catalog` | Chamável sem argumentos que altera o catálogo da fonte controlada: adiciona um membro visível a cada chamada, sem limpar os caches do provedor. |
| `semantic_provider_class` | `(importable_module_name, class_name)` da camada, para um import isolado e a verificação de schema estático. As dependências já devem estar instaladas. |

Os casos de consulta obrigatórios são `identity`, `grain`, `null`, `not_null`, `or`,
`or_not_in`, `or_not_equals`, `or_not_like`, `or_not_ilike` e `order_limit`.
Use nomes de membros diferentes dos IDs privados e dos rótulos de exibição.
Em `grain`, use uma dimensão com grain e dados cuja agregação distinga o grain selecionado dos valores brutos. Várias variantes de grain para um mesmo nome são permitidas, não obrigatórias. Quando o catálogo não declara nenhuma dimensão com grain, o caso é pulado com um motivo explícito antes de procurar sua entrada de fixture; esses provedores podem omitir a entrada `grain`. Isso reporta cobertura de grain não exercitada, e não uma verificação de grain aprovada.
As fixtures de NULL e de OR agrupado precisam selecionar ramos NULL e não NULL de forma observável;
o caso `or` precisa usar o formato normalizado pelo hospedeiro: um `OrFilter` contendo
`IN frozenset({value_a, value_b, ...})` (pelo menos dois valores não NULL) e
`IS_NULL` para o mesmo membro, combinado com uma comparação AND externa no mesmo
estágio de predicado. Popule os dados de forma que os dois valores do IN e o ramo NULL contribuam,
e que remover os parênteses ou descartar a comparação externa mude o resultado.
Popule também uma categoria não NULL excluída que satisfaça a comparação externa,
para que descartar o grupo OR inteiro mude o resultado.
O exemplo em SQLite usa um limite inferior em fevereiro, com linhas A e NULL dos dois lados
desse limite: os totais corretos são NULL=1, A=5, B=8. Isso distingue qualquer
ordem entre o AND externo e o grupo OR. Uma linha C de fevereiro com valor 6 precisa
ser excluída; descartar o grupo OR adiciona incorretamente C=6 ao resultado.
Os quatro casos de exclusão usam o mesmo formato agrupado, trocando `IN` por
`NOT IN`, `!=`, `NOT LIKE` ou `NOT ILIKE`, respectivamente. O operando de `NOT IN`
precisa conter pelo menos dois valores não NULL; operandos de padrão precisam conter um
curinga. Mantenha uma comparação AND externa e agrupe pela dimensão filtrada,
com grupos NULL e não NULL no resultado esperado. Popule linhas dos dois
lados da comparação externa e linhas excluídas pela folha negada, para que descartar
o ramo NULL, o grupo, seus parênteses ou o predicado externo mude a
resposta. Uma folha negada simples e não vazia ainda exclui NULL: é o ramo explícito
`IS_NULL` que mantém as linhas NULL em uma exclusão do usuário.
O exemplo em SQLite espera NULL=1 e C=6 para `NOT IN {A, B}`; NULL=1, C=6,
B=8 para `!= A`; e NULL=1, A=5, C=6 para `NOT LIKE 'B%'` e `NOT ILIKE 'b%'`.
Esses são casos de conformidade obrigatórios, e não capacidades anunciadas opcionais.
O exemplo também tem uma linha C de janeiro, então a perda de um par de parênteses é observável
quer o predicado AND externo apareça antes ou depois do grupo OR.
Quem atualizar o kit precisa fornecer as quatro entradas de fixture e revisar
os novos IDs de caso em qualquer allowlist explícita de casos antes de certificar provedores.
Popule mais linhas de resultado do que o limite, em uma ordem diferente da ordenação
pedida. A suíte compara exatamente nomes de colunas, tipos, valores e ordem das linhas Arrow,
sem impor a ordem das colunas nem a anulabilidade dos campos.
As tabelas esperadas precisam ser não vazias, para que um provedor que não retorna dados não passe.
Os casos de pertinência vazia não precisam de entrada de fixture; eles são derivados de
`identity` e `or`. O resultado de `identity` precisa incluir um grupo NULL: um `IN`
vazio nesse membro deve retornar nenhuma linha agrupada, e um `NOT IN` vazio deve retornar
o resultado de identity inalterado, incluindo o grupo NULL. Sem agrupamento, um `IN`
vazio ainda retorna uma linha agregada: métricas `COUNT` e `COUNT_DISTINCT` são 0;
`SUM`, `MIN`, `MAX` e `AVG` são NULL; outras agregações não são verificadas. Adicionada
ao grupo `or`, uma folha `IN` vazia deixa o resultado inalterado e uma folha `NOT IN`
vazia faz o grupo casar com todas as linhas.
Renderize a seleção vazia como uma constante ou um predicado nativo equivalente, nunca
como uma lista SQL vazia; o SQLite aceita `IN ()`, então o exemplo não consegue pegar um
dialeto que o rejeite, e os testes do renderizador do provedor devem fixar isso.
Casos de consulta e de capacidade com várias linhas precisam fornecer chaves de ordenação explícitas que ordenem
totalmente as linhas esperadas, sem empates. A posição dos NULL e a ordem de linhas empatadas
em todas as chaves são definidas pelo provedor; o SDK não impõe regra NULLS FIRST/LAST.
O exemplo ordena grupos anuláveis por seus valores de métrica não nulos e distintos.
Para a política de reutilização de cache do hospedeiro, veja [contenção de camada semântica](extensions/extension-points/semantic-layers.md#cache-de-contenção-de-resultados-semânticos).

A verificação de catálogo detecta nomes de métricas duplicados, pares nome/grain de dimensão duplicados,
colisões entre nomes de métricas e dimensões, e nomes de seleção instáveis entre
recargas. Ela não transforma IDs privados nem rótulos de exibição em chaves de seleção.
O teste de metadados muda a fonte entre duas gerações de token string.
A fixture de mudança precisa manter todos os nomes de métrica e pares nome/grain de dimensão
existentes e adicionar pelo menos um membro; um segundo catálogo vazio, reduzido ou inalterado
falha. Para views que ecoam um token, o teste verifica que a primeira view nunca
reivindica a geração posterior. Views legadas podem informar `None`; o frescor continua
sendo verificado, mas o rerrotulamento de token não pode ser verificado para essas views.

A trilha de erros verifica categorias fechadas de recusa/completude do SDK, e não códigos de
status HTTP, tipos de exceção do hospedeiro nem mensagens de apresentação. Os casos de falha rejeitam
erros comuns de programação (`TypeError`, `AttributeError`, `NameError`,
`AssertionError`, `KeyError`), além de exceções de recusa/completude; as trilhas do provedor
devem verificar adicionalmente seu tipo de falha específico do backend. Se um backend não consegue
produzir um determinado resultado `method:kind`, sobrescreva `test_error_categories`,
pule explicitamente apenas esse caso com o motivo específico do backend e delegue
todos os outros casos a `super().test_error_categories(...)`. Repita os dois decorators base
`@pytest.mark.parametrize` na sobrescrita, com as mesmas listas de métodos e
tipos: o pytest não herda essas marcas em um método sobrescrito.
Registre esses skips como
cobertura não verificada no gate de release, e não como conformidade aprovada; não fabrique uma
exceção do SDK só para preencher a matriz. A trilha de contagem apenas
verifica a propagação de falhas; ela não resolve regras pendentes de contagem ou de formato
de valores. As fixtures de construção evitam copiar uma assinatura de factory ou tipo de contexto.
O hospedeiro fornece a ordenação cronológica padrão antes de chamar o provedor.
Esta suíte verifica a obrigação do provedor de respeitar a ordenação explícita antes do limite
e do offset, incluindo o caso de grain ordenado.

A verificação de import/schema inicia um interpretador Python novo com o caminho de
import dos testes. Ela rejeita imports de `superset`, `flask` e `flask_appbuilder`, inclusive
imports transitivos por módulos do SDK que dependem desses frameworks, e chama
as duas formas de schema sem configuração com `readiness=UNRESOLVED` e um
`ProviderTransport` inerte. Requisições de transporte e operações comuns de abertura de arquivo, DNS e
conexão por socket são bloqueadas. Tentativas capturadas também falham. Isso é um alarme
contra regressões, e não um sandbox nem uma prova contra todo mecanismo de I/O possível (por exemplo,
um driver nativo). As trilhas do provedor também precisam substituir seus próprios pontos de entrada
de transporte/credenciais por falhas, para provar que a geração de schema não os chama.

Os exemplos só com o SDK ficam em `superset-core/tests/semantic_layers/`: o mínimo
`example_provider.py` demonstra registro e descoberta; `conformance_provider.py`
e `test_conformance.py` mostram um backend SQLite em memória, com falhas controladas
e respostas esperadas explícitas. O SQLite roda no próprio processo, sem servidor nem credenciais.
O exemplo não define nova semântica de contagem nem maquinário de cache de produção.

Rode os exemplos a partir da raiz do repositório:

```bash
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 PYTHONPATH=$PWD/superset-core/src python -m pytest -p superset_core.semantic_layers.testing -q -o addopts='' superset-core/tests/semantic_layers/test_conformance.py
```

Passar nesta suíte é uma verificação no nível do provedor, e não uma afirmação de que um hospedeiro implantado,
um chamador MCP, uma política de autorização ou um warehouse real funcionem. Cada provedor precisa
fornecer fixtures honestas e discriminantes e manter suas trilhas com o chamador do hospedeiro e com o
provedor real. A ligação das trilhas do provedor deve usar o SDK fixado real, nunca tipos copiados.
