<a id="importing-and-exporting-datasources"></a>

# Importando e exportando datasources

A CLI do Superset permite importar e exportar datasources de e para YAML. Os datasources incluem
bancos de dados. Os dados devem estar organizados na seguinte hierarquia:

> **Informação:** a importação/exportação baseada em ZIP do Superset também cobre **dashboards**, **gráficos** e **consultas salvas**, usada pela interface e pela API REST. As seções [Comportamento de sobrescrita na importação de dashboards](#dashboard-import-overwrite-behavior) e [UUIDs nas respostas da API](#uuids-in-api-responses) abaixo documentam o comportamento comum a todos os tipos de ativo.

```text
├──databases
|  ├──database_1
|  |  ├──table_1
|  |  |  ├──columns
|  |  |  |  ├──column_1
|  |  |  |  ├──column_2
|  |  |  |  └──... (more columns)
|  |  |  └──metrics
|  |  |     ├──metric_1
|  |  |     ├──metric_2
|  |  |     └──... (more metrics)
|  |  └── ... (more tables)
|  └── ... (more databases)
```

> **Nota:** ao exportar uma conexão de banco, o campo `masked_encrypted_extra` (usado para parâmetros sensíveis da conexão, como JSON de conta de serviço, tokens OAuth e outras credenciais criptografadas) é incluído na exportação. Ao importar em outra instância, esses valores são descriptografados e criptografados de novo com a `SECRET_KEY` da instância de destino. Garanta que a instância de destino tenha uma `SECRET_KEY` válida configurada antes de importar.

<a id="exporting-datasources-to-yaml"></a>

## Exportando datasources para YAML

Você pode imprimir os datasources atuais na saída padrão rodando:

```bash
superset export_datasources
```

Para salvar os datasources em um arquivo ZIP, rode:

```bash
superset export_datasources -f <filename>
```

Por padrão, valores padrão (nulos) são omitidos. Use a flag -d para incluí-los. Se quiser incluir
referências reversas (ex.: uma coluna incluir o id da tabela a que pertence), use a flag -b.

Como alternativa, você pode exportar datasources pela interface:

1. Abra **Sources -> Databases** para exportar todas as tabelas associadas a um ou mais bancos.
   (**Tables** para uma ou mais tabelas)
2. Selecione os itens que deseja exportar.
3. Clique em **Actions -> Export** para YAML
4. Se quiser importar um item exportado pela interface, será preciso aninhá-lo dentro
   do elemento pai; por exemplo, um banco precisa ficar dentro de databases, e uma tabela, dentro
   de um elemento de banco.

Para obter uma **lista exaustiva de todos os campos** que você pode importar via YAML, rode:

```bash
superset export_datasource_schema
```

Lembrando: você pode usar a flag `-b` para incluir referências reversas.

<a id="importing-datasources"></a>

## Importando datasources

Para importar datasources de um arquivo ZIP, rode:

```bash
superset import_datasources -p <path / filename>
```

A flag opcional de usuário **-u** define o usuário usado na importação dos datasources. O padrão é 'admin'. Exemplo:

```bash
superset import_datasources -p <path / filename> -u 'admin'
```

<a id="renaming-a-database-during-import"></a>

## Renomeando um banco durante a importação

Quando uma importação com sobrescrita muda o nome de um banco existente, as strings de permissão de schema
e catálogo dos seus datasets e gráficos acompanham o novo nome. As concessões existentes a papéis
passam para as permissões renomeadas. Se já existir uma permissão de banco, schema ou catálogo
de destino, as concessões são combinadas, sem remover papéis que já tinham
essa permissão. Renomeações só de maiúsculas/minúsculas preservam as concessões em bancos de metadados
que não diferenciam maiúsculas de minúsculas. Permissões de
outros bancos com prefixos de nome sobrepostos não são alteradas, inclusive
quando o banco original é excluído.

<a id="importing-a-directory-of-assets"></a>

## Importando um diretório de ativos

O comando `import_directory` importa um diretório de ativos exportados (bancos, datasets,
dashboards, gráficos) no mesmo layout produzido pela exportação baseada em ZIP. Consultas salvas e tags
incluídas em uma exportação completa não são importadas por este comando:

```bash
superset import_directory <path / directory>
```

Como no `import_datasources`, a flag opcional de usuário **-u** define o usuário atribuído como
dono dos ativos importados. O padrão é 'admin'. Exemplo:

```bash
superset import_directory <path / directory> -u 'admin'
```

Se o usuário especificado não existir, o comando falha imediatamente com erro, em vez de
importar os ativos sem dono.

<a id="dashboard-import-overwrite-behavior"></a>

## Comportamento de sobrescrita na importação de dashboards

Ao importar um ZIP de dashboard com a opção **overwrite** habilitada, os gráficos existentes que fazem parte do dashboard são **substituídos**, e não duplicados. Isso vale para:

- Gráficos cujo UUID corresponde a um gráfico já presente na instância de destino
- A configuração completa do gráfico (consulta, tipo de visualização, colunas, métricas) é substituída pela versão importada

Se você importar sem a flag de sobrescrita, os gráficos existentes com UUIDs conflitantes ficam inalterados e a importação pula esses objetos. Use a sobrescrita quando quiser levar um dashboard totalmente atualizado (incluindo as definições dos gráficos) de um ambiente de desenvolvimento ou homologação para a produção.

<a id="charts-and-dashboards-using-semantic-views"></a>

## Gráficos e dashboards que usam views semânticas

Gráficos semânticos e alvos de filtros/controles de exibição de dashboards podem ser restaurados contra
uma **view semântica existente com o mesmo UUID**. O destino precisa ter
`SEMANTIC_LAYERS` habilitado, registrar o provedor da view e dar ao usuário que importa acesso
à view ou à camada semântica pai, além das permissões usuais de importação de ativos.
Dependências ausentes, inacessíveis ou desabilitadas fazem a importação falhar, em vez
de produzir um pacote parcialmente importado.

Pacotes de gráficos identificam essas fontes com `datasource_ref: {type: semantic_view,
uuid: <view-uuid>}`. Alvos de dashboards usam `datasourceRef` com o mesmo formato.
A importação resolve o UUID e reescreve os IDs locais de datasource; ela nunca substitui por uma
tabela com o mesmo ID numérico. Pacotes de tabelas comuns mantêm `dataset_uuid`.
Leitores mais antigos do Superset que não suportam referências semânticas não conseguem importar esses
pacotes semânticos.

Pacotes de dashboards mais antigos cujos alvos de filtros semânticos não têm `datasourceRef` são
rejeitados, em vez de vincular seus IDs locais a tabelas não relacionadas. Exporte de novo esses
dashboards com uma versão que suporte referências tipadas. Se um alvo de filtro de gráfico ou dashboard
referencia uma view semântica excluída, a exportação omite essa referência, para que
os outros ativos do arquivo ainda possam ser exportados. Repare o datasource órfão
antes de exportá-lo para importação em outro lugar. As verificações de dependências semânticas existentes
inacessíveis, desabilitadas e não registradas continuam valendo, inclusive em exportações completas
de ativos. Desabilitar `SEMANTIC_LAYERS` ou remover o registro de um provedor
continua, portanto, bloqueando exportações que contêm referências a views semânticas existentes.

Isto é **restauração de referências, não provisionamento de camadas semânticas**. Os pacotes não
incluem configuração nem credenciais de camadas/views semânticas, e a importação não
cria conexões com provedores nem views, nem contata provedores. Provisione a view
correspondente e as concessões de acesso separadamente antes de importar. O provisionamento semântico completo
entre workspaces está fora deste fluxo.

<a id="deleting-semantic-sources"></a>

## Excluindo fontes semânticas

Excluir uma view semântica, várias views ou uma camada semântica retorna HTTP 409
enquanto alguma view afetada for usada por um gráfico ativo, por um dashboard ativo que contenha
esse gráfico ou que tenha a view como alvo em um filtro nativo ou controle de exibição, ou por um
agendamento de alerta ou relatório ativo. A resposta inclui o total (`total`) de ativos dependentes,
até 20 `dependents` que quem chama pode listar (cada um com `type`, `id` e `name`) e
`inaccessible_count` para os dependentes que quem chama não pode listar. Os valores de `type`
são `chart`, `dashboard`, `alert` e `report`. Remova ou reatribua os
ativos dependentes antes de tentar a exclusão de novo. A mensagem de erro inclui a contagem completa
de dependentes, inclusive os não nomeados na lista limitada. Gráficos e
dashboards têm precedência sobre alertas e relatórios nessa lista. Em uma exclusão
em massa mista, datasets e views semânticas são requisições separadas: os datasets podem
ser excluídos com sucesso enquanto o lote de views semânticas é recusado. O toast de erro nomeia as
views recusadas e mostra o motivo.

Gráficos e dashboards arquivados não bloqueiam a exclusão. Restaurar um deles depois que a
view semântica foi excluída o deixa sem esse datasource. A verificação de dependências
é "melhor esforço": um gráfico, filtro nativo ou controle de exibição criado ou
reapontado entre a verificação e a exclusão ainda pode ficar órfão; então
coordene edições simultâneas ao excluir uma fonte usada em fluxos ativos.

<a id="uuids-in-api-responses"></a>

## UUIDs nas respostas da API

Os endpoints POST da API REST para **datasets**, **gráficos** e **dashboards** incluem o campo `uuid` gerado automaticamente no corpo da resposta:

```json
{
  "id": 42,
  "uuid": "b8a8d5c3-1234-4abc-8def-0123456789ab",
  ...
}
```

Os UUIDs permanecem estáveis entre ciclos de importação/exportação e podem ser usados em fluxos entre ambientes — por exemplo, registrar o UUID ao criar um gráfico em desenvolvimento e usá-lo para identificar o gráfico correspondente depois de importar na produção.

<a id="legacy-importing-datasources"></a>

## Importação legada de datasources

<a id="from-older-versions-of-superset-to-current-version"></a>

### De versões antigas do Superset para a versão atual

Ao usar o Superset 4.x.x para importar de uma versão mais antiga (2.x.x ou 3.x.x), a importação é suportada pelo comando `legacy_import_datasources`, que espera um JSON ou um diretório de JSONs. As opções são `-r` para recursivo e `-u` para especificar um usuário. Exemplo de importação legada sem opções:

```bash
superset legacy_import_datasources -p <path or filename>
```

<a id="from-older-versions-of-superset-to-older-versions"></a>

### De versões antigas do Superset para versões antigas

Ao usar uma versão antiga do Superset (2.x.x e 3.x.x), o comando é `import_datasources`. Arquivos ZIP e YAML são suportados, e a feature flag `VERSIONED_EXPORT` alterna entre eles. Quando `VERSIONED_EXPORT` é `True`, `import_datasources` espera um arquivo ZIP; caso contrário, YAML. Exemplo:

```bash
superset import_datasources -p <path or filename>
```

Quando `VERSIONED_EXPORT` é `False`, se você informar um caminho, todos os arquivos terminados em **yaml** ou **yml** serão interpretados. Você pode aplicar
flags adicionais (ex.: para buscar no caminho informado de forma recursiva):

```bash
superset import_datasources -p <path> -r
```

A flag de sincronização **-s** recebe parâmetros para sincronizar os elementos informados com o seu arquivo. Cuidado:
isso pode excluir conteúdo do seu banco de metadados. Exemplo:

```bash
superset import_datasources -p <path / filename> -s columns,metrics
```

Isso sincroniza todas as métricas e colunas de todos os datasources encontrados em `<path /filename>` no
banco de metadados do Superset. Ou seja, colunas e métricas não especificadas no YAML serão excluídas. Se você
acrescentasse tables a columns,metrics, elas também seriam sincronizadas.

Sem a flag de sincronização (**-s**), a importação apenas adiciona e atualiza (sobrescreve) campos.
Por exemplo, você pode adicionar um verbose_name à coluna ds da tabela random_time_series dos datasets
de exemplo salvando o YAML a seguir em um arquivo e rodando o comando **import_datasources**.

```yaml
databases:
  - database_name: main
    tables:
      - table_name: random_time_series
        columns:
          - column_name: ds
            verbose_name: datetime
```

<a id="troubleshooting-imports"></a>

### Solução de problemas de importação

Uma importação de dashboard que falhou identifica o ativo afetado, quando disponível, e indica
uma ação para a falha. Confira as credenciais em erros de autenticação, as configurações de banco
e de rede em erros de conexão e as concessões de acesso em erros de
permissão. Se a importação informar um driver ausente, peça a um administrador que o instale
no servidor. A importação não testa todas as conexões; uma importação bem-sucedida não
confirma que o driver está instalado nem que as credenciais funcionam.
Restrições de catálogo exigem uma conexão ou catálogo de destino compatível.

O diálogo de importação continua disponível após um erro. Corrija o problema informado
e tente de novo, ou selecione outra exportação. Selecionar ou remover um arquivo limpa
as credenciais e as escolhas de sobrescrita do arquivo anterior. Exporte de novo um
pacote danificado ou com referências a ativos ausentes a partir de uma versão compatível do Superset.
Exportar de novo não resolve um problema de conexão
com o banco nem de permissão. Os pedidos de senha e de outras credenciais
continuam aparecendo quando o pacote precisa de segredos.

Em um erro inesperado, passe a um administrador a referência exibida e o horário da
importação. A referência identifica a entrada original no log do servidor. Mensagens de driver,
instruções SQL, strings de conexão e credenciais não são incluídas nas
novas mensagens de falha de importação.

Os diálogos de importação de bancos, datasets e consultas salvas também permitem tentar de novo e mostram um
passo geral de recuperação. O contexto detalhado do ativo e as referências de log se aplicam a
importações de dashboards.
