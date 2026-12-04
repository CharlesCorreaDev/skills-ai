<a id="contributing"></a>

# Contribuindo

O Superset é um projeto da [Apache Software Foundation](https://www.apache.org/theapacheway/index.html).
Os principais contribuidores (committers) do Superset se comunicam sobretudo pelos canais abaixo (abertos a qualquer pessoa):

- [Lista de e-mails](https://lists.apache.org/list.html?dev@superset.apache.org)
- [Comunidade Apache Superset no Slack](http://bit.ly/join-superset-slack)
- [Issues no GitHub](https://github.com/apache/superset/issues)
- [Pull requests no GitHub](https://github.com/apache/superset/pulls)
- [Discussões no GitHub](https://github.com/apache/superset/discussions)
- [Calendário da comunidade Superset](https://superset.apache.org/community)

Outras referências:

- [Wiki do Superset (diretrizes de código e recursos adicionais)](https://github.com/apache/superset/wiki)

<a id="orientation"></a>

## Orientação

Repositórios que contêm pacotes relacionados ao Superset:

- [apache/superset](https://github.com/apache/superset)
  é o repositório principal, com o pacote Python `apache_superset`
  distribuído no [PyPI](https://pypi.org/project/apache_superset/). Ele também
  contém os principais bundles TypeScript/JavaScript e as aplicações React do Superset,
  na pasta [superset-frontend](https://github.com/apache/superset/tree/master/superset-frontend).
- [github.com/apache-superset](https://github.com/apache-superset) é a
  organização do GitHub onde mantemos pequenas ferramentas, forks e ideias
  experimentais relacionadas ao Superset.

<a id="types-of-contributions"></a>

## Tipos de contribuição

<a id="report-bug"></a>

### Reportar bug

A melhor forma de reportar um bug é abrir uma issue no GitHub. Inclua:

- Nome e versão do seu sistema operacional.
- Versão do Superset.
- Passos detalhados para reproduzir o bug.
- Quaisquer detalhes do seu ambiente local que possam ajudar no diagnóstico.

Ao colar stack traces do Python, use
[blocos de código Markdown](https://help.github.com/articles/creating-and-highlighting-code-blocks/).

_Observação: pedidos de funcionalidade abertos como Issues no GitHub serão movidos para Discussions._

<a id="submit-ideas-or-feature-requests"></a>

### Enviar ideias ou pedidos de funcionalidade

O melhor caminho é abrir uma [discussão na categoria "Ideas"](https://github.com/apache/superset/discussions/categories/ideas) no GitHub:

- Explique em detalhes como funcionaria.
- Mantenha o escopo o mais restrito possível, para facilitar a implementação.
- Lembre-se de que este é um projeto voluntário e que suas contribuições são tão bem-vindas quanto as de qualquer pessoa :)

Para propor funcionalidades grandes ou mudanças importantes no código, e ajudar a conduzi-las, crie uma **Superset Improvement Proposal (SIP)**. Veja o modelo em [SIP-0](https://github.com/apache/superset/issues/5602).

<a id="fix-bugs"></a>

### Corrigir bugs

Navegue pelas issues do GitHub. Issues marcadas com `#bug` estão abertas
a quem quiser implementá-las.

<a id="implement-features"></a>

### Implementar funcionalidades

Navegue pelas issues do GitHub. Issues marcadas com
`#feature` estão abertas a quem quiser implementá-las.

<a id="improve-documentation"></a>

### Melhorar a documentação

O Superset sempre pode ter documentação melhor,
seja na documentação oficial, em docstrings, em arquivos Markdown em `docs/`
ou mesmo na web, como posts de blog ou artigos. Veja [Documentação](./howtos.md#contributing-to-documentation) para mais detalhes.

<a id="add-translations"></a>

### Adicionar traduções

Se você domina um idioma além do inglês, pode ajudar a traduzir os textos
da interface do Superset. Você pode trabalhar nos dicionários existentes em
`superset/translations/<language_code>/LC_MESSAGES/messages.po` ou até
criar um dicionário para um idioma novo.
Veja [Traduzindo](./howtos.md#contributing-translations) para mais detalhes.

<a id="ask-questions"></a>

### Fazer perguntas

Existe a [tag `apache-superset`](https://stackoverflow.com/questions/tagged/apache-superset) no [StackOverflow](https://stackoverflow.com/). Use-a ao fazer perguntas.

<a id="types-of-contributors"></a>

## Tipos de contribuidores

Seguindo o modelo de governança da Apache Software Foundation (ASF), o Apache Superset tem um conjunto específico de papéis:

<a id="pmc-member"></a>

### Membro do PMC

Um membro do Project Management Committee (PMC) é uma pessoa eleita pelo PMC para ajudar a gerir o projeto. Membros do PMC respondem pela saúde geral do projeto, incluindo o desenvolvimento da comunidade, a gestão de releases e a governança, além da direção técnica do projeto.

Mais informações sobre PMCs de projetos Apache: https://www.apache.org/foundation/governance/pmcs.html

### Committer

Um committer é uma pessoa eleita pelo PMC para ter acesso de escrita (commit) ao repositório. Pode modificar código, documentação e site, e aceitar contribuições de outras pessoas.

A lista oficial de committers e membros do PMC está [aqui](https://projects.apache.org/committee.html?superset).

<a id="contributor"></a>

### Contribuidor

Um contribuidor é qualquer pessoa que tenha contribuído com o projeto de alguma forma, incluindo (mas não só) código, testes, documentação, issues e discussões.

> Você também pode consultar as diretrizes do projeto para promoção a membro do PMC: https://github.com/apache/superset/wiki/Guidelines-for-promoting-Superset-Committers-to-the-Superset-PMC

<a id="security-team"></a>

### Equipe de segurança

A equipe de segurança é um subconjunto selecionado de membros do PMC, committers e não committers responsável por tratar questões de segurança.

Novos membros são escolhidos pelos membros do PMC em votação. Você pode pedir para entrar enviando uma mensagem para private@superset.apache.org. No entanto, a equipe deve ser pequena e focada em resolver problemas de segurança, então os pedidos são avaliados caso a caso e o tamanho da equipe é mantido relativamente pequeno, limitado a contribuidores ativamente focados em segurança.

A equipe deve seguir o [processo de tratamento de vulnerabilidades da ASF](https://apache.org/security/committers.html#asf-project-security-for-committers).

Cada nova questão de segurança é acompanhada como um ticket JIRA no [projeto de segurança do Superset no JIRA da ASF](https://issues.apache.org/jira/secure/RapidBoard.jspa?rapidView=588&projectKey=SUPERSETSEC).

Membros da equipe de segurança devem:

- Ter um [ICLA](https://www.apache.org/licenses/contributor-agreements.html) assinado com a Apache Software Foundation.
- Não revelar informações sobre questões de segurança pendentes e não corrigidas a ninguém (incluindo seus empregadores), salvo autorização expressa dos membros da equipe — por exemplo, se a equipe concordar que diagnosticar e resolver um problema exige o envolvimento de especialistas externos.

O release manager — o contribuidor que conduz o lançamento de uma versão específica do Apache Superset — é, por padrão, membro da equipe de segurança. Porém, não se espera que atue ativamente na avaliação, discussão e correção de questões de segurança.

Membros da equipe de segurança também devem seguir estas expectativas gerais:

- Participar ativamente da avaliação, discussão, correção e liberação de questões de segurança no Superset.
- Evitar discutir correções de segurança em fóruns públicos. Descrições de pull requests (PRs) não devem conter informação sobre questões de segurança. O ticket JIRA correspondente deve conter o link para o PR.
- Membros que contribuírem para uma correção podem ser listados como desenvolvedores de remediação no relatório do CVE, junto com sua afiliação profissional (se quiserem incluí-la).

<a id="getting-started"></a>

## Primeiros passos

Pronto para contribuir? Veja como começar:

1. **[Configure seu ambiente](./development-setup.md)** — rode o Superset localmente
2. **[Encontre algo para fazer](#tipos-de-contribuição)** — escolha uma issue ou funcionalidade
3. **[Envie sua contribuição](./submitting-pr.md)** — crie um pull request
4. **[Siga as diretrizes](./guidelines.md)** — garanta a qualidade do código

Bem-vindo(a) à comunidade Apache Superset! 🚀
