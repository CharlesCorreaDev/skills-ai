<a id="issue-code-reference"></a>

# Referência de códigos de erro (issue codes)

Esta página lista os códigos de issue que podem ser exibidos no
Superset e traz contexto adicional. A mensagem em cada bloco é o texto exibido pelo Superset (em inglês, ou traduzido se a interface estiver em português).

## Issue 1000

```
The datasource is too large to query.
```

É provável que a fonte de dados tenha crescido demais para rodar a consulta atual e esteja dando timeout. Você pode resolver isso reduzindo o tamanho da fonte de dados ou alterando a consulta para processar apenas um subconjunto dos dados.

## Issue 1001

```
The database is under an unusual load.
```

A consulta pode ter dado timeout por causa de uma carga anormalmente alta no engine do banco. Você pode simplificar a consulta ou esperar até que o banco esteja menos carregado e tentar de novo.

## Issue 1002

```
The database returned an unexpected error.
```

A consulta falhou por causa de um erro ocorrido no banco de dados. Isso pode ser um erro de sintaxe, um bug na consulta ou alguma outra falha interna do banco. Normalmente não é um problema do Superset, e sim do banco que atende à consulta.

## Issue 1003

```
There is a syntax error in the SQL query. Perhaps there was a misspelling or a typo.
```

A consulta falhou por causa de um erro de sintaxe. Verifique se todas as colunas e tabelas referenciadas existem e estão escritas corretamente.

## Issue 1004

```
The column was deleted or renamed in the database.
```

A consulta falhou porque referencia uma coluna que não existe mais na fonte de dados. Altere a consulta para referenciar a coluna substituta ou remova essa coluna da consulta.

## Issue 1005

```
The table was deleted or renamed in the database.
```

A consulta falhou porque referencia uma tabela que não existe mais no banco. Altere a consulta para referenciar a tabela correta.

## Issue 1006

```
One or more parameters specified in the query are missing.
```

A consulta não foi enviada ao banco porque falta um ou mais parâmetros. Defina todos os parâmetros referenciados na consulta em um documento JSON válido. Verifique se os parâmetros estão escritos corretamente e se o documento tem sintaxe válida.

## Issue 1007

```
The hostname provided can't be resolved.
```

O hostname informado ao adicionar um novo banco é inválido e não pode ser resolvido. Verifique se não há erros de digitação no hostname.

## Issue 1008

```
The port is closed.
```

A porta informada ao adicionar um novo banco não está aberta. Verifique se o número da porta está correto e se o banco está rodando e escutando nessa porta.

## Issue 1009

```
The host might be down, and cannot be reached on the provided port.
```

O host informado ao adicionar um novo banco não parece estar no ar e também não pode ser alcançado na porta informada. Verifique se não há regras de firewall impedindo o acesso ao host.

## Issue 1010

```
Superset encountered an error while running a command.
```

Algo inesperado aconteceu, e o Superset encontrou um erro ao executar um comando. Procure o seu administrador.

## Issue 1011

```
Superset encountered an unexpected error.
```

Algo inesperado aconteceu no backend do Superset. Procure o seu administrador.

## Issue 1012

```
The username provided when connecting to a database is not valid.
```

O usuário informou um nome de usuário que não existe no banco. Verifique se o nome de usuário está digitado corretamente e existe no banco.

## Issue 1013

```
The password provided when connecting to a database is not valid.
```

O usuário informou uma senha incorreta. Verifique se a senha está digitada corretamente.

## Issue 1014

```
Either the username or the password used are incorrect.
```

O nome de usuário informado não existe ou a senha foi digitada incorretamente. Verifique se usuário e senha estão corretos.

## Issue 1015

```
Either the database is spelled incorrectly or does not exist.
```

O nome do banco foi digitado incorretamente ou o banco não existe. Verifique a digitação.

## Issue 1016

```
The schema was deleted or renamed in the database.
```

O schema foi removido ou renomeado. Verifique se o schema está digitado corretamente e existe.

## Issue 1017

```
The user doesn't have the proper permissions to connect to the database
```

Não foi possível conectar ao seu banco. Confirme que a sua conta de serviço tem os papéis Viewer e Job User no projeto.

## Issue 1018

```
One or more parameters needed to configure a database are missing.
```

Nem todos os parâmetros necessários para testar, criar ou editar um banco foram informados. Confira quais parâmetros são necessários e se estão presentes.

## Issue 1019

```
The submitted payload has the incorrect format.
```

Verifique se o payload da requisição tem o formato correto (ex.: JSON).

## Issue 1020

```
The submitted payload has the incorrect schema.
```

Verifique se o payload da requisição tem o schema esperado.

## Issue 1021

```
Results backend needed for asynchronous queries is not configured.
```

Sua instância do Superset não tem um results backend configurado, necessário para consultas assíncronas. Procure um administrador.

## Issue 1022

```
Database does not allow data manipulation.
```

Somente instruções `SELECT` são permitidas neste banco. Procure um administrador se precisar executar DML (linguagem de manipulação de dados) nele.

## Issue 1023

```
CTAS (create table as select) doesn't have a SELECT statement at the end.
```

A última instrução de uma consulta executada como CTAS (create table as select) PRECISA ser um SELECT. Garanta que a última instrução da consulta seja um SELECT.

## Issue 1024

```
CVAS (create view as select) query has more than one statement.
```

Ao executar um CVAS (create view as select), a consulta deve ter uma única instrução. Garanta que a consulta tenha uma única instrução e nenhum ponto e vírgula além do último.

## Issue 1025

```
CVAS (create view as select) query is not a SELECT statement.
```

Ao executar um CVAS (create view as select), a consulta deve ser um SELECT. Garanta que a consulta tenha uma única instrução e que ela seja um SELECT.

## Issue 1026

```
Query is too complex and takes too long to run.
```

A consulta enviada pode ser complexa demais para rodar dentro do tempo limite definido pelo administrador do Superset. Revise a consulta e veja se ela pode ser otimizada. Ou peça ao administrador para aumentar o timeout.

## Issue 1027

```
The database is currently running too many queries.
```

O banco pode estar sob carga pesada, rodando consultas demais. Tente novamente mais tarde ou procure um administrador.

## Issue 1028

```
One or more parameters specified in the query are malformed.
```

A consulta contém um ou mais parâmetros de template malformados. Verifique a consulta e confirme que todos os parâmetros de template estão entre chaves duplas, por exemplo `{{ ds }}`. Depois, rode a consulta de novo.

## Issue 1029

```
The object does not exist in this database.
```

O schema, a coluna ou a tabela não existe no banco.

## Issue 1030

```
The query potentially has a syntax error.
```

A consulta pode ter um erro de sintaxe. Verifique e rode novamente.

## Issue 1031

```
The results backend no longer has the data from the query.
```

Os resultados da consulta podem ter sido excluídos do results backend depois de algum tempo. Rode a consulta novamente.

## Issue 1032

```
The query associated with the results was deleted.
```

A consulta associada aos resultados armazenados não existe mais. Rode a consulta novamente.

## Issue 1033

```
The results stored in the backend were stored in a different format, and no longer can be deserialized.
```

Os resultados da consulta foram armazenados em um formato que não é mais suportado. Rode a consulta novamente.

## Issue 1034

```
The database port provided is invalid.
```

Verifique se a porta do banco informada é um inteiro entre 0 e 65535 (inclusive).

## Issue 1035

```
Failed to start remote query on a worker.
```

A consulta não foi iniciada por um worker assíncrono. Procure o seu administrador.

## Issue 1036

```
The database was deleted.
```

A operação falhou porque o banco referenciado não existe mais. Procure o seu administrador.
