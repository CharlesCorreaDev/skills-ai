# Conexões com camadas semânticas

<a id="provider-defined-connection-forms"></a>

## Formulários de conexão definidos pelo provedor

As extensões de camada semântica instaladas fornecem seus campos de conexão e textos de ajuda.
Campos obrigatórios são marcados com asterisco. Exemplos em campos vazios são placeholders,
não valores selecionados. Siga a ajuda de cada campo do provedor para configurações opcionais e
condicionalmente obrigatórias.

Uma senha anulável aparece como um único campo de senha opcional. Deixar em branco um valor
nulo que você não tocou o preserva; limpar um valor envia uma string vazia. Os provedores decidem
como esses valores são interpretados.

Os provedores podem marcar um campo de chave privada com `x-input-type: pem` para pedir um editor
de várias linhas. Cole a chave inteira, incluindo as linhas BEGIN e END correspondentes. A verificação
inline só confere o envelope da chave privada, não sua validade criptográfica. Chaves protegidas
por senha também precisam da passphrase. A dica é para chaves privadas, não para certificados.

A descoberta automática de metadados tem debounce. Falhas de descoberta não impedem digitar
valores manualmente quando as sugestões não estão disponíveis. Erros de descoberta usam mensagens fixas,
em vez de exibir exceções do provedor. Ao salvar, é exibido o motivo de validação sanitizado do
servidor, como nome duplicado ou campo de configuração faltando, com uma mensagem
genérica quando não há motivo. Segredos salvos continuam mascarados durante a
edição. Quando uma configuração é reenviada com valores mascarados, as configurações que não são segredo
precisam permanecer inalteradas em qualquer profundidade, inclusive dentro de objetos e listas, e
chaves de dicionário não podem ser adicionadas nem removidas. Enquanto houver alguma máscara, todo campo
declarado como segredo também precisa estar mascarado ou explicitamente nulo. Segredos explícitos não nulos
são recusados mesmo que sejam iguais ao valor salvo, inclusive no nível superior.
Para trocar uma credencial ou alterar outras configurações, digite novamente todas as credenciais.
Um reenvio mascarado sem alterações exige que o schema de configuração do provedor esteja
disponível, seja suportado e não seja ambíguo quanto a quais campos são segredo. Se as
alternativas do schema divergirem ou usarem construções não suportadas (como `type` em lista
ou schemas condicionais), até um reenvio mascarado sem alterações é recusado; digite novamente todas
as credenciais explicitamente.
Uma edição só do nome que omite a configuração não exige esse schema.
Mudar dependências da conexão pode limpar
seleções dependentes, então confira esses campos antes de salvar.

<a id="dependent-source-selectors"></a>

## Seletores de fonte dependentes

Em **Add Semantic View**, mudar o Database selecionado deixa indisponíveis as opções
de Schema dependentes enquanto as novas carregam, incluindo o intervalo de
debounce. Uma resposta correspondente preserva as seleções que continuam válidas e limpa
as que deixaram de ser oferecidas. Se o carregamento falhar, o formulário mantém suas seleções, mas
deixa as opções obsoletas indisponíveis; uma edição posterior no formulário pode tentar de novo uma vez para aquele
estado de dependência. Mudar o Database pede as opções para o novo estado.
Depois de uma atualização com falha, salvar fica bloqueado apenas enquanto um campo dependente
de escolha única tiver opções carregadas.
Se nenhum campo dependente tiver seus pré-requisitos preenchidos, limpar uma fonte obrigatória
mantém as opções dependentes indisponíveis até que essa fonte seja preenchida. Limpar uma
dependência opcional pode, em vez disso, carregar opções para o estado vazio. Views semânticas
listadas para uma dependência anterior são descartadas, e não é possível adicionar views
enquanto as opções dependentes estão carregando.

Ao adicionar uma view semântica, o Superset pede ao provedor que procure o nome dela com
a configuração enviada antes de salvá-la. Se a busca falhar ou não retornar nenhuma view,
a API informa que a view pode não existir ou que a camada semântica pode estar
inacessível, e não a adiciona. Outras views válidas na mesma requisição ainda podem
ser adicionadas. Essa verificação não garante que consultas posteriores terão sucesso.

Uma requisição pode adicionar no máximo `SEMANTIC_VIEW_BULK_CREATE_MAX_VIEWS` views (100 por
padrão); requisições maiores são recusadas antes de qualquer busca. As buscas de uma requisição
compartilham um orçamento de tempo, `SEMANTIC_VIEW_BULK_CREATE_TIMEOUT` (30 segundos por padrão).
O orçamento é verificado antes de cada busca, então uma busca já em execução só é limitada
pelos timeouts da própria camada semântica; mantenha o orçamento bem abaixo dos timeouts do servidor
web e do proxy, para que a resposta chegue. Views não verificadas a tempo são informadas
com o tipo de erro `TIMEOUT` e podem ser tentadas de novo em outra requisição; views adicionadas
antes de o orçamento acabar continuam adicionadas. Views que já existem são recusadas antes
da busca, então reenviar a requisição inteira gasta o orçamento só com as views
que ainda faltam.
