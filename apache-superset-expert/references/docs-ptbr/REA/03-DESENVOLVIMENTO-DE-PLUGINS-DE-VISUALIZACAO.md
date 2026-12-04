# 03 — Engenharia Reversa de Plugins de Visualização (Chart Plugins)

O sistema de gráficos do Apache Superset é 100% modular. Todos os gráficos embutidos (ECharts, Deck.gl, AG Grid Table, Pivot Table, Word Cloud, Handlebars, etc.) são implementados como **Chart Plugins** em `superset-frontend/plugins/` usando a mesma API pública que desenvolvedores externos utilizam.

---

## 1. Plugins Oficiais no Repositório (`superset-frontend/plugins/`)

- `plugin-chart-echarts` (maioria dos gráficos modernos: barras, linhas, pizza, funil, gauge, treemap, sankey, radar, sunburst, etc.)
- `plugin-chart-ag-grid-table`, `plugin-chart-table`, `plugin-chart-pivot-table`
- `plugin-chart-handlebars` (templates HTML/Handlebars customizados sobre dados!)
- `preset-chart-deckgl`, `plugin-chart-cartodiagram`, `plugin-chart-point-cluster-map`, `plugin-chart-country-map`, `plugin-chart-world-map`
- `plugin-chart-calendar`, `plugin-chart-chord`, `plugin-chart-horizon`, `plugin-chart-paired-t-test`, `plugin-chart-parallel-coordinates`, `plugin-chart-partition`, `plugin-chart-word-cloud`

---

## 2. Anatomia de um `ChartPlugin`

Definido em `superset-frontend/packages/superset-ui-core/src/chart/models/ChartPlugin.ts`:

```typescript
export default class MeuChartPlugin extends ChartPlugin {
  constructor() {
    super({
      metadata: new ChartMetadata({
        name: t('Meu Gráfico'),
        description: t('Descrição do plugin'),
        thumbnail,
        tags: [t('Custom')],
        behaviors: [Behavior.InteractiveChart],
      }),
      buildQuery,       // ou loadBuildQuery: () => import('./buildQuery')
      transformProps,   // ou loadTransformProps: () => import('./transformProps')
      loadChart: () => import('./MeuGrafico'), // Lazy-loading obrigatório para performance
      controlPanel,     // Configuração do painel lateral do Explore
    });
  }
}
```

### Os 5 Pilares e Singletons de Registro

Ao chamar `plugin.configure({ key: 'meu_grafico' }).register()`, o `ChartPlugin` registra suas peças em 5 singletons de `@superset-ui/core`:

1. **`ChartMetadataRegistry`**: Metadados de exibição na galeria de gráficos (`name`, `thumbnail`, `category`, `behaviors`).
2. **`ChartControlPanelRegistry`**: Seções e controles do painel lateral do **Explore** (usa `@superset-ui/chart-controls`).
3. **`ChartBuildQueryRegistry`**: Função `buildQuery(formData)` que traduz os controles do Explore em um objeto `QueryContext` enviado para `POST /api/v1/chart/data`.
4. **`ChartTransformPropsRegistry`**: Função `transformProps(chartProps)` que converte `formData` + `queriesData` + `width/height` + `theme` em props limpas para o componente React.
5. **`ChartComponentRegistry`**: O componente React responsável pela renderização (ECharts, D3, Canvas, SVG, React puro, etc.).

---

## 3. Pipeline de Dados de um Chart Plugin

```mermaid
flowchart LR
    Explore["Painel Explore\n(controlPanel -> formData)"] --> BQ["buildQuery(formData)"]
    BQ --> API["POST /api/v1/chart/data\n(Backend SQLAlchemy)"]
    API --> TP["transformProps(chartProps)"]
    TP --> Comp["Componente React\n(loadChart)"]
```

---

## 4. Como Criar e Registrar um Novo Plugin

1. **Scaffolding oficial:** Use o gerador Yeoman em `superset-frontend/packages/generator-superset` (`yo @superset-ui/superset`).
2. **Registro na SPA:** Importe e adicione o plugin no array de plugins de `superset-frontend/src/visualizations/presets/MainPreset.ts`:
   ```typescript
   new MeuChartPlugin().configure({ key: 'meu_grafico' })
   ```
3. **Alternativa sem build completo (Prototipação):** O `plugin-chart-handlebars` permite criar visualizações HTML/CSS customizadas diretamente pela UI usando dados de qualquer dataset.
4. **Alternativa moderna (Extensões):** Empacotar visualizações e contribuições de UI via o novo **Sistema de Extensões** (ver documento `04`).
