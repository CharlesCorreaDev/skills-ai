<a id="handlebars-chart"></a>

# Gráfico Handlebars

O gráfico Handlebars permite renderizar os resultados de uma consulta com um template [Handlebars](https://handlebarsjs.com/) customizado. Isso dá controle total sobre como os dados são exibidos — de tabelas simples a layouts HTML ricos.

<a id="basic-usage"></a>

### Uso básico

No editor do gráfico, escreva um template Handlebars no campo **Template**. Os resultados da consulta ficam disponíveis como `data`, um array de objetos (um por linha).

```handlebars
{{#each data}}
  <p>{{this.name}}: {{this.value}}</p>
{{/each}}
```

<a id="built-in-helpers"></a>

### Helpers nativos

O Superset registra vários helpers customizados, além dos helpers padrão do Handlebars.

#### `dateFormat`

Formata uma data usando strings de formato do [Day.js](https://day.js.org/).

```handlebars
{{dateFormat my_date format='MMMM YYYY'}}
```

| Opção    | Padrão       | Descrição                               |
| -------- | ------------ | --------------------------------------- |
| `format` | `YYYY-MM-DD` | String de formato compatível com Day.js |

> **Dica pt-BR:** `{{dateFormat minha_data format='DD/MM/YYYY'}}` gera datas no formato brasileiro.

---

#### `stringify`

Converte um objeto em string JSON, ou qualquer outro valor em sua representação em string.

```handlebars
{{stringify myObj}}
```

---

#### `formatNumber`

Formata um número de acordo com o locale.

```handlebars
{{formatNumber myNumber 'en-US'}}
```

| Opção    | Padrão  | Descrição                 |
| -------- | ------- | ------------------------- |
| `locale` | `en-US` | Tag de idioma BCP 47 (ex.: `pt-BR`) |

---

#### `parseJson`

Converte uma string JSON em um objeto utilizável no template.

```handlebars
{{parseJson myJsonString}}
```

---

#### `group`

Agrupa um array de objetos por uma chave, com o [handlebars-group-by](https://github.com/nicktindall/handlebars-group-by). A chave é passada como argumento hash `by`.

```handlebars
{{#group data by="department"}}
  <h3>{{value}}</h3>
  {{#each items}}
    <p>{{this.name}}</p>
  {{/each}}
{{/group}}
```

---

<a id="helpers-from-just-handlebars-helpers"></a>

### Helpers do just-handlebars-helpers

O Superset também registra todos os helpers da biblioteca [just-handlebars-helpers](https://github.com/leapfrogtechnology/just-handlebars-helpers). Eles incluem uma grande variedade de helpers de comparação, matemática, strings e condicionais. Os mais usados são:

> **Nota:** esses nomes são específicos do `just-handlebars-helpers` e diferem de outras
> bibliotecas de helpers do Handlebars — em especial do `handlebars-helpers`, que chama os
> helpers matemáticos de `add`, `subtract`, `multiply` e `divide`. Chamar um helper que
> não está registrado gera `Missing helper: "..."`, o que deixa o gráfico em branco;
> por isso vale conferir o nome nas tabelas abaixo antes de usá-lo.

<a id="comparison"></a>

#### Comparação

| Helper | Descrição                  | Exemplo                        |
| ------ | -------------------------- | ------------------------------ |
| `eq`   | Igualdade estrita          | `{{#if (eq status "active")}}` |
| `eqw`  | Igualdade fraca            | `{{#if (eqw count "5")}}`      |
| `neq`  | Desigualdade estrita       | `{{#if (neq role "admin")}}`   |
| `neqw` | Desigualdade fraca         | `{{#if (neqw count "5")}}`     |
| `lt`   | Menor que                  | `{{#if (lt score 50)}}`        |
| `lte`  | Menor ou igual             | `{{#if (lte score 100)}}`      |
| `gt`   | Maior que                  | `{{#if (gt price 0)}}`         |
| `gte`  | Maior ou igual             | `{{#if (gte age 18)}}`         |

<a id="logical"></a>

#### Lógicos

| Helper     | Descrição                          | Exemplo                                  |
| ---------- | ---------------------------------- | ---------------------------------------- |
| `and`      | E lógico                           | `{{#if (and isActive isVerified)}}`      |
| `or`       | OU lógico                          | `{{#if (or isAdmin isMod)}}`             |
| `not`      | NÃO lógico                         | `{{#if (not isDisabled)}}`               |
| `ifx`      | Condicional inline                 | `{{ifx isActive "Yes" "No"}}`            |
| `coalesce` | Retorna o primeiro valor não falso | `{{coalesce nickname name "Anonymous"}}` |

<a id="string"></a>

#### Strings

| Helper            | Descrição                                          | Exemplo                        |
| ----------------- | -------------------------------------------------- | ------------------------------ |
| `capitalizeFirst` | Primeira letra maiúscula                           | `{{capitalizeFirst name}}`     |
| `capitalizeEach`  | Primeira letra de cada palavra maiúscula           | `{{capitalizeEach title}}`     |
| `uppercase`       | Converte para maiúsculas                           | `{{uppercase status}}`         |
| `lowercase`       | Converte para minúsculas                           | `{{lowercase email}}`          |
| `excerpt`         | Trunca em um tamanho e acrescenta reticências      | `{{excerpt description 100}}`  |
| `sprintf`         | Formatação no estilo printf                        | `{{sprintf "%.1f" score}}`     |
| `concat`          | Concatena valores                                  | `{{concat first " " last}}`    |
| `join`            | Junta um array com um separador                    | `{{join tags ", "}}`           |
| `first` / `last`  | Primeiro ou último elemento de um array            | `{{first items}}`              |
| `newLineToBr`     | Converte quebras de linha em `<br>` (exige `{{{ }}}`) | `{{{newLineToBr notes}}}`   |

<a id="math"></a>

#### Matemática

| Helper           | Descrição        | Exemplo                              |
| ---------------- | ---------------- | ------------------------------------ |
| `sum`            | Adição           | `{{sum a b}}`                        |
| `difference`     | Subtração        | `{{difference total discount}}`      |
| `multiplication` | Multiplicação    | `{{multiplication price quantity}}`  |
| `division`       | Divisão          | `{{division total count}}`           |
| `remainder`      | Resto (módulo)   | `{{remainder index 2}}`              |
| `abs`            | Valor absoluto   | `{{abs delta}}`                      |
| `ceil`           | Teto             | `{{ceil value}}`                     |
| `floor`          | Piso             | `{{floor value}}`                    |

`sum` recebe exatamente dois argumentos — soma um par de números e não totaliza
um array. Não existe helper `round`; use `{{sprintf "%.0f" value}}` para arredondar a
um número de casas decimais.

#### Arrays

| Helper     | Descrição                             | Exemplo                            |
| ---------- | ------------------------------------- | ---------------------------------- |
| `includes` | Se um array contém um valor           | `{{#if (includes tags "urgent")}}` |
| `empty`    | Se um array está vazio                | `{{#if (empty rows)}}`             |
| `count`    | Quantidade de itens de um array       | `{{count rows}}`                   |

`includes` testa pertinência em arrays. Retorna `false` para uma string, então não pode
ser usado para verificar uma substring.

<a id="formatting"></a>

#### Formatação

| Helper           | Descrição                    | Exemplo                          |
| ---------------- | ---------------------------- | -------------------------------- |
| `formatCurrency` | Formata um número como moeda | `{{formatCurrency revenue "R$"}}` |

Para a lista completa de helpers disponíveis, veja a [documentação do just-handlebars-helpers](https://github.com/leapfrogtechnology/just-handlebars-helpers).

<a id="tips"></a>

### Dicas

- Use raw blocks para escapar a sintaxe Handlebars se precisar exibir chaves duplas literalmente.
- Helpers de comparação como `eq` precisam estar em uma subexpressão quando usados com `#if`: `{{#if (eq myVal "foo")}}`.
- A saída HTML é sanitizada por padrão, conforme a configuração do Superset (`HTML_SANITIZATION`).
