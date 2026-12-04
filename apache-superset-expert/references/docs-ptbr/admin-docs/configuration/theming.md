<a id="theming-superset"></a>

# Temas no Superset (theming)

> **Nota:** `apache-superset>=6.0`

O Superset agora usa o **sistema de temas baseado em tokens do Ant Design v5**.
Todos os tokens do Antd funcionam, além de alguns específicos do Superset para gráficos e para a moldura dos dashboards.

<a id="managing-themes-via-ui"></a>

## Gerenciando temas pela interface

O Superset inclui uma interface nativa de **gestão de temas**, acessível no menu administrativo em **Settings > Themes**.

<a id="creating-a-new-theme"></a>

### Criando um novo tema

1. Vá em **Settings > Themes** na interface do Superset
2. Clique em **+ Theme** para criar um novo tema
3. Use o [Ant Design Theme Editor](https://ant.design/theme-editor) para desenhar o tema:
   - Defina paleta, tipografia e overrides de componentes
   - Abra o modal `CONFIG` e copie a configuração JSON
4. Cole o JSON no campo de definição do tema no Superset
5. Dê um nome descritivo ao tema e salve

Você também pode acrescentar tokens específicos do Superset (documentados no objeto de tema padrão) antes de importar.

<a id="system-theme-administration"></a>

### Administração de temas do sistema

Quando `ENABLE_UI_THEME_ADMINISTRATION = True` está configurado, os administradores podem gerenciar temas de todo o sistema diretamente pela interface:

<a id="setting-system-themes"></a>

#### Definindo temas do sistema

- **Tema padrão do sistema**: clique no ícone de sol em qualquer tema para defini-lo como padrão de todo o sistema
- **Tema escuro do sistema**: clique no ícone de lua em qualquer tema para defini-lo como tema do modo escuro do sistema
- **Detecção automática do SO**: quando os temas padrão e escuro estão definidos, o Superset detecta e aplica automaticamente o tema adequado conforme a preferência do sistema operacional

<a id="managing-system-themes"></a>

#### Gerenciando temas do sistema

- Temas do sistema são indicados com selos especiais na lista de temas
- Só administradores com permissão de escrita podem alterar as configurações de temas do sistema
- Remover a designação de tema do sistema volta aos padrões do arquivo de configuração

<a id="applying-themes-to-dashboards"></a>

### Aplicando temas a dashboards

Depois de criados, os temas podem ser aplicados a dashboards individuais:

- Edite qualquer dashboard e selecione o tema customizado no dropdown de temas
- Cada dashboard pode ter seu próprio tema, permitindo estilos com a marca ou específicos do contexto

<a id="configuration-options"></a>

## Opções de configuração

<a id="python-configuration"></a>

### Configuração em Python

Configure o comportamento dos temas no `superset_config.py`:

```python
# Enable UI-based theme administration for admins
ENABLE_UI_THEME_ADMINISTRATION = True

# Optional: Set initial default themes via configuration
# These can be overridden via the UI when ENABLE_UI_THEME_ADMINISTRATION = True
THEME_DEFAULT = {
    "token": {
        "colorPrimary": "#2893B3",
        "colorSuccess": "#5ac189",
        # ... your theme JSON configuration
    }
}

# Optional: Dark theme configuration
THEME_DARK = {
    "algorithm": "dark",
    "token": {
        "colorPrimary": "#2893B3",
        # ... your dark theme overrides
    }
}

# To force a single theme on all users, set THEME_DARK = None
# When both themes are defined (via UI or config):
# - Users can manually switch between themes
# - OS preference detection is automatically enabled
```

<a id="default-theme-mode"></a>

### Modo de tema padrão

Por padrão, o Superset imita a preferência do SO/navegador do visitante (claro ou escuro) em
sessões sem preferência salva pelo usuário. Use `THEME_DEFAULT_MODE` para sobrescrever
esse ponto de partida em toda a instância para a aplicação padrão:

```python
# Default theme mode for sessions without a saved user preference.
# One of "default" (always light), "dark" (always dark), or "system" (mimic OS preference).
THEME_DEFAULT_MODE = "dark"
```

- `"system"` (o padrão) preserva o comportamento de seguir a preferência do SO/navegador,
  desde que haja um tema escuro configurado (`THEME_DARK` não é `None`). Se não houver tema
  escuro, o Superset sempre começa no modo claro, qualquer que seja essa configuração.
- `"default"` ou `"dark"` força esse modo inicial para visitantes de primeira vez; os usuários ainda podem trocar de tema manualmente depois, se `THEME_DEFAULT` e `THEME_DARK` estiverem disponíveis.
- A preferência salva pelo próprio usuário, depois que ele usa o seletor de tema, sempre tem precedência sobre `THEME_DEFAULT_MODE`.
- `THEME_DEFAULT_MODE` não tem efeito em dashboards incorporados: o SDK de embedding define o
  modo inicial pelo próprio parâmetro de URL `themeMode`, que tem precedência e recai
  no modo claro quando o parâmetro está ausente.

<a id="app-branding"></a>

### Marca da aplicação

O nome da aplicação exibido na barra de título do navegador e na navegação pode ser
definido pelo token de tema `brandAppName`:

```python
THEME_DEFAULT = {
    "token": {
        "brandAppName": "Acme Analytics",
        # ... other tokens
    }
}
```

Ou no editor JSON da interface de temas:

```json
{
  "token": {
    "brandAppName": "Acme Analytics"
  }
}
```

A chave de configuração Python `APP_NAME` continua funcionando, por compatibilidade.
`brandAppName` tem precedência quando os dois estão definidos e permite que temas diferentes tenham nomes de marca diferentes.
Os assuntos de e-mails e de notificações de alertas/relatórios são definidos por configurações do backend, como
`EMAIL_REPORTS_SUBJECT_PREFIX` e `APP_NAME`, e não por este token de tema.

Para ocultar toda a área da marca na barra de navegação (a imagem do logo e o
texto da marca), defina `HIDE_NAVBAR_LOGO` no `superset_config.py`:

```python
# Hide the entire brand area in the navbar, including the logo image and the
# brand text (brandAppName / APP_NAME). Defaults to False.
HIDE_NAVBAR_LOGO = True
```

`HIDE_NAVBAR_LOGO` é uma flag de configuração Python, e não um token de tema; então
não pode ser definida pela interface de temas nem por `THEME_DEFAULT`/`THEME_DARK`.

<a id="migration-from-configuration-to-ui"></a>

### Migração da configuração para a interface

Quando `ENABLE_UI_THEME_ADMINISTRATION = True`:

1. Temas do sistema definidos pela interface têm precedência sobre o arquivo de configuração
2. A interface mostra quais temas estão definidos como padrão do sistema
3. Os administradores podem trocar os temas do sistema sem reiniciar o Superset
4. Os temas do arquivo de configuração servem de fallback quando nenhum tema foi definido pela interface

<a id="theme-validation-and-fallback"></a>

### Validação de temas e fallback

O Superset valida o JSON do tema ao salvar, seja pela interface ou pela configuração. Se um tema tiver tokens inválidos ou estrutura não reconhecida, o Superset registra um aviso e recai no tema padrão nativo, em vez de aplicar uma configuração quebrada. Isso impede que um tema ruim torne a aplicação inutilizável.

A ordem de fallback é:

1. **Tema do sistema configurado pela interface** (maior prioridade, se `ENABLE_UI_THEME_ADMINISTRATION = True`)
2. **`THEME_DEFAULT` / `THEME_DARK`** do `superset_config.py`
3. **Tema padrão nativo do Superset** (sempre presente como rede de segurança)

Se você vir estilos inesperados após uma mudança de configuração, procure avisos de validação de tema nos logs do servidor do Superset.

<a id="copying-themes-between-systems"></a>

### Copiando temas entre sistemas

Para exportar um tema para usar em arquivos de configuração ou em outra instância:

1. Vá em **Settings > Themes** e clique no ícone de exportar do tema desejado
2. Extraia a configuração JSON do arquivo YAML exportado
3. Use esse JSON no seu `superset_config.py` ou importe-o em outra instância do Superset

<a id="theme-development-workflow"></a>

## Fluxo de desenvolvimento de temas

1. **Desenhar**: use o [Ant Design Theme Editor](https://ant.design/theme-editor) para iterar no design
2. **Testar**: crie temas na interface de temas do Superset para testar
3. **Aplicar**: atribua temas a dashboards específicos ou configure para toda a instância
4. **Iterar**: altere o JSON do tema diretamente na interface ou reimporte do editor de temas

<a id="custom-fonts"></a>

## Fontes customizadas

O Superset suporta fontes customizadas pela configuração do tema, permitindo usar fontes da marca ou personalizadas sem recompilar a aplicação.

<a id="default-fonts"></a>

### Fontes padrão

Por padrão, o Superset usa **Inter** para o texto da interface e **IBM Plex Mono** para código (editores SQL, campos JSON e outros contextos monoespaçados). As duas fontes vêm com a aplicação via pacotes `@fontsource` e funcionam offline, sem chamadas de rede externas.

> **Nota:** a IBM Plex Mono substituiu a Fira Code como fonte padrão de código no Superset 6.1. Se você tem um tema que define explicitamente `fontFamilyCode: "Fira Code, ..."`, talvez queira atualizá-lo.

<a id="configuring-custom-fonts"></a>

### Configurando fontes customizadas

Para usar fontes customizadas, adicione as URLs das fontes à configuração do tema com o token `fontUrls`:

```python
THEME_DEFAULT = {
    "token": {
        # Load fonts from external sources (e.g., Google Fonts, Adobe Fonts)
        "fontUrls": [
            "https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;600;700&display=swap",
            "https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap",
        ],
        # Reference the loaded fonts
        "fontFamily": "Roboto, -apple-system, BlinkMacSystemFont, sans-serif",
        "fontFamilyCode": "JetBrains Mono, Monaco, monospace",
        # ... other theme tokens
    }
}

# Update CSP to allow font sources
TALISMAN_CONFIG = {
    "content_security_policy": {
        "font-src": ["'self'", "https://fonts.googleapis.com", "https://fonts.gstatic.com"],
        "style-src": ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
    }
}
```

Ou no JSON do tema na interface:

```json
{
  "token": {
    "fontUrls": [
      "https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;600;700&display=swap"
    ],
    "fontFamily": "Roboto, -apple-system, BlinkMacSystemFont, sans-serif",
    "fontFamilyCode": "JetBrains Mono, Monaco, monospace"
  }
}
```

> **Nota:** as URLs de fontes são validadas contra uma lista de permissões configurável. Por padrão, fontes de `fonts.googleapis.com`, `fonts.gstatic.com` e `use.typekit.net` são permitidas. Configure `THEME_FONT_URL_ALLOWED_DOMAINS` para customizar os domínios permitidos.

<a id="font-sources"></a>

### Fontes das fontes

- **Google Fonts**: fontes gratuitas, hospedadas em CDN, com grande variedade
- **Adobe Fonts**: fontes premium (exige assinatura e kit ID)
- **Auto-hospedadas**: coloque os arquivos de fonte em `/static/assets/fonts/` e referencie via CSS

Este recurso funciona com a imagem Docker padrão — nenhuma build customizada é necessária!

<a id="results-grid-configuration-overrides"></a>

## Overrides de configuração da grade de resultados

O Superset expõe alguns tokens opcionais que customizam a aparência da
grade de resultados do SQL Lab. Esses tokens não têm efeito a menos que sejam definidos
explicitamente, já que, caso contrário, a grade usa seus padrões nativos.

```python
THEME_DEFAULT = {
    "token": {
        "colorPrimary": "#2893B3",
        # ... other Ant Design tokens

        # Results grid overrides
        "resultsGridRowHeight": 32,
        "resultsGridHeaderFontSize": 13,
        "resultsGridHeaderFontWeight": 600,
        "resultsGridBorderRadius": 4,
        "resultsGridNoStriping": True,
    }
}
```

| Token | Tipo | Descrição |
| --- | --- | --- |
| `resultsGridRowHeight` | `number` | Altura das linhas e do cabeçalho, em pixels. |
| `resultsGridHeaderFontSize` | `number` | Tamanho da fonte das células de cabeçalho, em pixels. |
| `resultsGridHeaderFontWeight` | `number` | Peso da fonte das células de cabeçalho. |
| `resultsGridBorderRadius` | `number` | Raio de borda aplicado à grade e ao seu contêiner, em pixels. |
| `resultsGridNoStriping` | `boolean` | Quando `true`, desativa o fundo alternado (zebrado) das linhas. |

Esses tokens também podem ser definidos pelo editor JSON da interface de temas,
junto com quaisquer outros tokens específicos do Superset.

<a id="login-page-customization"></a>

## Customização da página de login

O Superset permite uma identidade visual dinâmica, guiada pelo tema, na página de login, possibilitando que as organizações personalizem a tela de login com imagens de fundo e logos próprios no formulário.

<a id="customizing-the-login-page-via-theme-tokens-in-theme-json"></a>

### Customizando a página de login por tokens no JSON do tema

O Superset suporta os seguintes tokens de tema opcionais para customizar a aparência da página de login:

- `loginPageBackgroundImageUrl`: URL da imagem de fundo da página de login
- `loginFormBrandLogoUrl`: URL do logo exibido no formulário de login
- `loginPageBackgroundOverlayColor`: cor de sobreposição aplicada sobre a imagem de fundo para melhorar contraste e legibilidade
- `loginPageBackgroundBlur`: raio de desfoque CSS aplicado à imagem de fundo da página de login (ex.: `4px`, `0.25rem`, `1em`, `10vw`)

Se esses tokens forem omitidos, é usado o estilo padrão da página de login do Superset.

O token `loginPageBackgroundOverlayColor` aceita qualquer formato de cor CSS válido, incluindo:

- Hex (ex.: `#000000`)
- Hex com alfa (ex.: `#00000080`)
- RGB/RGBA (ex.: `rgba(0, 0, 0, 0.5)`)
- HSL/HSLA (ex.: `hsla(0, 0%, 0%, 0.5)`)
- Cores nomeadas (ex.: `black`)

Se `loginPageBackgroundImageUrl` for informado, mas `loginPageBackgroundOverlayColor` não, a sobreposição usa por padrão o token `colorBgMask` do tema, adaptando-se a temas claros e escuros. O valor padrão de `loginPageBackgroundBlur` é `0px` (sem desfoque na imagem de fundo).

Os tokens de customização da página de login podem ser definidos na configuração JSON do tema, seja no `superset_config.py`:

```python
# superset_config.py

THEME_DEFAULT = {
    "token": {
        "loginPageBackgroundImageUrl": "/static/assets/images/login-background.jpg",
        "loginFormBrandLogoUrl": "/static/assets/images/superset-logo-horiz.png",
        "loginPageBackgroundOverlayColor": "rgba(0, 0, 0, 0.6)",
        "loginPageBackgroundBlur": "3px"
        # ... other theme tokens
    }
}
```

Ou diretamente pela interface na página Themes.

```json
{
   "token": {
        "loginPageBackgroundImageUrl": "/static/assets/images/login-background.jpg",
        "loginFormBrandLogoUrl": "/static/assets/images/superset-logo-horiz.png",
        "loginPageBackgroundOverlayColor": "rgba(0, 0, 0, 0.6)",
        "loginPageBackgroundBlur": "3px"
    }
}
```

<a id="echarts-configuration-overrides"></a>

## Overrides de configuração do ECharts

> **Nota:** disponível desde o Superset 6.0

O Superset oferece controle fino sobre as visualizações ECharts por meio de overrides de configuração no nível do tema. Isso permite customizar a aparência e o comportamento de todos os gráficos baseados em ECharts sem alterar a configuração de cada gráfico.

<a id="global-echarts-overrides"></a>

### Overrides globais do ECharts

Aplique configurações a todas as visualizações ECharts com `echartsOptionsOverrides`:

```python
THEME_DEFAULT = {
    "token": {
        "colorPrimary": "#2893B3",
        # ... other Ant Design tokens
    },
    "echartsOptionsOverrides": {
        "grid": {
            "left": "10%",
            "right": "10%",
            "top": "15%",
            "bottom": "15%"
        },
        "tooltip": {
            "backgroundColor": "rgba(0, 0, 0, 0.8)",
            "borderColor": "#ccc",
            "textStyle": {
                "color": "#fff"
            }
        },
        "legend": {
            "textStyle": {
                "fontSize": 14,
                "fontWeight": "bold"
            }
        }
    }
}
```

<a id="chart-specific-overrides"></a>

### Overrides por tipo de gráfico

Atinja tipos de gráfico específicos com `echartsOptionsOverridesByChartType`:

```python
THEME_DEFAULT = {
    "token": {
        "colorPrimary": "#2893B3",
        # ... other tokens
    },
    "echartsOptionsOverridesByChartType": {
        "echarts_pie": {
            "legend": {
                "orient": "vertical",
                "right": 10,
                "top": "center"
            }
        },
        "echarts_timeseries": {
            "xAxis": {
                "axisLabel": {
                    "rotate": 45,
                    "fontSize": 12
                }
            },
            "dataZoom": [{
                "type": "slider",
                "show": True,
                "start": 0,
                "end": 100
            }]
        },
        "echarts_bubble": {
            "grid": {
                "left": "15%",
                "bottom": "20%"
            }
        }
    }
}
```

<a id="ui-configuration"></a>

### Configuração pela interface

Você também pode configurar overrides do ECharts pela interface de temas:

```json
{
  "token": {
    "colorPrimary": "#2893B3"
  },
  "echartsOptionsOverrides": {
    "grid": {
      "left": "10%",
      "right": "10%"
    },
    "tooltip": {
      "backgroundColor": "rgba(0, 0, 0, 0.8)"
    }
  },
  "echartsOptionsOverridesByChartType": {
    "echarts_pie": {
      "legend": {
        "orient": "vertical",
        "right": 10
      }
    }
  }
}
```

<a id="override-precedence"></a>

### Precedência dos overrides

O sistema aplica os overrides na seguinte ordem (o último vence):

1. **Tema base do ECharts** — estilo padrão do Superset
2. **Opções do plugin** — configurações específicas do gráfico
3. **Overrides globais** — `echartsOptionsOverrides`
4. **Overrides por tipo de gráfico** — `echartsOptionsOverridesByChartType[chartType]`

Isso garante que os overrides por tipo de gráfico prevaleçam sobre os globais.

<a id="common-chart-types"></a>

### Tipos de gráfico comuns

Tipos de gráfico disponíveis para `echartsOptionsOverridesByChartType`:

- `echarts_timeseries` — séries temporais/gráficos de linha
- `echarts_pie` — gráficos de pizza e rosca
- `echarts_bubble` — gráficos de bolhas/dispersão
- `echarts_funnel` — gráficos de funil
- `echarts_gauge` — gráficos de medidor
- `echarts_radar` — gráficos de radar
- `echarts_boxplot` — box plots
- `echarts_treemap` — treemaps
- `echarts_sunburst` — sunbursts
- `echarts_graph` — gráficos de rede/grafo
- `echarts_sankey` — diagramas de Sankey
- `echarts_heatmap` — mapas de calor
- `echarts_mixed_timeseries` — séries temporais mistas

<a id="array-property-overrides"></a>

### Overrides de propriedades em array

Propriedades em array (como paletas de cores) são totalmente suportadas nos overrides. Arrays são **substituídos inteiramente**, e não mesclados; então especifique o array completo:

```python
THEME_DEFAULT = {
    "token": { ... },
    "echartsOptionsOverrides": {
        # Replace the default color palette for all ECharts visualizations
        "color": ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]
    }
}
```

<a id="best-practices"></a>

### Boas práticas

1. **Comece com overrides globais** para um estilo consistente em todos os gráficos
2. **Use overrides por tipo de gráfico** para necessidades específicas de cada visualização
3. **Teste bem**, pois os overrides fazem mesclagem profunda de objetos, mas arrays são substituídos por completo — sempre especifique o array inteiro
4. **Documente seus overrides** para ajudar o time a entender o estilo customizado
5. **Considere o desempenho** — overrides complexos podem afetar a velocidade de renderização dos gráficos

<a id="example-corporate-branding"></a>

### Exemplo: identidade corporativa

```python
# Complete corporate theme with ECharts customization
THEME_DEFAULT = {
    "token": {
        "colorPrimary": "#1B4D3E",
        "fontFamily": "Corporate Sans, Arial, sans-serif"
    },
    "echartsOptionsOverrides": {
        "grid": {
            "left": "8%",
            "right": "8%",
            "top": "12%",
            "bottom": "12%"
        },
        "textStyle": {
            "fontFamily": "Corporate Sans, Arial, sans-serif"
        },
        "title": {
            "textStyle": {
                "color": "#1B4D3E",
                "fontSize": 18,
                "fontWeight": "bold"
            }
        }
    },
    "echartsOptionsOverridesByChartType": {
        "echarts_timeseries": {
            "xAxis": {
                "axisLabel": {
                    "color": "#666",
                    "fontSize": 11
                }
            }
        },
        "echarts_pie": {
            "legend": {
                "textStyle": {
                    "fontSize": 12
                },
                "itemGap": 20
            }
        }
    }
}
```

Este recurso oferece temas poderosos mantendo a flexibilidade das amplas opções de configuração do ECharts.

<a id="component-sizing--style-tokens"></a>

## Tokens de tamanho e estilo de componentes

> **Nota:** estes tokens chegaram depois da release 6.1 do Superset e só estão disponíveis no
> `master`; ainda não estão em nenhuma release com tag.

Além de cores e fontes, alguns tokens específicos do Superset permitem ajustar o
tamanho, o raio e o contorno de componentes individuais da interface. Todos esses
tokens são opcionais — se omitidos, os componentes usam os padrões existentes;
então aplicá-los não muda nada visualmente até você optar por eles.

<a id="button--dropdownbutton-sizing"></a>

### Tamanho de Button e DropdownButton

```python
THEME_DEFAULT = {
    "token": {
        # ... other tokens
        "buttonControlHeight": 32,     # default button height, in px
        "buttonControlHeightSM": 30,   # small/dropdown button height, in px
        "buttonControlHeightXS": 22,   # xsmall button height, in px
        "buttonPaddingInline": 18,     # horizontal padding, in px
        "buttonPaddingInlineSM": 10,   # horizontal padding for small buttons, in px
        "buttonFontSize": 14,
        "buttonBorderRadius": 4,
    }
}
```

`buttonControlHeight` e `buttonBorderRadius` também definem o tamanho do
botão de menu usado pelo `PageHeaderWithActions`, então um único par de tokens
mantém os botões de ícone do cabeçalho de página visualmente consistentes com os botões comuns.

Para overrides pontuais que não devem valer para todos os botões da aplicação, passe uma
prop `styleConfig` diretamente para `Button` ou `DropdownButton`, em vez de definir
um token de tema:

```tsx
<Button
  styleConfig={{
    controlHeight: 40,
    paddingInline: 20,
    fontSize: 16,
    fontWeight: 700,
    borderRadius: 8,
    ctaMinWidth: 120,
    ctaMinHeight: 40,
    iconGap: 8,
  }}
>
  Click me
</Button>

<DropdownButton
  styleConfig={{
    controlHeight: 32,
    fontSize: 14,
    fontWeight: 500,
    boxShadow: '0 2px 4px rgba(0,0,0,0.1)',
  }}
  menu={menuProps}
>
  Options
</DropdownButton>
```

Os valores de `styleConfig` têm precedência sobre os tokens de tema equivalentes, que, por
sua vez, têm precedência sobre os padrões nativos.

<a id="label-border-radius"></a>

### Raio de borda dos rótulos (Label)

```python
THEME_DEFAULT = {
    "token": {
        "labelBorderRadius": 4,  # defaults to 8px
    }
}
```

<a id="select-option-outline"></a>

### Contorno das opções do Select

Por padrão, passar o mouse ou navegar até uma opção em um dropdown `Select` desenha um
contorno de 2px em `colorPrimary`. Defina `selectOptionActiveOutline` como `False` para um
estilo de hover mais sutil, sem contorno:

```python
THEME_DEFAULT = {
    "token": {
        "selectOptionActiveOutline": False,
    }
}
```

<a id="dashboard-tile-appearance"></a>

### Aparência dos blocos do dashboard

Os blocos de gráficos em um dashboard (não os de texto/markdown) podem ser reestilizados pelos
tokens `dashboardTile*`. Todos recaem na aparência existente — fundo
`colorBgContainer`, borda `1px solid colorBorder` e uma
`box-shadow` bem fina enquanto o bloco esmaece (ex.: quando um filtro
o torna irrelevante):

```python
THEME_DEFAULT = {
    "token": {
        "dashboardTileBg": "#ffffff",
        "dashboardTileBorder": "1px solid #e0e0e0",
        "dashboardTileBorderRadius": 8,
        "dashboardTileBoxShadow": "0 1px 2px rgba(0, 0, 0, 0.08)",
    }
}
```

<a id="advanced-features"></a>

## Recursos avançados

- **Temas do sistema**: gerencie os temas padrão e escuro de todo o sistema pela interface ou pela configuração
- **Tema por dashboard**: cada dashboard pode ter identidade visual própria
- **Editor JSON**: edite configurações de tema diretamente na interface do Superset
- **Fontes customizadas**: carregue fontes externas por configuração, sem recompilar
- **Detecção do modo escuro do SO**: troca de tema automaticamente conforme a preferência do sistema
- **Importação/exportação de temas**: compartilhe temas entre instâncias via arquivos YAML
- **Customização da página de login**: personalize o visual da página de login por tokens de tema

<a id="api-access"></a>

## Acesso via API

Para gerenciar temas programaticamente, o Superset oferece endpoints REST:

- `GET /api/v1/theme/` — lista todos os temas
- `POST /api/v1/theme/` — cria um novo tema
- `PUT /api/v1/theme/{id}` — atualiza um tema
- `DELETE /api/v1/theme/{id}` — exclui um tema
- `PUT /api/v1/theme/{id}/set_system_default` — define como tema padrão do sistema (só admin)
- `PUT /api/v1/theme/{id}/set_system_dark` — define como tema escuro do sistema (só admin)
- `DELETE /api/v1/theme/unset_system_default` — remove a designação de padrão do sistema
- `DELETE /api/v1/theme/unset_system_dark` — remove a designação de escuro do sistema
- `GET /api/v1/theme/export/` — exporta temas como YAML
- `POST /api/v1/theme/import/` — importa temas de YAML

Esses endpoints exigem as permissões adequadas e estão sujeitos aos controles de RBAC.

**Recursos**

- [Vídeo: Live Demo — Theming Apache Superset](https://www.youtube.com/watch?v=XsZAsO9tC3o)
- [CSS and Theming](https://docs.preset.io/docs/css-and-theming) — técnicas adicionais de temas e customização com CSS
- [Blog: Customizing Apache Superset Dashboards with CSS](https://preset.io/blog/customizing-superset-dashboards-with-css/)
- [Blog: Customizing Dashboards with CSS — Tips and Tricks](https://preset.io/blog/customizing-apache-superset-dashboards-with-css-additional-tips-and-tricks/)
- [Blog: Customizing Chart Colors](https://preset.io/blog/customizing-chart-colors-with-superset-and-preset/)
