<a id="translation-guide"></a>

# Guia de tradução

Esta página descreve o que traduzir e como decidir os termos para o seu
idioma. Para a mecânica — extrair strings, atualizar catálogos,
compilar e o preenchimento automático com IA — veja
[Contribuindo com traduções](./howtos.md#contributing-translations).
Registre cada decisão no respectivo pull request (veja
[Registrando uma decisão](#registrando-uma-decisão)).

<a id="when-to-keep-the-english-term"></a>

## Quando manter o termo em inglês

Por padrão, traduza todos os termos. Mantenha o termo em inglês apenas nestes casos:

1. Nomes próprios e nomes de produto: o próprio Superset e os nomes de bancos de dados
   e outros produtos.
2. Strings lidas por um programa: palavras-chave SQL, valores de opção, nomes de campos de API,
   nomes de ícones e valores de exemplo. Traduzi-las pode quebrar o Superset. O
   registro `superset/translations/do-not-translate.txt` as lista, e o seu
   catálogo as marca com o comentário `#. do-not-translate`.
3. Termos que o usuário também vê nas próprias ferramentas, por exemplo `Slug`,
   `Backend` ou o nome de um data warehouse. Se as ferramentas do usuário mostram a
   palavra em inglês, mantenha-a, para que o usuário consiga ligar os dois nomes. Se
   as ferramentas mostram uma palavra traduzida, use essa palavra. Por exemplo, o
   catálogo francês traduz `Host` como *Hôte*.

Em toda string traduzida, mantenha os placeholders `%s`, `%(name)s` e `{name}`
exatamente como estão. Um placeholder errado pode causar erro na interface.

Algumas strings contêm links markdown, por exemplo `[ISO 8601](%(iso_url)s)`.
Traduza a string inteira, incluindo o texto entre colchetes. Mantenha
colchetes, parênteses e o placeholder como estão. Mantenha como está o texto
entre crases, como `epoch_s`.

<a id="terms-that-mean-two-things"></a>

## Termos com dois significados

Antes de escolher a tradução de um termo, procure a palavra no seu catálogo.
Verifique se nenhum outro conceito já a usa.

Por exemplo, o catálogo espanhol traduz "Dashboard" como *Panel de control*.
E usa as mesmas palavras para o painel de controles do Explore, em "Select values in
highlighted field(s) in the control panel". O romeno (*Panou de control*) e o
sérvio (*Контролна табла*) têm o mesmo problema. Revisar strings isoladas
não encontra o problema, porque cada string parece correta sozinha.

<a id="rules-for-the-whole-catalog"></a>

## Regras para o catálogo inteiro

Algumas escolhas valem para todas as strings de um idioma. Faça cada escolha uma vez
e registre-a:

- Tratamento formal ou informal. Por exemplo, o catálogo espanhol usa *tú*, como em
  *Haz clic*.
- Substantivos que designam pessoas. Decida como escrevê-los. Se ainda não houver decisão,
  prefira uma redação neutra, quando o idioma permitir.
- Ortografia e pontuação. Por exemplo, tradutores de russo escolhem *ё* ou *е*,
  e os tradutores de cada idioma escolhem se uma mensagem de uma frase
  termina com ponto final.
- Formas de plural. Uma entrada no plural precisa de todas as formas que o seu idioma usa. A
  linha `Plural-Forms` no cabeçalho do catálogo indica o número de formas. Por
  exemplo, o espanhol tem duas (`nplurals=2`) e o romeno tem três.

<a id="deciding-on-a-term"></a>

## Decidindo um termo

Quando um termo tem traduções diferentes no catálogo, conte quantas vezes cada
uma aparece. Normalmente a forma mais comum é a escolha certa. Não é a escolha certa
quando quebra alguma regra desta página. Em espanhol, *Panel de control*
é a tradução mais comum de "Dashboard" — e é exatamente a colisão acima.

Falantes nativos do idioma decidem no pull request. Escreva quais outras
opções você rejeitou e por quê. Mude um termo já acordado em um pull request próprio,
para que os revisores o vejam como uma decisão de terminologia.

<a id="recording-a-decision"></a>

## Registrando uma decisão

Registre uma decisão de terminologia na descrição do pull request que a
toma. Escreva o termo, a tradução que ele substitui, a contagem e as opções
rejeitadas. Dê ao pull request um título como `fix(i18n-es): ...`,
para que uma busca nos pull requests mergeados o encontre.

<a id="context-for-a-single-string"></a>

## Contexto para uma única string

Às vezes uma string não fica clara sem o código. Nesse caso, um desenvolvedor pode
adicionar um comentário `i18n:` à string. Veja
[Adicionando contexto para tradutores](./howtos.md#adding-context-for-translators).
Se você é tradutor e uma string não está clara, abra uma issue citando a
string. Você também pode adicionar o comentário você mesmo em um pull request.
