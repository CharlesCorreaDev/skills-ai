<a id="contribution-guidelines"></a>

# Diretrizes de contribuição

<a id="pull-request-guidelines"></a>

## Diretrizes de pull request

Uma filosofia que queremos incentivar fortemente é

> Antes de criar um PR, crie uma issue.

O objetivo é separar o problema das possíveis soluções.

**Correções de bug:** se você só está corrigindo um bug pequeno, tudo bem enviar um pull request direto, mas recomendamos fortemente abrir uma issue detalhando o que está sendo corrigido. Isso ajuda caso não aceitemos aquela correção específica mas queiramos continuar acompanhando o problema. Lembre-se de que os mantenedores se reservam o direito de aceitar ou rejeitar PRs, então é melhor separar a issue do código que a corrige. Em alguns casos, os mantenedores podem pedir que você crie uma issue separada do PR antes de prosseguir.

**Refatoração:** refatorações pequenas podem ser um PR independente, detalhando o que está sendo refatorado e por quê. Se houver preocupações, os mantenedores podem pedir que você crie um `#SIP` para o PR antes de prosseguir.

**Funcionalidades/mudanças grandes:** se você pretende alterar a API pública ou fazer mudanças não triviais na implementação, exigimos que abra uma nova issue como `#SIP` (Superset Improvement Proposal). Assim chegamos a um acordo sobre a proposta antes que você invista esforço significativo nela. Você pode enviar um PR junto com o SIP (às vezes necessário para demonstração), mas não revisaremos nem faremos merge do código até que o SIP seja aprovado.

Em geral, PRs pequenos são sempre mais fáceis de revisar do que PRs grandes. A boa prática é quebrar o trabalho em PRs menores e independentes que referenciem a mesma issue. Isso reduz muito o tempo de retorno.

Se quiser compartilhar um trabalho que ainda não está pronto para merge, crie um [Draft PR](https://github.blog/2019-02-14-introducing-draft-pull-requests/). Isso permite que os mantenedores e o CI priorizem PRs mais maduros.

Por fim, nunca envie um PR que deixe a branch master quebrada. Se o PR faz parte de vários PRs para completar uma funcionalidade grande e não funciona sozinho, você pode criar uma feature branch e fazer merge de todos os PRs relacionados nela antes de abrir um PR da feature branch para a master.

<a id="protocol"></a>

### Protocolo

<a id="authoring"></a>

#### Autoria

- Preencha todas as seções do modelo de PR.
- Dê ao PR um título com um dos seguintes prefixos semânticos (inspirados no [Karma](http://karma-runner.github.io/0.10/dev/git-commit-msg.html])):

  - `feat` (nova funcionalidade)
  - `fix` (correção de bug)
  - `docs` (mudanças na documentação)
  - `style` (formatação, ponto e vírgula faltando etc.; sem mudança de lógica)
  - `refactor` (refatoração de código)
  - `test` (adicionar testes faltantes, refatorar testes; sem mudança de lógica)
  - `chore` (atualizar tarefas etc.; sem mudança de lógica)
  - `perf` (mudança relacionada a desempenho)
  - `build` (ferramentas de build, configuração do Docker)
  - `ci` (executor de testes, workflows do GitHub Actions)
  - `other` (mudanças que não se encaixam acima — deve ser raro!)
  - Exemplos:
    - `feat: export charts as ZIP files`
    - `perf(api): improve API info performance`
    - `fix(chart-api): cached-indicator always shows value is cached`

- Adicione o prefixo `[WIP]` ao título se não estiver pronto para revisão (WIP = trabalho em andamento). Recomendamos criar o PR com `[WIP]` primeiro e removê-lo depois de passar nos testes de CI e ler suas alterações ao menos uma vez.
- Se acredita que seu PR traz uma mudança potencialmente incompatível, coloque um `!` depois do prefixo semântico e antes dos dois-pontos no título, assim: `feat!: Added foo functionality to bar`
- **Capturas de tela/GIFs:** mudanças na interface exigem capturas de antes/depois, ou GIF para interações
  - Ferramentas de captura recomendadas ([Kap](https://getkap.co/), [LICEcap](https://www.cockos.com/licecap/), [Skitch](https://download.cnet.com/Skitch/3000-13455_4-189876.html))
  - Se nenhuma captura for fornecida, os committers marcarão o PR com o rótulo `need:screenshot` e não revisarão até que ela seja enviada.
- **Dependências:** tenha cuidado ao adicionar novas dependências e evite as desnecessárias.
  - Para Python, inclua-a no `pyproject.toml` com eventuais restrições específicas e
    no `requirements.txt` fixada em uma versão específica, garantindo que o build
    da aplicação seja determinístico.
  - Para TypeScript/JavaScript, inclua novas bibliotecas no `package.json`
- **Testes:** o pull request deve incluir testes, como doctests, testes unitários ou ambos. Resolva todos os erros e falhas de teste. Veja [Testes](./howtos.md#testing) para saber como rodá-los.
- **Documentação:** se o pull request adiciona funcionalidade, a documentação deve ser atualizada no mesmo PR.
- **CI:** os revisores não revisarão o código até que todos os testes de CI passem. Às vezes há testes instáveis (flaky). Você pode fechar e reabrir o PR para rodar o CI novamente. Reporte se o problema persistir. Depois que a correção do CI for implantada na `master`, faça rebase do seu PR.
- **Cobertura de código:** garanta que a cobertura de código não diminua.
- Remova o `[WIP]` quando estiver pronto para revisão. O merge pode acontecer logo após a aprovação, então garanta que o PR está pronto e não conte com mais tempo para edições pós-aprovação.
- Se o PR não estiver pronto para revisão e ficar inativo por mais de 30 dias, será fechado por inatividade. O autor pode reabri-lo e atualizá-lo.

<a id="reviewing"></a>

#### Revisão

- Use um tom construtivo ao escrever revisões.
- Se forem necessárias mudanças, diga claramente o que precisa ser feito antes que o PR possa ser aprovado.
- Se pedirem que você atualize seu pull request com algumas mudanças, não é preciso criar outro. Envie as mudanças para a mesma branch.
- Os committers se reservam o direito de rejeitar qualquer PR e, em alguns casos, podem pedir que o autor abra uma issue.

<a id="test-environments"></a>

#### Ambientes de teste

- Membros da organização Apache no GitHub podem subir um ambiente de teste efêmero diretamente em um pull request criando um comentário contendo (apenas) o comando `/testenv up`.
  - A participação na organização precisa ser pública para que essa validação funcione.
- Feature flags podem ser definidas para o ambiente de teste informando o nome da flag (com prefixo `FEATURE_`) e o valor depois do comando.
  - Formato: `/testenv up FEATURE_<feature flag name>=true|false`
  - Exemplo: `/testenv up FEATURE_DASHBOARD_NATIVE_FILTERS=true`
  - Várias flags podem ser definidas em um único comando, separadas por espaço
- O script do workflow cria um comentário com o endereço e as informações de login do ambiente efêmero.
- Ambientes de teste podem ser criados assim que o workflow de CI de build Docker do PR terminar com sucesso.
- Atualmente, os ambientes de teste não se atualizam automaticamente quando novos commits são adicionados ao pull request.
- Atualmente, os ambientes de teste não suportam workers assíncronos, embora isso esteja planejado.
- Ambientes em execução são desligados quando o pull request é fechado.

Você também pode acessar o ambiente efêmero de cada PR diretamente pelo padrão de URL:
`https://pr-{PR_NUMBER}.superset.apache.org`

<a id="merging"></a>

#### Merge

- É necessária ao menos uma aprovação para fazer merge de um PR.
- O PR costuma ficar aberto por pelo menos 24 horas antes do merge.
- Depois do merge, [feche as issues correspondentes](https://help.github.com/articles/closing-issues-using-keywords/).

<a id="post-merge-responsibility"></a>

#### Responsabilidade pós-merge

- Os mantenedores podem contatar o autor do PR se ele introduzir novos problemas.
- Os mantenedores podem reverter suas mudanças se um problema crítico for encontrado, como quebrar o CI da branch master.

<a id="managing-issues-and-prs"></a>

## Gerenciando issues e PRs

Para lidar com as issues e PRs que chegam, os committers os leem e os marcam com rótulos para categorizar e ajudar contribuidores a identificar onde agir, já que os contribuidores costumam ter especialidades diferentes.

Objetivos da triagem

- **Para issues:** categorizar, filtrar, sinalizar ações necessárias por parte dos autores.
- **Para PRs:** categorizar, sinalizar ações necessárias por parte dos autores. Se o PR estiver pronto para revisão, sinalizar ações necessárias por parte dos revisores.

Primeiro, adicione **rótulos de categoria (também chamados de hash labels)**. Toda issue/PR deve ter um hash label (exceto spam). Rótulos que começam com `#` definem o tipo da issue/PR:

| Rótulo          | para issue                                                                                                              | para PR                                                                                                                           |
| --------------- | ----------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `#bug`          | Relato de bug                                                                                                           | Correção de bug                                                                                                                   |
| `#code-quality` | Descreve problema de código, arquitetura ou produtividade                                                               | Refatoração, testes, ferramentas                                                                                                  |
| `#feature`      | Pedido de nova funcionalidade                                                                                           | Implementação de nova funcionalidade                                                                                              |
| `#refine`       | Propõe melhorias como ajustar espaçamento ou refinar o estilo da UI, excluindo novas funcionalidades, correções e refatorações | Implementação de melhorias como ajustar espaçamento ou refinar o estilo da UI, excluindo novas funcionalidades, correções e refatorações |
| `#doc`          | Documentação                                                                                                            | Documentação                                                                                                                      |
| `#question`     | Solução de problemas: instalação, execução local, como fazer algo. Pode virar `#bug` depois.                            | N/A                                                                                                                               |
| `#SIP`          | Superset Improvement Proposal                                                                                           | N/A                                                                                                                               |
| `#ASF`          | Tarefas relacionadas às políticas da Apache Software Foundation                                                         | Tarefas relacionadas às políticas da Apache Software Foundation                                                                   |

Depois, adicione outros tipos de rótulo conforme o caso.

- **Rótulos descritivos (dot labels):** começam com `.` e descrevem detalhes da issue/PR, como `.ui`, `.js`, `.install`, `.backend` etc. Cada issue/PR pode ter zero ou mais dot labels.
- **Rótulos de necessidade:** seguem o padrão `need:xxx` e descrevem o trabalho necessário para avançar, como `need:rebase`, `need:update`, `need:screenshot`.
- **Rótulos de risco:** seguem o padrão `risk:xxx` e descrevem o risco potencial de adotar o trabalho, como `risk:db-migration`. A intenção é entender melhor o impacto e chamar atenção para PRs que precisam de testes mais rigorosos.
- **Rótulos de status:** descrevem o status (`abandoned`, `wontfix`, `cant-reproduce` etc.). Issues/PRs rejeitados ou fechados sem conclusão devem ter um ou mais rótulos de status.
- **Rótulos de versão:** seguem o padrão `vx.x`, como `v0.28`. Em issues, indicam a versão em que o bug foi reportado. Em PRs, indicam o primeiro release que incluirá o PR.

Os committers também podem atualizar o título para refletir o conteúdo da issue/PR se o título do autor não for descritivo o suficiente.

Se o PR passa nos testes de CI e não tem rótulos `need:`, está pronto para revisão: adicione o rótulo `review` e/ou `design-review`.

Se uma issue/PR ficar inativa por pelo menos 30 dias, será fechada. Se não tiver rótulo de status, adicione `inactive`.

Ao criar um PR que você quer incluir em um release específico, marque-o com o rótulo de versão. Por exemplo, para que um PR seja considerado para o Superset 1.1, use o rótulo `v1.1`.

<a id="automatically-applied-labels"></a>

### Rótulos aplicados automaticamente

Alguns rótulos são aplicados pelo CI e não manualmente, a partir de regras mantidas na wiki do projeto, para que os committers possam atualizá-las sem abrir um PR:

- [Labeling Automation](https://github.com/apache/superset/wiki/Labeling-Automation) lista todas as páginas da wiki que controlam rótulos.
- [Label Rosters](https://github.com/apache/superset/wiki/Label-Rosters) mapeia rótulos para usuários do GitHub, para rótulos que dependem de quem abriu o PR ou a issue (por exemplo `utsc2026`, para estudantes contribuindo por meio de uma disciplina universitária).
- [Audit Hold Paths](https://github.com/apache/superset/wiki/Audit-Hold-Paths) mapeia rótulos `hold:audit-*` para caminhos de arquivo. Um PR que altera um desses caminhos fica bloqueado para merge até que um revisor verifique o risco descrito naquela página e remova o rótulo.

Uma seção de qualquer dessas páginas também pode listar revisores. O CI solicita revisão deles quando um PR recebe o rótulo daquela seção (quando o PR sai de draft) — é assim que funcionam as solicitações de revisão baseadas em caminho sem uma entrada no `CODEOWNERS`.

A wiki é editada pelos committers e cada página guarda seu histórico completo de edições. As mudanças entram em vigor em poucos minutos. O workflow (`.github/workflows/wiki-labeler.yml`) limita quais rótulos cada página pode aplicar, então adicionar um novo rótulo de roster ainda exige um PR. Toda edição da wiki também é verificada pelo `.github/workflows/wiki-labels-lint.yml`, que falha e notifica o editor se a página deixar de ser lida corretamente.

<a id="revert-guidelines"></a>

## Diretrizes de reversão

Reverter mudanças que estão causando problemas na branch master é uma parte normal e esperada do processo de desenvolvimento. Em uma comunidade open source, nem sempre é possível entender por completo as ramificações de uma mudança. Com isso em mente, eis algumas considerações ao avaliar uma reversão:

- **Disponibilidade do autor do PR:** se o autor original ou quem fez o merge está bem disponível e pode entregar uma correção em tempo razoável, isso é um contraindicativo para reverter.
- **Gravidade do problema:** quão grave é o problema na master? Ele impede o projeto de avançar? Há impacto para usuários? Que porcentagem de usuários terá problema?
- **Tamanho da mudança a reverter:** reverter um único PR pequeno é muito menos arriscado do que reverter uma mudança enorme, com vários PRs.
- **Idade da mudança a reverter:** reverter um PR recém-mergeado é mais aceitável do que reverter um PR antigo. Um bug descoberto em um PR antigo provavelmente não está causando problemas graves e generalizados.
- **Risco inerente à reversão:** a reversão vai quebrar funcionalidade crítica? O remédio é mais perigoso que a doença?
- **Dificuldade de criar uma correção:** quando o problema tem solução clara, pode ser preferível implementar e fazer merge de uma correção em vez de reverter.

Se decidir que reverter é desejável, é responsabilidade de quem faz a reversão:

- **Contatar as partes interessadas:** o autor do PR e quem fez o merge devem ser contatados e informados da reversão.
- **Fornecer passos de reprodução concisos:** garanta que o problema possa ser claramente entendido e reproduzido pelo autor original do PR.
- **Submeter a reversão a code review:** a reversão deve ser aprovada por outro committer.

**Reverta sem receio para manter a `master` estável**:

- Falhas de build
- Falhas de teste
- Bugs críticos em produção
- Vulnerabilidades de segurança

**Como reverter**:

1. Use o botão de revert do GitHub quando possível
2. Crie um PR com explicação clara
3. Marque o autor original
4. Trabalhe com ele em uma correção

<a id="design-guidelines"></a>

## Diretrizes de design

<a id="capitalization-guidelines"></a>

### Diretrizes de capitalização

#### Sentence case

Use capitalização em sentence case (apenas a primeira letra maiúscula) para tudo na interface (exceto estes **).

Sentence case é predominantemente minúsculo. Capitalize apenas o caractere inicial da primeira palavra e outras palavras que exigem maiúscula, como:

- **Nomes próprios.** Objetos do produto _não_ são considerados nomes próprios — ex.: dashboards, charts, saved queries etc. Nomes de funcionalidades proprietárias, ex.: SQL Lab, Preset Manager, _são_ considerados nomes próprios
- **Siglas** (ex.: CSS, HTML)
- Ao se referir a **rótulos da UI que são, eles mesmos, capitalizados** a partir do sentence case (ex.: títulos de página — Dashboards page, Charts page, Saved queries page etc.)
- Entrada do usuário refletida na UI. Ex.: uma aba de dashboard nomeada pelo usuário

**Sentence case vs. title case:**
Title case: "A Dog Takes a Walk in Paris"
Sentence case: "A dog takes a walk in Paris"

**Por que sentence case?**

- É geralmente aceito como o mais rápido de ler
- É a forma mais fácil de distinguir substantivos comuns de nomes próprios

**Bons exemplos:**

- "Select a database"
- "Create new chart"
- "View all dashboards"

**Maus exemplos:**

- "Select a Database"
- "Create New Chart"
- "View All Dashboards"

<a id="how-to-refer-to-ui-elements"></a>

#### Como se referir a elementos da UI

Ao escrever sobre um elemento da UI, use a mesma capitalização usada na UI.

Por exemplo, se um campo de entrada tem o rótulo "Name", refira-se a ele como "Name input field". Da mesma forma, se um botão tem o rótulo "Save", o correto é "Save button".

Se uma página do produto se chama "Settings", refira-se a ela assim:
"Edit your personal information on the Settings page".

Muitas vezes uma página tem o mesmo título dos objetos que contém. Nesse caso, refira-se à página como aparece na UI e aos objetos como substantivos comuns:

- Upload a dashboard on the Dashboards page
- Go to Dashboards
- View dashboard
- View all dashboards
- Upload CSS templates on the CSS templates page
- Queries that you save will appear on the Saved queries page
- Create custom queries in SQL Lab then create dashboards

Ao escrever sobre elementos da UI:

- Use **negrito** para elementos clicáveis: "Click **Save**"
- Use aspas para campos de texto: 'Enter "My Dashboard" in the name field'
- Seja específico quanto ao tipo de elemento: botão, link, dropdown etc.

<a id="exceptions-to-sentence-case"></a>

#### **Exceções ao sentence case

Use title case apenas para:

- Nomes de produto (Apache Superset)
- Nomes próprios
- Siglas (SQL, API, CSV)
- Rótulos de entrada, botões e abas da UI ficam todos em maiúsculas
- Valores digitados pelo usuário (ex.: nomes de colunas, nomes de abas do SQL Lab) devem manter a capitalização original

<a id="programming-language-conventions"></a>

## Convenções de linguagem de programação

### Python

Usamos:

- **[Ruff](https://docs.astral.sh/ruff/)** para lint e formatação
- **[Mypy](http://mypy-lang.org/)** para verificação de tipos

O código Python deve:

- Seguir a PEP 8
- Usar type hints em todo código novo
- Usar nomes de variáveis descritivos
- Incluir docstrings em módulos, classes e funções
- Tratar exceções adequadamente
- Evitar variáveis globais

Os parâmetros do `config.py` (acessíveis pelo dicionário `app.config` do Flask) são
considerados sempre definidos e, portanto, devem ser acessados diretamente via

```python
blueprints = app.config["BLUEPRINTS"]
```

em vez de

```python
blueprints = app.config.get("BLUEPRINTS")
```

ou similares, pois a segunda forma causa problemas de tipagem. A primeira é do tipo `List[Callable]`,
enquanto a segunda é do tipo `Optional[List[Callable]]`.

<a id="typing--type-hints"></a>

#### Tipagem / type hints

Todo código Python novo deve incluir type hints:

Para garantir clareza, consistência e legibilidade, _todas_ as funções novas devem usar
[type hints](https://docs.python.org/3/library/typing.html) e incluir uma
docstring.

Observe que, conforme a [PEP-484](https://www.python.org/dev/peps/pep-0484/#exceptions), não
há sintaxe proposta para listar explicitamente as exceções lançadas; por isso, a
recomendação é colocar essa informação na docstring, ou seja:

```python
import math
from typing import List, Optional, Dict, Any, Union


def sqrt(x: Union[float, int]) -> Union[float, int]:
    """
    Return the square root of x.

    :param x: A number
    :returns: The square root of the given number
    :raises ValueError: If the number is negative
    """

    return math.sqrt(x)


def process_data(
    data: List[Dict[str, Any]],
    filter_empty: bool = True
) -> Optional[Dict[str, Any]]:
    """
    Process a list of data dictionaries.

    Args:
        data: List of dictionaries containing data
        filter_empty: Whether to filter empty entries

    Returns:
        Processed data dictionary or None if no valid data
    """
    if not data:
        return None

    # Process data...
    return processed_data
```

Use o `mypy` para verificar os tipos:

```bash
mypy superset
```

### TypeScript

Usamos:

- **ESLint** para lint
- **Oxfmt** para formatação
- **TypeScript** em modo strict

O TypeScript é totalmente suportado e é a linguagem recomendada para todos os novos componentes
de frontend. Ao modificar funções/componentes existentes, migrar para TypeScript é
bem-vindo, mas não obrigatório. Exemplos de migração de funções/componentes para TypeScript estão
em [#9162](https://github.com/apache/superset/pull/9162) e [#9180](https://github.com/apache/superset/pull/9180).

O código TypeScript deve:

- Evitar tipos `any` — use tipos TypeScript adequados
- Usar componentes funcionais com hooks no React
- Incluir comentários JSDoc em funções complexas
- Usar convenções de nomenclatura consistentes
- Tratar erros adequadamente

Exemplo:

```typescript
interface User {
  id: number;
  name: string;
  email?: string;
}

export function processUser(user: User): string {
  // Avoid using 'any'
  const { name, email } = user;
  return email ? `${name} <${email}>` : name;
}
```

<a id="additional-guidelines"></a>

## Diretrizes adicionais

<a id="commit-messages"></a>

### Mensagens de commit

- Use mensagens de commit claras e descritivas
- Comece com um verbo no imperativo
- Referencie números de issue quando aplicável

Bom: "Fix dashboard filter bug when dataset is deleted"
Ruim: "Fixed stuff"

<a id="code-review-etiquette"></a>

### Etiqueta de code review

- Seja respeitoso e construtivo
- Foque no código, não na pessoa
- Dê sugestões específicas de melhoria
- Reconheça o bom trabalho
- Esteja aberto a abordagens diferentes

<a id="documentation"></a>

### Documentação

- Atualize a documentação para qualquer mudança visível ao usuário
- Inclua exemplos de código quando ajudarem
- Mantenha a linguagem clara e concisa
- Teste mudanças na documentação localmente

<a id="security"></a>

### Segurança

- Nunca faça commit de segredos ou credenciais
- Valide toda entrada do usuário
- Use consultas parametrizadas em SQL
- Siga as diretrizes da OWASP
- Reporte problemas de segurança de forma privada para private@superset.apache.org

<a id="questions"></a>

## Dúvidas?

Se tiver dúvidas sobre estas diretrizes, pergunte em:

- [Slack #development](https://apache-superset.slack.com)
- [GitHub Discussions](https://github.com/apache/superset/discussions)
