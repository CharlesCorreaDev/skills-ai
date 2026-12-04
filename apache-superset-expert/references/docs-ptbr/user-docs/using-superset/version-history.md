<a id="version-history"></a>

# Histórico de versões

O Superset pode registrar o histórico de um gráfico ou dashboard conforme você o edita, e
permite ver, restaurar ou criar uma cópia a partir de qualquer versão anterior.

O painel lista cada versão salva com autor, data/hora e uma descrição simples
do que mudou — "Chart renamed to Q3 Revenue", "Added filter on
'Region'" — em vez de um diff bruto. Você pode buscar no histórico e filtrá-lo
para mudanças na própria entidade ou nas coisas de que ela depende.

<img src="https://superset.apache.org/img/version-history/version-history-panel.jpg" alt="Painel ilustrativo de histórico de versões de uma build anterior, mostrando a versão atual e um salvamento anterior; os rótulos de versão inicial diferem" width="360" />

Este screenshot ilustra o painel em uma build anterior. Seu rótulo **First tracked
save** é anterior aos rótulos de versão inicial descritos abaixo.

Os painéis de histórico de versões descritos aqui se aplicam a **gráficos e dashboards**.
Datasets não têm painel de histórico próprio, mas suas edições são capturadas
pelo versionamento no backend e expostas pelas APIs de versões de datasets e pela
atividade relacionada. Datasets também participam da exclusão lógica e podem ser recuperados em
[Arquivados recentemente](./recently-archived.md).

<a id="enabling-and-disabling-it"></a>

## Habilitando e desabilitando

| Configuração | Tipo | Efeito |
| --- | --- | --- |
| `VERSION_HISTORY` | Feature flag | Habilita a interface de histórico de versões de gráficos e dashboards e as APIs de suporte |
| `ENABLE_VERSIONING_CAPTURE` | Valor de config | Registra versões conforme as entidades são salvas |

Ambos vêm ligados por padrão. Para desligar o recurso:

```python
# superset_config.py
FEATURE_FLAGS = {"VERSION_HISTORY": False}
ENABLE_VERSIONING_CAPTURE = False
```

Reinicie o Superset e seus workers para que a mudança na captura tenha efeito.
Com `VERSION_HISTORY` desligado, os endpoints de lista de versões, snapshot de versão, atividade e
restauração de versão retornam 404 para quem passa pelas permissões de rota existentes.
A flag não concede acesso: quando habilitada, as permissões de rota
e a condição de editor no nível do objeto continuam obrigatórias.

Desabilitar só a captura mantém o histórico existente legível quando `VERSION_HISTORY`
está habilitado, mas **Restore** fica indisponível (404). Desabilitar só
`VERSION_HISTORY` não interrompe a captura nem a retenção, e não muda o
CRUD comum de gráficos, dashboards ou datasets nem a recuperação de exclusões lógicas.

Hosts podem configurar separadamente `VERSIONING_CAPTURE_PREDICATE`, um callable
que recebe a sessão SQLAlchemy. O padrão, `None`, preserva o comportamento de captura.
Uma decisão falsa pula as gravações de baseline, shadow, histórico de associação e registros de mudança,
enquanto os salvamentos comuns do ORM continuam persistindo. A restauração de versão retorna 404 quando
a captura é negada. O kill switch de inicialização `ENABLE_VERSIONING_CAPTURE` continua prevalecendo.
O host precisa manter as decisões locais ao tenant e estáveis durante uma transação, tratar
indisponibilidades esperadas de serviços e limitar qualquer cache à transação/requisição. Esse
hook não governa a retenção nem exclui histórico existente.

Integrações host podem exigir `superset.versioning.utils.HOST_POLICY_API_VERSION`
igual a `1` antes de instalar políticas. Esse contrato inclui os gates de feature das APIs de versão,
captura e restauração com escopo de transação, chave canônica de retenção
e o callback autoritativo de retenção de exclusões lógicas. Um host downstream precisa adotar uma
revisão do core que forneça o contrato inteiro, e não apenas configurar uma flag de interface.

Importações e gravações ORM em segundo plano usam o mesmo predicado; os hosts precisam fornecer
o contexto de tenant ali também. SQL em massa mantém suas limitações de captura existentes.
Após reabilitar, edições puladas não são reconstruídas. Se uma entidade não tem
histórico, sua primeira edição habilitada registra o baseline existente antes da edição, com o
estado vigente naquele momento; uma entidade com histórico continua a partir da próxima mudança capturada.

Desabilite os dois juntos: captura desligada com a interface ligada gera um painel que
para de ser preenchido — um histórico vazio ou desatualizado faz a entidade parecer
inalterada. O histórico só se acumula enquanto a captura está ligada; edições feitas com ela
desligada não são reconstruídas.

No commit, uma falha opcional de captura de histórico isolada por um rollback bem-sucedido
de savepoint pode omitir o histórico e ainda deixar o salvamento ter sucesso. Um erro de banco
fora desse isolamento, ou uma transação ou savepoint perdidos, rejeita
o salvamento inteiro. Isso vale tanto para salvamentos comuns de conteúdo quanto para operações de arquivamento:
o Superset não informa sucesso quando não consegue garantir que as mudanças do usuário
sobreviveram à falha de captura.

<a id="retention"></a>

## Retenção

A tarefa em segundo plano `version_history.prune_old_versions` remove o histórico
expirado. A configuração padrão do Celery beat a agenda diariamente às 03:00,
no fuso horário configurado do Celery. Ela só roda quando o beat e os workers estão
rodando com o agendamento e o registro de tarefa necessários; veja o
[checklist do operador](./recently-archived.md#running-retention-tasks).

A retenção do histórico é configurada de forma independente com `VERSION_HISTORY_RETENTION_DAYS`
no `superset_config.py` ou na variável de ambiente de mesmo nome. O padrão
é 30 dias; defina `0` para desabilitar a remoção. A tarefa agendada de retenção preserva
as versões vigentes e remove o histórico fechado elegível mais antigo que a janela configurada.
`VERSION_HISTORY_PRUNE_MAX_TRANSACTIONS_PER_RUN` tem padrão `1000` transações
inteiras por execução agendada. As linhas shadow e os registros de mudança da transação
são removidos juntos; o teto conta transações, não linhas físicas. Defina o
teto como `0` ou `None` no `superset_config.py` para uma execução ilimitada. Tetos negativos,
booleanos, strings e fracionários são inválidos e interrompem a tarefa sem
excluir histórico. Uma execução que atinge o teto informa `cap_reached`, `remaining_eligible` e
`remaining_count_complete`. O restante é exato quando a sondagem limitada
cobre o backlog; caso contrário, é um limite inferior a partir das primeiras 1.000 transações
candidatas antigas depois do ponto de parada da varredura. Se essa sondagem
falhar após uma remoção bem-sucedida, o restante é `None`, sem ocultar os
totais de exclusões confirmadas. Um backlog só se esgota quando a remoção bem-sucedida supera
o ritmo com que transações se tornam elegíveis. Com o agendamento diário e o teto
padrão, a capacidade agendada é de 1.000 transações por dia. Nesse ritmo,
uma entrada elegível de 1.500 por dia faz o backlog crescer 500 por dia. Dimensione o teto no
`superset_config.py`, ou aumente a frequência da tarefa no beat, para superar a entrada
elegível e deixar capacidade para recuperar o atraso. Resultados repetidos de `cap_reached=True` justificam
verificar a tendência do backlog e a capacidade disponível; leia-os junto com a completude
do restante e os erros da tarefa. Exclusões de histórico vigente podem reduzir a vazão real.
Se o resultado de um commit no banco for incerto, a tarefa para, em vez de
tentar de novo aquela janela, para não gastar outra cota do teto na mesma
execução. A tarefa informa um erro porque não consegue afirmar quantas transações
foram confirmadas. Um `OperationalError` definitivo, inclusive um rejeitado no
commit com conexão válida, pode ser tentado até três vezes.
Monitore o gauge
`superset.versioning.retention.remaining_count_complete` junto com o gauge
`remaining_eligible_at_least`, para que um zero de limite inferior não seja lido como
backlog vazio.
A chave publicada `SUPERSET_VERSION_HISTORY_RETENTION_DAYS` continua como fallback
obsoleto: sua janela positiva é preservada, e qualquer valor não positivo ainda
desabilita a remoção. Migre um `-1` legado ou outro valor negativo de desabilitação para a nova
chave com valor `0`. Um `-1` explícito na nova chave, ao contrário, torna o histórico fechado elegível
na próxima execução agendada e registra um aviso na inicialização.
Se uma config customizada faz star-import dos padrões do Superset e mantém as duas chaves, um
valor novo herdado de 30 dias é ambíguo; a janela legada desabilitada ou mais longa (a mais segura) prevalece.
Remova a chave antiga ao migrar explicitamente nessa config.
O valor inicial por ambiente aceita de -1 a 36500. Um valor ausente usa o padrão de 30
dias; valores informados inválidos, incluindo não inteiros e valores fora desse
intervalo, adiam a remoção com 0. Mudar a retenção não habilita o acesso ao histórico
nem a captura.

Um valor definido no `superset_config.py` segue as mesmas regras. Ele é verificado quando
a configuração carrega e de novo a cada execução da tarefa: um valor não inteiro ou
fora do intervalo registra um aviso e adia a remoção com 0. Isso não faz a execução falhar
nem volta para 30 dias. Reinicie os processos relevantes após mudar
valores de ambiente ou de configuração.

A remoção preserva as linhas de versões vigentes e suas transações âncora,
qualquer que seja a idade. Ela não preserva todas as linhas históricas que compartilham
uma dessas transações: linhas fechadas podem ser removidas quando a transação que as fechou
expira. A retenção pode, portanto, remover histórico usado por prévias
e restaurações; o histórico de versões não substitui backups.

Defina `VERSION_HISTORY_PRUNE_DRY_RUN = True` no `superset_config.py` para varrer
todo o backlog elegível sem excluir nada. O resultado inclui
`eligible_backlog` e `estimated_capped_runs`; uma transação âncora vigente fica
excluída dos dois. A configuração de dry-run precisa ser booleana; um valor inválido
pula a tarefa agendada sem excluir histórico. Nem `VERSION_HISTORY` nem
`ENABLE_VERSIONING_CAPTURE` desabilitam a remoção do histórico existente. Para preservar
o histórico com o recurso desligado, defina o valor de retenção como `0` e mantenha a
entrada da tarefa no agendamento do beat: remover a entrada registra um aviso de agendamento
ausente a cada inicialização.

As duas configurações de retenção aceitam `-1` para elegibilidade imediata na próxima execução
normal de limpeza, e não execução imediata. O corte é o relógio da execução: linhas com data
futura continuam inelegíveis. Versões atuais e entidades vigentes continuam protegidas;
a purga de exclusões lógicas ainda exige uma entidade excluída e passa pelas verificações normais de cascata,
dependências, feature gate e dry-run. Outros valores negativos são inválidos.

A limpeza de entidades arquivadas é separada: `SOFT_DELETE_RETENTION_DAYS` tem padrão de
30 dias quando ausente e aceita o valor inicial por variável de ambiente de mesmo nome (-1 a 36500;
0 desabilita a purga agendada). Valores informados inválidos ou grandes demais adiam a purga
agendada com 0. Um host pode instalar `SOFT_DELETE_RETENTION_DAYS_FUNC` para fornecer
uma janela inteira autoritativa antes do override armazenado pela CLI. Resultados inválidos ou
indisponíveis do callback adiam a purga com 0; eles não usam valores armazenados.
Sem esse callback, a janela armazenada pela CLI continua tendo precedência sobre a config.
A CLI rejeita janelas fora de -1 a 36500. Janelas armazenadas malformadas ou grandes demais
e valores de config em tempo de execução adiam a purga agendada com 0, preservando os dados
até o operador corrigir a janela. Só uma janela armazenada ausente recorre
à config; só uma configuração ausente usa o padrão de 30 dias.
Resoluções de janela inválida em tempo de execução e falhas de política do host emitem o
contador `deletion_retention.invalid_window` e um aviso; um `0` intencional não
emite esse contador. Ele conta resoluções, incluindo leituras da CLI e da config do cliente,
e não execuções de limpeza. Valores iniciais de ambiente inválidos são convertidos em `0`
na inicialização e informados por um aviso de inicialização.
Isso não muda a purga forçada explícita nem a proteção de período de carência para downgrade.
Os passos do operador para objetos arquivados estão em
[Arquivados recentemente](./recently-archived.md#configuring-retention-operators).

A purga permanente também remove os registros de histórico de versões relacionados ao objeto purgado,
independentemente de `VERSION_HISTORY_RETENTION_DAYS` ou do agendamento separado de remoção
de histórico. Definir a retenção do histórico como `0` desabilita a remoção agendada do histórico,
não essa cascata de purga. Por exemplo, com retenção de exclusões lógicas de 30 dias e
retenção de histórico de 180 dias, purgar permanentemente um objeto após sua janela de exclusão
lógica também remove as versões associadas, mesmo as com menos de 180 dias.
Uma janela de histórico mais longa não estende a recuperação de objetos excluídos: a restauração
na aplicação fica indisponível após a purga permanente. Essa limpeza tem escopo no
objeto purgado e no histórico próprio/de associação dele, não no histórico de entidades não relacionadas;
transações de versão compartilhadas só são removidas quando nenhum histórico remanescente as usa.

<a id="viewing-history"></a>

## Visualizando o histórico

Uma versão inicial sem marcação recebe o rótulo **Starting version**: históricos mais antigos
não conseguem distinguir com segurança uma criação original de um baseline retroativo.
Baselines registrados explicitamente e importações mantêm os rótulos **Original version**
e **Imported**. Novas criações e clones rastreados recebem o rótulo
**Created**; o histórico antigo sem marcação não é rerrotulado retroativamente. Entradas
antigas sem classificação explícita de criação podem manter os rótulos **Cloned** ou
**First tracked save**.

Em um gráfico, abra **… (ações) → View version history** no Explore. Um dashboard
usa a mesma entrada no próprio menu **… (ações)**.

O histórico se sobrepõe ao lado direito da área de trabalho do Explore, abaixo do cabeçalho,
inclusive em telas largas, sem redimensionar o gráfico. Ele pode cobrir conteúdo do gráfico,
como as últimas colunas de uma tabela ou os pontos de dados mais recentes, além da contagem de linhas,
informações de cache e controles de resultados. Feche o histórico para ver o gráfico inteiro.
Fechar o histórico também sai de qualquer prévia de versão ativa e volta ao gráfico
vigente.

Em dashboards e gráficos, abrir o histórico pelo menu de ações move o foco do teclado
para o botão de fechar. Pressione **Escape** com o foco no painel para fechá-lo
e devolver o foco ao botão de ações. Se um menu ou a confirmação de restauração estiver
aberto, o primeiro **Escape** o fecha e deixa o histórico aberto.

A entrada aparece para usuários que podem editar a entidade — a mesma regra que o servidor
aplica para sobrescrevê-la: administradores, mais qualquer pessoa cujos sujeitos estejam entre os
editores da entidade. Usuários que não podem editar não veem o painel.

Essa regra é aplicada pelo servidor, e não só refletida na interface: os endpoints de versões
e de atividade recusam usuários sem direito de edição na entidade específica,
então um usuário somente leitura também não consegue obter o histórico de uma entidade pela API.
Guest tokens de embedding são recusados de cara, qualquer que seja a condição de editor que
o papel deles possa ter.

Pode aparecer uma entrada que ninguém digitou: o primeiro salvamento, pelo editor de gráficos,
de um gráfico criado por uma versão mais antiga do Superset, por uma importação ou pela
API pode registrar uma entrada única de migração de configurações junto com a mudança
do usuário, conforme configurações legadas são reescritas para a forma moderna. Em um gráfico
aberto normalmente no Explore, quase nada dessa reescrita é registrado — no
máximo, uma configuração legada removida pode aparecer como limpa; quando se chega ao Explore
a partir de um dashboard, de um link compartilhado ou de uma URL que escolhe o tipo de
gráfico, um primeiro salvamento pode trazer mais dessas reescritas automáticas. Isso
acontece no máximo uma vez por gráfico por atualização de versão, e os salvamentos seguintes registram só
o que o usuário mudou.

O painel de histórico aberto é atualizado após um salvamento bem-sucedido; você não precisa
fechá-lo e reabri-lo para ver a nova versão.

<a id="previewing-a-version"></a>

## Pré-visualizando uma versão

Selecionar uma versão a carrega na página para você vê-la antes de decidir
qualquer coisa.

Algumas entradas de atividade, como adicionar um gráfico a um dashboard sem mudar as
propriedades salvas do dashboard, não têm snapshot de versão correspondente.
Elas continuam visíveis no histórico, mas não podem ser pré-visualizadas, restauradas nem abertas
como novo gráfico ou dashboard. Essas linhas mostram "No saved version to preview"
e não são interativas. Você ainda pode expandir o grupo de salvamento para ler as
mudanças. As ações de prévia e de versão só ficam disponíveis quando há um snapshot
salvo; a versão atual não oferece Restore porque já é a vigente.

<img src="https://superset.apache.org/img/version-history/version-history-preview.jpg" alt="Prévia ilustrativa de gráfico de uma build anterior, com as ações Restore, Open as new chart e Close preview; só o grupo First tracked save está destacado" />

Este screenshot ilustra as ações de prévia em uma build anterior. Ele
usa o rótulo antigo **First tracked save**. O grupo vigente mantém o rótulo
**Current**.

Enquanto uma prévia está ativa:

- Uma faixa no topo marca a página como histórica e nomeia a versão.
- O dashboard ou gráfico em si fica inerte — filtros, controles e interações
  do gráfico ficam desabilitados, para que nada que você clique seja confundido com editar
  a entidade vigente. Você ainda pode rolar e navegar entre abas.
- Salvar fica indisponível. A prévia nunca grava.

Feche a prévia para voltar à versão vigente, junto com as seleções de filtros
que você tinha antes de abri-la.

Uma prévia de dashboard reconstrói o layout como era, inclusive gráficos que
foram removidos do dashboard desde então. Um gráfico que foi excluído
de vez não pode ser reconstruído; seu espaço mostra um placeholder.
Um gráfico arquivado ou indisponível por outro motivo também mostra um placeholder. Um editor
pode restaurar gráficos arquivados em **Recently Archived**. Os outros gráficos da
versão continuam aparecendo normalmente na prévia.
Espaços vazios de gráficos deixados por cópias antigas de dashboards são reparados ao salvar,
preservando o tamanho. Espaços desconectados são religados a um contêiner alcançável.

A prévia é uma aproximação fiel da versão, não uma reprodução pixel a pixel.
As propriedades salvas do próprio dashboard — título, CSS, metadados, descrição,
slug, certificação, estado de rascunho ou publicado e tema — são mostradas como
eram. Os gráficos, porém, são renderizados com as definições atuais, e não com as
definições que tinham naquela versão, e a composição de gráficos de um dashboard é
reconstruída a partir do layout salvo, então gráficos que pertenciam ao dashboard
sem aparecer no layout não são representados. A restauração aplica o estado
capturado completo, então um dashboard restaurado pode diferir da prévia nesses
aspectos.

<a id="restoring-a-version"></a>

## Restaurando uma versão

Antes de restaurar um dashboard, o diálogo de confirmação conta os gráficos membros atuais
que não eram membros da versão selecionada. Ele avisa que restaurar
removerá esses gráficos do dashboard, sem excluir os gráficos em si.
A contagem inclui membros arquivados e não posicionados, reflete a composição no momento em que o
diálogo a verifica e pode mudar se outro usuário editar o dashboard antes de você
confirmar. Se a verificação falhar, o diálogo avisa que a quantidade a remover é desconhecida.

**Restore** reescreve a entidade de volta para a versão selecionada. Vale saber duas
coisas:

- **A restauração acrescenta uma versão.** Restaurar não exclui, por si só, os estados
  dos quais você saiu. Voltar a um desses estados depende de o histórico dele
  ainda estar disponível; a retenção e a exclusão permanente podem removê-lo.
- **A restauração de um dashboard pode ser parcial.** Se a versão referenciava gráficos que
  foram excluídos permanentemente desde então, eles não são religados, e o Superset
  informa quantos. Os espaços de layout voltam como estavam na versão.
  Gráficos arquivados não são pulados: são vinculados ao dashboard como na
  versão, então restaurar um deles do arquivo depois o coloca de volta nesse
  dashboard. Um gráfico arquivado que não estava na versão é desvinculado, então
  restaurá-lo do arquivo depois não o coloca de volta neste dashboard.
  Se um gráfico que a restauração está recolocando ou desvinculando for excluído permanentemente
  durante a restauração, nada é alterado e o Superset pede que você tente
  de novo; a nova tentativa restaura a versão sem esse gráfico.

A restauração é oferecida aos mesmos usuários que podem editar a entidade, e não é oferecida
para entidades gerenciadas externamente, cuja fonte da verdade fica fora do Superset
e sobrescreveria a restauração na próxima sincronização.

<a id="opening-a-version-as-something-new"></a>

## Abrindo uma versão como algo novo

Use o menu **… (ações)** no cabeçalho de um grupo de salvamento para abrir aquela versão como
um novo gráfico ou dashboard. Linhas individuais de mudança de campo com snapshot salvo
selecionam aquela versão; selecionar a versão atual sai da prévia histórica.
Linhas sem snapshot salvo não podem ser selecionadas. Linhas de mudança de campo não
têm menus de ações próprios.

**Open as new** cria um gráfico ou dashboard totalmente novo a partir da versão
selecionada e deixa o original intocado. É a opção mais segura quando você
quer um estado antigo de volta, mas não tem certeza de que quer abrir mão do atual.

O quanto da versão é levado difere por entidade, porque os dois caminhos de cópia
também diferem. Um novo gráfico é montado a partir da própria versão: nome,
tipo de visualização, dataset, controles, query context, descrição e timeout
de cache. Um novo dashboard pega título, CSS, configurações e layout da
versão selecionada. Descrição, slug, certificação e tema não são copiados.
Configurações ausentes nessa versão usam os padrões, em vez de herdar valores
do dashboard vigente. Configurações específicas de gráficos, incluindo gráficos expandidos, isenções de refresh
e configuração de cross-filter, mantêm só os gráficos presentes no layout copiado.
Quando os gráficos são duplicados, essas configurações passam a se referir aos novos IDs de gráfico.

A cópia a partir de versão envia `replace_metadata: true` para a API de cópia de dashboards, tratando
o payload obrigatório `json_metadata` como as configurações completas a copiar. As demais cópias
(incluindo Save as e o duplicate do MCP) omitem essa flag e mesclam as configurações informadas
com as do dashboard de origem. Configurações específicas de gráficos são podadas e remapeadas nos dois
modos. Atualizações comuns de dashboard continuam mesclando as configurações como antes.

Ao copiar um dashboard **e seus gráficos**, espaços de gráficos arquivados na cópia
viram placeholders dizendo "This archived chart was not copied." As posições e tamanhos
no layout são preservados, mas eles não apontam para o original arquivado.
Restaurar esse gráfico original depois, portanto, não o anexa à cópia.
Só gráficos vigentes incluídos no layout copiado são clonados, então abrir uma versão
antiga não traz gráficos adicionados depois. O dashboard de origem não muda,
e salvamentos comuns de dashboards e restaurações de gráficos mantêm o comportamento existente
de religação.
Essa regra não muda a cópia de um dashboard sem copiar seus gráficos.

Copiar com gráficos recusa um espaço de layout que ainda referencia um gráfico vigente
removido da composição do dashboard. O erro identifica o espaço e a
divergência de composição; nenhuma cópia parcial é salva. Repare o layout de origem antes de
tentar de novo. Referências de gráficos malformadas também retornam erro de validação (HTTP 422).

Salvar um dashboard remove espaços de gráficos duplicados e desconectados antes de transformar gráficos
ausentes em placeholders. IDs de gráficos em string numérica ou número inteiro são armazenados como
inteiros, para que os gráficos salvos continuem disponíveis aos escopos de filtros nativos e cross-filters.
Espaços vazios de cópias antigas ainda viram placeholders com o tamanho preservado.

<a id="what-gets-recorded"></a>

## O que é registrado

As versões capturam o próprio estado salvo da entidade — nome, tipo de visualização
e controles de um gráfico; título, layout, filtros e propriedades de um dashboard.

A linha do tempo também mostra atividade **relacionada**: mudanças em coisas de que a entidade
depende, como o dataset por trás de um gráfico. Elas aparecem como contexto e
não podem ser restauradas a partir do histórico da própria entidade — a restauração atua na entidade
que você está vendo.

Mudanças feitas fora de um salvamento, como edições de propriedade (owners) ou permissões, não fazem parte
do histórico de versões.

<a id="chart-archive-activity-on-dashboards"></a>

### Atividade de arquivamento de gráficos em dashboards

Com `SOFT_DELETE` e a captura de versionamento habilitados, arquivar um gráfico registra
um evento de arquivamento para cada dashboard que o contém no momento da captura.
`VERSION_HISTORY` controla se a interface e as APIs de suporte expõem essa atividade;
desligá-lo não interrompe a captura de arquivamentos. Com a flag habilitada, os dashboards
mostram **Chart archived: &lt;nome do gráfico&gt;** na atividade relacionada. Arquivamentos em massa mostram
uma entrada por gráfico. A entrada usa o nome do gráfico e o momento da captura do arquivamento, e continua
sendo uma entrada de arquivamento depois que o gráfico é recuperado. O histórico do próprio gráfico contém só
atividade de conteúdo.

A composição é capturada depois que as mudanças da transação de arquivamento foram enviadas ao banco (flush).
Um gráfico anexado enquanto a captura estava desabilitada pode, portanto, aparecer na atividade de
arquivamento do dashboard; um desanexado nesse intervalo, não. Mudanças posteriores de composição
não movem entradas antigas de arquivamento entre dashboards. Dashboards arquivados
mantêm a composição capturada e podem mostrar a atividade após a recuperação.
Um dashboard sem histórico de conteúdo salvo pode mostrar atividade de arquivamento sem uma
entrada **Original version**.

Entradas de arquivamento não têm ações de prévia de conteúdo, restaurar versão nem abrir como novo.
Gráficos arquivados não têm link para o Explore; recuperar um gráfico habilita o link de novo.
Recupere gráficos por **Recently Archived**: restaurar uma versão de conteúdo não
os desarquiva. Eventos explícitos de recuperação não são registrados. A última versão de conteúdo
do gráfico continua sendo a atual após a recuperação, sem outro salvamento.

As permissões de histórico continuam valendo: o histórico de dashboards exige acesso de edição, nomes
relacionados exigem acesso ao recurso relacionado, e os detalhes do autor e das mudanças brutas
exigem acesso de edição a esse recurso. Para recursos relacionados arquivados, o autor e os
detalhes brutos continuam ocultos para leitores que não são Admin, inclusive quem arquivou. O painel
rotula um autor oculto ou indisponível como **System**; esse rótulo não comprova que
a ação foi automatizada.

A purga permanente remove as entradas de arquivamento de um gráfico de todos os dashboards, mesmo quando a retenção de histórico está desabilitada ou é mais longa
que a retenção de arquivados. A retenção normal de histórico também pode remover atividade de
arquivamento expirada; a composição arquivada não mantém transações expiradas vivas.

Aplique a migração do banco antes de habilitar a captura de arquivamentos. Arquivamentos feitos com
a captura desabilitada, negados por política do host, ou pulados porque o armazenamento de captura
estava indisponível não são preenchidos retroativamente. Se a captura estava desabilitada durante o arquivamento e uma
gravação posterior cria o primeiro baseline de conteúdo, sua atribuição vem dos campos de auditoria
armazenados na linha arquivada e pode creditar quem arquivou; ela não reconstrói um
evento de arquivamento.

<a id="resuming-capture-after-a-disabled-interval"></a>

### Retomando a captura após um intervalo desabilitado

Quando um snapshot de dataset ou dashboard é salvo com a captura habilitada, o estado dos
filhos é reconciliado no commit: colunas e métricas do dataset e a composição de gráficos
do dashboard. Isso permite que um snapshot tirado após um intervalo sem captura restaure o
estado presente quando esse snapshot foi salvo. Isso não recria os eventos de edição
ausentes nem cria registros de mudança para filhos que o salvamento de retomada não
modifica. Quando esse salvamento modifica um filho, o diff registrado pode incluir
mudanças do intervalo desabilitado. A reconciliação de composição de dashboards nunca
sobrescreve o conteúdo compartilhado de gráficos.

A reconciliação faz parte da mesma transação. Se ela falhar, o salvamento falha e
precisa ser revertido; um snapshot incompleto não pode ser apresentado como restaurável.
Snapshots anteriores não são reparados retroativamente. Se a captura foi desabilitada
antes de esse comportamento ser implantado, snapshots mais antigos que abrangem esse intervalo podem
não ter histórico de filhos ou de composição e não devem ser usados para restauração.
