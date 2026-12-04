<a id="timezones"></a>

# Fusos horários

Há quatro componentes de fuso horário distintos relacionados ao Apache Superset:

1. O fuso horário em que os dados subjacentes estão codificados.
2. O fuso horário do engine do banco de dados.
3. O fuso horário do backend do Apache Superset.
4. O fuso horário do cliente do Apache Superset.

em que, se um campo temporal (`DATETIME`, `TIME`, `TIMESTAMP` etc.) não define explicitamente um fuso, ele assume o fuso do componente subjacente.

Para tornar o problema minimamente tratável — já que o Apache Superset não controla nem como os dados são ingeridos (1) nem o fuso do cliente (4) —, do ponto de vista de consistência é altamente recomendado configurar (2) e (3) com o mesmo fuso, com forte preferência por [UTC](https://en.wikipedia.org/wiki/Coordinated_Universal_Time), para garantir que campos temporais sem fuso explícito não sejam convertidos indevidamente para o fuso errado. Na verdade, o Apache Superset hoje pressupõe implicitamente que os timestamps estão em UTC; por isso, configurar (3) com um fuso diferente de UTC pode causar problemas.

> **Dica pt-BR:** mesmo operando no Brasil (UTC−3), mantenha o banco e o backend do Superset em UTC. Para exibir horário local em um dataset, use o **Hours Offset** do dataset (ex.: `-3`) ou converta o fuso na própria consulta SQL.

Buscando consistência dos dados (independentemente do fuso do cliente), o backend do Apache Superset tenta garantir que todo timestamp enviado ao cliente tenha um fuso explícito (ou semiexplícito, como no caso do [tempo Unix/Epoch](https://en.wikipedia.org/wiki/Unix_time), que é sempre em referência ao UTC) codificado.

O desafio, porém, está na grande variedade de [engines de banco](https://superset.apache.org/user-docs/databases#installing-drivers-in-docker) suportados pelo Apache Superset e nas várias inconsistências entre suas implementações da [Python Database API (DB-API)](https://www.python.org/dev/peps/pep-0249/), somadas ao fato de usarmos o [Pandas](https://pandas.pydata.org/) para ler o SQL em um DataFrame antes de serializar para JSON. Infelizmente, o Pandas ignora o [type_code](https://www.python.org/dev/peps/pep-0249/#type-objects) da DB-API, confiando por padrão no tipo Python subjacente retornado pela DB-API. Hoje, apenas um subconjunto dos engines suportados funciona corretamente com o Pandas, ou seja, garante que timestamps sem fuso explícito sejam serializados para JSON com o fuso do servidor, garantindo que o cliente exiba os timestamps de forma consistente, qualquer que seja o fuso do cliente.

Por exemplo, a seguir uma comparação entre MySQL e Presto:

```python
import pandas as pd
from sqlalchemy import create_engine

pd.read_sql_query(
    sql="SELECT TIMESTAMP('2022-01-01 00:00:00') AS ts",
    con=create_engine("mysql://root@localhost:3360"),
).to_json()

pd.read_sql_query(
    sql="SELECT TIMESTAMP '2022-01-01 00:00:00' AS ts",
    con=create_engine("presto://localhost:8080"),
).to_json()
```

que geram, respectivamente, `{"ts":{"0":1640995200000}}` (que pressupõe o fuso UTC, pela definição de tempo Epoch) e `{"ts":{"0":"2022-01-01 00:00:00.000"}}` (sem fuso explícito), sendo portanto tratados de forma diferente no JavaScript:

```js
new Date(1640995200000)
> Sat Jan 01 2022 13:00:00 GMT+1300 (New Zealand Daylight Time)

new Date("2022-01-01 00:00:00.000")
> Sat Jan 01 2022 00:00:00 GMT+1300 (New Zealand Daylight Time)
```
