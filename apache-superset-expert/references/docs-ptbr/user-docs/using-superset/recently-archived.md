<a id="recently-archived"></a>

# Arquivados recentemente (Recently Archived)

Quando a exclusão lógica (soft delete) está habilitada, excluir um gráfico, dashboard ou dataset o arquiva
em vez de removê-lo permanentemente. A visualização **Recently Archived** permite que donos
e administradores encontrem objetos arquivados e os restaurem.

<img src="https://superset.apache.org/img/version-history/recently-archived.jpg" alt="A visualização Recently Archived listando um dashboard arquivado com tipo, momento do arquivamento e o usuário que o arquivou" />

Um gráfico usado por um alerta ou relatório não pode ser arquivado enquanto essa dependência
existir. Na listagem de gráficos, a confirmação de arquivamento lista os alertas e
relatórios que usam o gráfico; uma tentativa bloqueada os nomeia e pede que você
os desvincule ou exclua primeiro.

> **Nota:** esta visualização fica atrás da feature flag `SOFT_DELETE`. Com a flag desligada, a
> página e sua entrada de menu ficam ocultas, e as exclusões são permanentes como antes.

<a id="finding-archived-objects"></a>

## Encontrando objetos arquivados

Encontre **Recently Archived** em **Settings → Manage**. Se essa entrada não estiver
disponível em Manage e você tiver acesso à página, ela aparece em
**Settings → User**.

Abra **Recently Archived** e escolha um tipo — **Chart**, **Dashboard** ou
**Dataset** (exibido como **Datasource** quando camadas semânticas estão habilitadas) — no
seletor Type. A visualização mostra um tipo por vez; cada
tipo é lido do próprio endpoint de listagem, então as mesmas regras de acesso em nível de linha que
regem as listagens normais se aplicam aqui.

As confirmações de arquivamento dizem que o item irá para Recently Archived. Mensagens de sucesso
de arquivamento individual e em massa incluem um link direto para o tipo de objeto
correspondente. Notificações com link ficam abertas até serem dispensadas, inclusive enquanto
o mouse está sobre elas ou o foco do teclado as alcança. Os links de recuperação respeitam o prefixo de URL da implantação.
Sem um tipo explícito na URL, a página abre o último tipo arquivado com sucesso
neste navegador, quando você tem permissão de ler esse tipo. Caso contrário, abre o
primeiro tipo que você pode ler. Favoritos podem selecionar um tipo com `/archived/?type=chart`,
`/archived/?type=dashboard` ou `/archived/?type=dataset`. Se esse tipo não estiver
disponível para você, a página seleciona o primeiro tipo que você pode ler.

Arquivar um dataset sem uso não mostra aviso de dependências. Quando um dataset
tem gráficos dependentes, a confirmação lista os objetos afetados e explica
que esses gráficos ficam indisponíveis até o dataset ser recuperado. Os totais de gráficos e
dashboards são separados: alguns gráficos afetados podem não pertencer a nenhum dashboard.

Um dataset arquivado continua reservando seu nome no mesmo banco, catálogo
e schema. Tentar criar um duplicado cita o dataset arquivado na
mensagem de erro. Restaure-o para usar o dataset existente, ou exclua-o permanentemente
em **Recently Archived** antes de criar um substituto.

Com `SOFT_DELETE` habilitado, a aba **Usage** de um dataset inclui os gráficos vigentes acessíveis
e os gráficos arquivados que você pode ver segundo as regras da lista de arquivados.
Dashboards arquivados associados só aparecem quando você passa nas verificações de
acesso ao objeto e é um dos editores deles ou administrador. Ver esses nomes de
relacionamento não dá acesso às páginas nem às APIs dos dashboards, que
exigem permissões próprias. Ativos arquivados ficam marcados e não podem ser abertos
a partir de Usage; restaure-os por **Recently Archived** com as permissões necessárias.
Ser dono do dataset, por si só, não dá acesso a ativos arquivados dependentes.
Por isso o aviso de Usage alerta todos os usuários, mesmo com a lista vazia,
de que arquivar ou excluir permanentemente o dataset pode impedir que ativos
dependentes funcionem após a recuperação. Usage não é um inventário completo
de dependências. As contagens da confirmação de arquivamento de datasets cobrem dependentes vigentes sem
a mesma filtragem por usuário e incluem dashboards conectados apenas por
filtros nativos ou controles de exibição, então essas contagens podem diferir de Usage mesmo
sem ativos arquivados. A exclusão permanente de datasets usa verificações separadas de impacto
de dependências, que também consideram dependências restritas.

Voltar e Avançar restauram, a partir da URL, o tipo selecionado e sua página, ordenação e busca.
Nos cards de gráficos e dashboards das listagens Charts e Dashboards,
use Tab até o botão **More Options** para ler por que Edit ou Archive está indisponível
sem abrir o menu. As ações em si continuam desabilitadas.

Cada linha mostra:

- **Name** — o nome do objeto. Objetos arquivados não podem ser abertos daqui;
  recupere-o primeiro, e ele volta para a listagem normal, onde abre como de costume.
- **Type** — o tipo de objeto selecionado.
- **Archived** — há quanto tempo o objeto foi arquivado (ordenável).
- **Archived by** — o usuário que o arquivou.

<a id="narrowing-the-list"></a>

## Restringindo a lista

- A busca por **Name** filtra por um trecho do nome do objeto.
- Os presets de intervalo de tempo de **Archived** (Last 7 / 30 / 90 days ou All time) restringem
  a lista aos objetos arquivados dentro da janela.

A lista é ordenada pelo momento do arquivamento, do mais recente para o mais antigo. Voltar
e Avançar do navegador restauram os filtros e a página a partir da URL visitada, mantendo os controles
de filtro e os resultados exibidos em sincronia.

<a id="recovering-an-object"></a>

## Recuperando um objeto

Use a ação **Recover** em uma linha para trazer o objeto de volta. Ele volta
imediatamente para a listagem normal e some do arquivo. A recuperação é
limitada aos editores do objeto e aos administradores; você só pode recuperar objetos
que consegue ver nesta visualização.

Ver um objeto arquivado e agir sobre ele são permissões separadas: objetos
que você pode ver, mas não editar, continuam aparecendo na lista. Os botões **Recover** e
**Delete permanently** só aparecem se você tiver permissão de edição para
aquele tipo de objeto; a recuperação de um objeto específico ainda pode ser recusada se você
não for um dos editores dele.

Se um filtro ou controle de exibição de dashboard referencia uma view semântica que foi
excluída enquanto o dashboard estava arquivado, a recuperação remove esse controle inteiro
e seus vínculos em cascata. Controles não afetados, incluindo filtros de tabela, são preservados.
As respostas de restauração da API REST e do MCP incluem um aviso no campo `message`; revise os
filtros restantes antes de confiar nos resultados do dashboard restaurado. Um provedor
desabilitado ou a falta de permissão no datasource, por si só, não remove um controle cuja
view semântica ainda existe.

Controles com IDs de view semântica inválidos também são removidos. Se os metadados armazenados
estiverem malformados, a recuperação ainda tem sucesso, mas deixa os metadados inalterados e pula
a limpeza de filtros; a resposta avisa que os filtros do dashboard precisam de revisão.

<a id="deleting-an-object-permanently"></a>

## Excluindo um objeto permanentemente

Gráficos e dashboards arquivados continuam bloqueando a exclusão das views e camadas
semânticas de que dependem. A recusa inclui o número de dependentes arquivados. Use
**Recently Archived** para restaurá-los e reapontá-los, ou excluí-los permanentemente,
antes de excluir a camada ou view semântica. Se você não tem acesso a esses ativos,
peça ajuda a um administrador.

Ao excluir uma camada ou view semântica, uma recusa por dependência permanece no
diálogo de confirmação, com o total e a contagem de arquivados, os nomes de até 20
ativos bloqueadores que você pode ver e um link para Recently Archived. Bloqueadores arquivados
só são nomeados para usuários que poderiam restaurá-los em Recently Archived (administradores
e editores do ativo com permissão de escrita no tipo de recurso dele); o diálogo conta os demais e sugere procurar um
administrador. A confirmação digitada é preservada, para você tentar de novo depois de remover
ou reapontar os dependentes. As dependências são verificadas quando você confirma a exclusão,
não antes de digitar a confirmação.

Quando uma exclusão em massa de views semânticas é bloqueada, o diálogo de recusa lista cada
view bloqueada com os ativos dependentes que você pode ver e a quantidade de ativos que
não pode ver. Peça ajuda a um administrador com bloqueadores ocultos. Se outras views selecionadas
não tiverem bloqueadores, excluí-las ainda exige uma confirmação separada.

Use a ação **Delete permanently** em uma linha para remover um objeto de vez.
Você precisará confirmar.

Isso não pode ser desfeito. Ao contrário do arquivamento, não move o objeto para lugar nenhum
— o objeto e seu histórico de versões são apagados, e nenhuma janela de retenção
se aplica. O mesmo público que pode recuperar um objeto pode excluí-lo
permanentemente: seus editores e os administradores. Assim como na recuperação, a ação só aparece
se você tiver permissão de edição para aquele tipo de objeto; um objeto específico ainda pode
ser recusado.

Alguns objetos não podem ser excluídos permanentemente enquanto algo ainda depender
deles. Um gráfico usado por um alerta ou relatório, por exemplo, é recusado até que esse
alerta ou relatório seja removido, e o motivo é exibido. Gráficos que pertencem a
dashboards são removidos desses dashboards como parte da exclusão; os
dashboards em si permanecem.

Antes de um dataset arquivado ser excluído permanentemente, o Superset verifica quais
gráficos ainda o usam e quais dashboards contêm esses gráficos. A confirmação
mostra o número total de gráficos e dashboards afetados, identifica os que
você pode acessar e informa os objetos restantes apenas como contagens
restritas. Nomes, identificadores e links restritos não são exibidos. Dependentes
arquivados são incluídos porque ainda podem ser recuperados depois que o dataset
deixar de existir.

Excluir o dataset não exclui esses gráficos ou dashboards. Eles permanecem
sem um dataset utilizável e podem, portanto, ficar quebrados. Se não houver
dependentes, a confirmação informa explicitamente zero gráficos e
dashboards afetados.

A verificação de dependências falha de forma fechada. Enquanto ela carrega, ou se o resultado estiver
indisponível, a exclusão permanente fica desabilitada; cancele ou tente a verificação de novo. O Superset
verifica outra vez quando você envia. Se as dependências mudaram enquanto a confirmação
estava aberta, o impacto atualizado substitui o resultado anterior e você precisa digitar
DELETE de novo para prosseguir.

A retenção agendada também pode excluir permanentemente objetos arquivados após a
janela de retenção, sujeita às regras de exclusão e à configuração do operador
descrita abaixo. É preciso uma execução bem-sucedida; atingir o limite de idade,
por si só, não exclui um objeto.

<a id="configuring-retention-operators"></a>

## Configurando a retenção (operadores)

A tarefa em segundo plano `deletion_retention.purge_soft_deleted` purga os objetos
arquivados elegíveis mais antigos que a janela de retenção. A configuração padrão do Celery beat
a agenda diariamente às 00:00, no fuso horário configurado do Celery.
A tarefa pula a purga quando `SOFT_DELETE` está desligado ou a janela é zero.
Antes de varrer as linhas de um modelo, ela verifica se há uma política de purga. Modelos
com exclusão lógica não suportados são mantidos sem varredura nem tentativa de purga por linha.
Tanto execuções reais quanto dry runs informam `unsupported_models`, um mapa do nome da tabela para
`1` para cada modelo pulado (não é contagem de linhas), e registram um aviso por modelo.
Cada pulo incrementa `deletion_retention.unsupported_models.<table>` uma vez por
execução. Modelos não suportados ficam fora de `would_purge` e não contam como
`cascade_failures`; os modelos suportados continuam usando suas políticas existentes.
Um mapa `unsupported_models` vazio significa que nenhum modelo registrado foi pulado por
esse motivo. Uma raiz cuja varredura de linhas elegíveis gera exceção — uma coluna ilegível, um
erro transitório de banco — é contada em `scan_failures`, incrementa
`deletion_retention.scan_failures.<root>` para essa raiz (o nome da tabela, ou
o nome da classe quando é justamente a leitura do nome da tabela que falha), e registra o gauge
`deletion_retention.scan_failures` da execução, deixando as raízes restantes serem
purgadas normalmente. Linhas que essa raiz já tinha purgado antes da falha continuam nas
contagens informadas, já que essas exclusões foram confirmadas.

Informar um modelo não é o mesmo que purgá-lo: um host adiciona suporte de purga para
suas próprias entidades instalando uma política, descrita a seguir.

Uma distribuição host que traz suas próprias entidades com exclusão lógica pode fornecer
o comportamento de purga delas instalando `PURGE_POLICIES_FUNC`: um callable que retorna
uma `PurgeEntityPolicy` por raiz que ela possui. As políticas instaladas são validadas
contra o grafo de dependências descoberto exatamente como as nativas, e um
modelo que ganha uma política instalada deixa de ser informado como não suportado. Um
provedor que falha, ou que retorna algo diferente de um iterável de
`PurgeEntityPolicy` — lista, tupla, `dict.values()` e generator são
aceitos —, é registrado no log e ignorado, deixando as raízes nativas inalteradas. O mesmo vale para
uma política cuja raiz não é uma classe, o que tudo a jusante pressupõe, e para
uma que redeclara uma raiz nativa de gráfico, dashboard ou dataset ou reivindica
um dos nomes de `entity_type` deles, nos quais a cascata se ramifica. Duas
declarações para uma mesma raiz também são ignoradas, de modo que essa raiz é informada como
não suportada, em vez de purgada por qualquer uma delas arbitrariamente.

O Superset garante a **moldura** em volta de uma purga: a reivindicação com lock, os predicados
de identidade e elegibilidade, o registro de auditoria write-ahead, a exclusão
condicional e a contabilidade de bloqueados/falhos. Dentro dessa moldura, uma
política ou usa os callbacks de limpeza compartilhados, caso em que suas dependências
declaradas são as instruções que eles executam, ou fornece os próprios callbacks
e responde pelo que acontece entre a reivindicação e a exclusão. Em ambos os casos, a moldura
decide se a linha pode mesmo ser purgada, então nenhuma política pode remover uma linha
que não esteja arquivada e além da janela.

A validação não é uma tentativa de provar que uma declaração arbitrária executa
corretamente. Uma política é recusada quando um erro nela excluiria as linhas
erradas ou pularia a limpeza silenciosamente, já que nenhum dos dois se anuncia:

- sua raiz não é indexada por uma única coluna `id`, não tem coluna `deleted_at`,
  tipa `uuid` como `sa.Uuid(native_uuid=False)`, não é uma classe, reivindica um
  `entity_type` no qual a cascata se ramifica, ou está mapeada em uma das tabelas raiz
  do próprio Superset — uma classe diferente sobre a tabela de gráficos continua sendo as linhas
  de gráficos;
- sua classe raiz se chama `Slice`, `Dashboard` ou `SqlaTable`. A cascata de versões
  resolve o tipo de entidade pelo nome simples da classe, então uma classe do host
  com um desses nomes limparia as linhas `version_changes` da entidade nativa
  com o mesmo id — uma vigente, não só uma arquivada. É uma quarta
  identidade reservada, além do modelo, da tabela e do tipo de entidade;
- uma aresta de posse ou associação nomeia a própria tabela da raiz, ou qualquer tabela
  que as políticas do próprio Superset nomeiam. Cada uma dessas arestas é executada como um único `DELETE`,
  sem nada da moldura em volta: nenhum predicado de elegibilidade, nenhum bloqueador, nenhum
  registro de auditoria próprio. Na tabela da própria raiz, ela remove os filhos
  não arquivados da linha purgada; em `slices`, `dashboards` ou `tables`, remove
  gráficos, dashboards ou datasets; em `report_schedule`, remove justamente as
  linhas que o bloqueador nativo existe para proteger; e em `ab_user`, remove
  usuários. Referências a uma raiz do host vindas de tabelas do Superset cabem ao host
  limpar nos próprios callbacks, o que `PRESERVE` deixa livre para fazer;
- duas de suas raízes estão mapeadas na mesma tabela. O índice usa o modelo como chave
  e a varredura itera modelos, então as duas seriam varridas e uma linha purgada sob
  as declarações que a alcançassem primeiro — um filho que uma política possui e a
  outra preserva seria limpo ou ficaria órfão por esse acaso. As duas são
  descartadas, como acontece com duas declarações para um mesmo modelo;
- uma tabela que ela nomeia não pode ser resolvida sem ambiguidade sem um schema, então
  a limpeza a resolveria para outra tabela;
- um alvo de versão não é relativo à raiz, então a limpeza excluiria o histórico de outra
  raiz e deixaria o desta para trás — ou a raiz não tem nenhuma classe de versão,
  caso em que a cascata retorna antes de chegar ao alvo
  e o histórico nomeado simplesmente sobrevive; uma raiz com um filho versionado
  mas sem classe de versão própria remove a declaração e limpa esse
  histórico na própria limpeza. Um alvo também é recusado quando não é uma tabela
  shadow `*_version`: o nome é resolvido contra os metadados vigentes, então,
  sem o sufixo, encontra uma tabela real e a fase de versões exclui
  dela;
- ela declara um efeito de listener, cuja ação decide o que excluir a partir de um
  tipo de entidade que um host não pode reivindicar e, por isso, nunca roda. A purga exclui com
  DML do Core, que não dispara o `after_delete` do ORM; então uma raiz cujo listener registrado
  normalmente faria esse trabalho o executa nos próprios callbacks de limpeza
  e declara isso com `accounts_for_own_listeners` — sem o que
  essa raiz não teria nenhuma política aceita;
- ela declara um bloqueio, que rodaria, mas registra um código de motivo no log de auditoria
  da purga, cujo vocabulário é um conjunto fechado. Um host recusa uma purga
  lançando `PurgeBlockedError` a partir do próprio validador, onde o código
  registrado é claramente dele;
- ela declara uma tabela que é dona de si mesma, uma aresta de posse cujo alvo é a
  própria tabela da raiz — a aresta de volta de um ciclo de chave estrangeira raiz/filho, que
  remove outras raízes vigentes que compartilham esse filho — ou uma tabela alcançável apenas
  por uma associação, sem definir `walks_own_subtree`. Uma limpeza que
  emite uma instrução por aresta declarada alcança um nível e resolve cada
  predicado pelo caminho de posse; então, sem chaves estrangeiras aplicadas, a
  raiz é purgada e as linhas abaixo dela ficam órfãs silenciosamente. Uma política cujo
  `delete_owned_children` percorre a subárvore por conta própria declara isso com esse campo,
  em vez de ser reconhecida pelo callable que contém —
  embrulhar o compartilhado mantém seu comportamento e derrota qualquer verificação desse tipo. O campo
  vale apenas para esse callback, então não isenta a grafia por associação
  da mesma forma, que o item acima recusa de imediato.

Referências a uma raiz do host vindas de tabelas do Superset cabem ao host
limpar nos próprios callbacks: as limpezas de tags e permissões que o Superset roda
para suas raízes são resolvidas a partir de tipos de entidade que um host não pode reivindicar, então nunca
rodam para uma raiz do host.

Cada aplicação resolve o próprio índice, então duas no mesmo processo não
resolvem novamente o índice uma da outra. Um provedor que não pode ser chamado — ou cujo payload
lazy gera exceção ao ser lido — é registrado no log, e as raízes nativas respondem às
leituras por uma janela curta antes de ele ser tentado de novo —
assim, uma indisponibilidade passageira não é lembrada pela vida inteira do processo, e também
não é tentada de novo a cada leitura.

Uma raiz sem política é pulada em vez de varrida, então não é uma
falha. Uma passada em que todas as raízes que *podiam* ser varridas falharam também
incrementa `deletion_retention.failed`, o mesmo contador que uma tarefa que gera exceção
diretamente incrementa, já que isso é uma indisponibilidade, e não o isolamento para o qual existe o
tratamento por raiz. A execução em si ainda retorna as contagens; então configure alertas
nesse contador, e não no resultado da tarefa.

Uma raiz que tipa `uuid` como `sa.Uuid()` é uma forma conhecida que fica para falhar, e
só em um banco de metadados sem tipo UUID próprio — SQLite, MySQL.
Ali, o binding em string do predicado de identidade passa por um processador que
o rejeita, então toda linha elegível gera exceção e é contada; no Postgres, a mesma
declaração faz o binding sem problema, e por isso não é recusada de imediato.
As raízes do próprio Superset usam `sqlalchemy_utils.UUIDType`, que aceita a
string em qualquer lugar.

O resto fica para falhar onde falhar. Um predicado que a limpeza não consegue
montar gera exceção por linha e é contado em `cascade_failures`; uma ordem que uma
chave estrangeira recusa aparece como erro de integridade, que a cascata informa
como purga bloqueada com o código de motivo `cascade_integrity_failure` e
conta em `blocked_by_reference`. De qualquer forma, a tentativa é registrada na
linha de auditoria e isolada na própria raiz, em vez de silenciosamente pulada.

Um host que queira confirmar que esse hook existe antes de depender dele pode verificar
`HOST_POLICIES_CONFIG_KEY` em
`superset.commands.deletion_retention.purge_policy`; instalar a chave em uma
versão sem o hook é inofensivo, já que nada a lê.

A janela é resolvida nesta ordem:

1. Uma política do host, quando instalada como `SOFT_DELETE_RETENTION_DAYS_FUNC`.
   Seu resultado é autoritativo; as duas fontes abaixo não são consultadas.

2. Caso contrário, um valor por implantação definido pela CLI, quando presente:

   ```bash
   superset deletion-retention set-window --days 60
   superset deletion-retention show-window   # print the effective window
   ```

3. Caso contrário, o valor de configuração `SOFT_DELETE_RETENTION_DAYS`, que recebe
   valor inicial da variável de ambiente de mesmo nome e tem padrão 30.

Todas as fontes aceitam dias inteiros de -1 a 36500:

- Zero desabilita a purga agendada, então os objetos arquivados são mantidos até alguém
  excluí-los permanentemente à mão.
- `-1` torna todo objeto arquivado elegível na próxima execução agendada. Isso não
  inicia uma execução, e um objeto com momento de arquivamento no futuro continua inelegível.
- Qualquer outro valor negativo, um valor acima de 36500 ou um não inteiro é inválido.

Um valor inválido adia a purga; nunca encurta a janela. A CLI se recusa
a armazenar um. Um valor armazenado, de configuração ou resultado de política do host
inválido (incluindo uma política do host que falha) é tratado como zero e registra um
aviso. Só um valor armazenado ausente recorre à configuração, e só uma
configuração ausente usa o padrão de 30 dias.

`SOFT_DELETE_PURGE_DRY_RUN` tem padrão `False`: a purga agendada é
destrutiva quando roda. Defina `True` no `superset_config.py` e reinicie
os processos relevantes para registrar no log o que a tarefa *purgaria*, sem excluir
nada. Valide o backlog elegível antes de habilitar a purga real ou de
encurtar uma janela; a primeira execução real pode processar arquivos antigos acumulados.
`SOFT_DELETE_PURGE_MAX_PER_RUN` tem padrão de `1000` gráficos, dashboards ou
datasets raiz por execução agendada. A cascata completa de uma raiz conta como um e
nunca é dividida para caber no teto. Defina `0` ou `None` no `superset_config.py` para remover
o teto. Ele limita exclusões confirmadas, não avaliações de candidatos: raízes bloqueadas
são reavaliadas a cada execução, então um backlog com muitos bloqueios ainda pode exigir
bastante trabalho. Um valor negativo, booleano, string ou fracionário interrompe a
tarefa agendada sem purgar. Com um teto positivo configurado, uma execução real
informa `cap_reached` e `remaining_eligible` para raízes antigas restantes em
todos os modelos suportados. No modo ilimitado, os campos de teto e restante e
seus gauges não são emitidos. O restante com teto inclui
raízes que um bloqueador por referência pode impedir de purgar. Uma falha na contagem do restante,
uma falha de varredura de modelo ou um commit incerto define `remaining_eligible` como `None`
e `remaining_count_complete` como `False`; isso pode acontecer mesmo quando nenhuma purga foi
confirmada. Os totais de purga confirmados são mantidos. Inspecione `scan_failures`,
`commit_uncertain`, o contador `deletion_retention.remainder_count_failed`
e os logs da tarefa para distinguir esses casos. O dry-run varre todo o backlog
elegível independentemente do teto, não grava nada e informa
`eligible_backlog` mais `estimated_capped_runs`; a estimativa supõe que todas as
raízes elegíveis podem ser purgadas. Se a varredura de um modelo falhar, `would_purge` contém só
as contagens coletadas antes da falha; `backlog_count_complete` é `False`
e as duas estimativas de backlog são `None`. Se o banco não confirmar o commit da purga de uma
raiz, a tarefa para sem processar outra raiz e informa
`commit_uncertain`. A possível exclusão reserva uma vaga do teto, sua linha de auditoria
fica pendente para reconciliação e a contagem do restante fica incompleta.
Um commit que o banco rejeita com a conexão ativa é, em vez disso, registrado como
tentativa falha para aquela raiz, contado em `cascade_failures`, e a tarefa
continua com as outras raízes elegíveis sob o mesmo teto.
A CLI `force-purge` do operador continua sem teto.

Com o agendamento diário e o teto padrão, a capacidade agendada é de 1.000 entidades
raiz por dia, e não 1.000 linhas físicas. Um backlog só se esgota quando as purgas
bem-sucedidas superam as raízes que se tornam elegíveis: nesse ritmo, 1.500 novas raízes
elegíveis por dia acrescentam 500 ao backlog por dia. Dimensione `SOFT_DELETE_PURGE_MAX_PER_RUN` no
`superset_config.py`, ou aumente a frequência da tarefa no beat, acima da entrada elegível,
com folga para recuperar o atraso. Resultados repetidos de `cap_reached=True` justificam verificar a
tendência do backlog e a capacidade. Raízes bloqueadas e falhas podem reduzir a vazão real;
aumentar só o teto não remove bloqueadores por referência.

<a id="running-retention-tasks"></a>

### Executando as tarefas de retenção

Para a retenção automática, os operadores precisam de tudo o que segue:

- Um agendador Celery beat e workers rodando, conectados ao broker e às filas
  corretos. Veja [configuração do Celery](../../admin-docs/configuration/async-queries-celery.md).
- Registro das tarefas nos workers. O `CELERY_CONFIG.imports` padrão
  inclui `superset.tasks.deletion_retention` e
  `superset.tasks.version_history_retention`.
- Entradas em `CELERY_CONFIG.beat_schedule` para
  `deletion_retention.purge_soft_deleted` e
  `version_history.prune_old_versions`. Ao substituir o `CELERY_CONFIG`,
  preserve os imports e agendamentos padrão ou forneça entradas equivalentes;
  só registrar a tarefa não agenda a execução.
- Janelas de retenção diferentes de zero e, para a purga de exclusões, `SOFT_DELETE`
  habilitado e `SOFT_DELETE_PURGE_DRY_RUN = False` quando a exclusão real for intencional.

Confira os avisos de inicialização sobre imports ou agendamentos ausentes e verifique as execuções
concluídas e seus resultados nos logs dos workers ou no monitoramento. Um agendamento configurado
não prova que a tarefa rodou com sucesso. As duas tarefas têm controles
separados: o switch de dry-run da purga não desabilita a remoção do histórico de versões.

<a id="immediate-operator-purge"></a>

### Purga imediata pelo operador

Para casos de compliance que não podem esperar a janela, um operador pode purgar
uma única entidade de forma imediata e irreversível pelo UUID:

```bash
superset deletion-retention force-purge --uuid <uuid> --type dashboard
```

Essa CLI exige acesso de shell do operador e pede confirmação. Ela pode
ter como alvo objetos vigentes e arquivados, ignora a janela de retenção e
não é protegida por `SOFT_DELETE_PURGE_DRY_RUN`. Bloqueadores de dependência existentes
ainda podem recusar a exclusão; confira o resultado informado pelo comando, em vez de
supor que a purga pedida aconteceu.

Implementações anteriores retornam código de saída 0 mesmo quando uma dependência bloqueia
a exclusão ou o alvo não existe; implementações com a correção do código de saída
de insucesso retornam 1 nesses casos. Em implantações que podem incluir o
comportamento anterior, a automação precisa inspecionar o resultado informado, e não tratar
o código de saída 0, sozinho, como prova de que os dados foram apagados.

A purga remove a entidade junto com seu
[histórico de versões](./version-history.md). A janela de retenção do próprio histórico
de versões é configurada separadamente e descrita naquela página.
