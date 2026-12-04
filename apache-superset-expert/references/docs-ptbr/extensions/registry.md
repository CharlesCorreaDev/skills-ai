<a id="community-extensions"></a>

# Extensões da comunidade

Esta página é um registro de extensões do Superset criadas pela comunidade. Essas extensões são desenvolvidas e mantidas por membros da comunidade e não são oficialmente suportadas nem verificadas pelo projeto Apache Superset. **Antes de instalar qualquer extensão da comunidade, os administradores são responsáveis por avaliar o código-fonte da extensão quanto a vulnerabilidades de segurança, impacto no desempenho, qualidade de UI/UX e compatibilidade com sua instalação do Superset.**

<a id="extensions"></a>

## Extensões

| Nome | Descrição | Autor | Prévia |
| --- | --- | --- | --- |
| [Extensions API Explorer](https://github.com/michael-s-molina/superset-extensions/tree/main/api-explorer) | Painel do SQL Lab que demonstra a API de extensões com um explorador interativo para testar comandos como getTabs, getCurrentTab e getDatabases. Útil para desenvolvedores de extensões entenderem e experimentarem as APIs disponíveis. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/api-explorer.png" target="_blank"><img src="https://superset.apache.org/img/extensions/api-explorer.png" alt="Extensions API Explorer" width="120" /></a> |
| [SQL Query Flow Visualizer](https://github.com/msyavuz/superset-sql-visualizer) | Painel do SQL Lab que transforma consultas SQL em diagramas de fluxo interativos, ajudando desenvolvedores e analistas a entender os caminhos de execução e as relações entre os dados. | Mehmet Salih Yavuz | <a href="https://superset.apache.org/img/extensions/sql-flow-visualizer.png" target="_blank"><img src="https://superset.apache.org/img/extensions/sql-flow-visualizer.png" alt="SQL Flow Visualizer" width="120" /></a> |
| [SQL Lab Export to Google Sheets](https://github.com/michael-s-molina/superset-extensions/tree/main/sqllab-gsheets) | Extensão que permite exportar os resultados de consultas do SQL Lab diretamente para o Google Sheets. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/gsheets-export.png" target="_blank"><img src="https://superset.apache.org/img/extensions/gsheets-export.png" alt="SQL Lab Export to Google Sheets" width="120" /></a> |
| [SQL Lab Export to Parquet](https://github.com/rusackas/superset-extensions/tree/main/sqllab_parquet) | Exporta resultados de consultas do SQL Lab diretamente para o formato Apache Parquet, com compressão Snappy. | Evan Rusackas | <a href="https://superset.apache.org/img/extensions/parquet-export.png" target="_blank"><img src="https://superset.apache.org/img/extensions/parquet-export.png" alt="SQL Lab Export to Parquet" width="120" /></a> |
| [SQL Lab Query Comparison](https://github.com/michael-s-molina/superset-extensions/tree/main/query-comparison) | Extensão do SQL Lab que permite comparar lado a lado resultados de consultas em abas diferentes, com visualização de diff no estilo GitHub mostrando linhas e colunas adicionadas/removidas. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/query-comparison.png" target="_blank"><img src="https://superset.apache.org/img/extensions/query-comparison.png" alt="Query Comparison" width="120" /></a> |
| [SQL Lab Result Stats](https://github.com/michael-s-molina/superset-extensions/tree/main/result-stats) | Extensão do SQL Lab que calcula automaticamente estatísticas dos resultados, com análise sensível ao tipo: métricas numéricas (mín., máx., média, mediana, desvio padrão), análise de strings (comprimento, contagem de vazios) e intervalos de datas. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/result-stats.png" target="_blank"><img src="https://superset.apache.org/img/extensions/result-stats.png" alt="Result Stats" width="120" /></a> |
| [Editor Snippets](https://github.com/michael-s-molina/superset-extensions/tree/main/editor-snippets) | Extensão do SQL Lab para gerenciar e inserir snippets de código reutilizáveis no editor, com persistência no servidor por usuário. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/editor-snippets.png" target="_blank"><img src="https://superset.apache.org/img/extensions/editor-snippets.png" alt="Editor Snippets" width="120" /></a> |
| [SQL Lab Query Estimator](https://github.com/michael-s-molina/superset-extensions/tree/main/query-estimator) | Painel do SQL Lab que analisa planos de execução para estimar o impacto em recursos, detectar problemas de desempenho como produtos cartesianos e operações de alto custo, e visualizar a árvore do plano. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/query-estimator.png" target="_blank"><img src="https://superset.apache.org/img/extensions/query-estimator.png" alt="Query Estimator" width="120" /></a> |
| [Editors Bundle](https://github.com/michael-s-molina/superset-extensions/tree/main/editors-bundle) | Extensão que demonstra como fornecer editores de código customizados para diferentes linguagens, registrando editores alternativos que substituem o editor Ace padrão do Superset. | Michael S. Molina | <a href="https://superset.apache.org/img/extensions/editors-bundle.png" target="_blank"><img src="https://superset.apache.org/img/extensions/editors-bundle.png" alt="Editors Bundle" width="120" /></a> |
| [mnemiq](https://github.com/agenticfabriq/mnemiq/tree/main/integrations/superset) | Painel de chat ao lado de cada dashboard que responde perguntas sobre os dados e cria ou altera os gráficos do dashboard após sua confirmação, com cada requisição feita em seu nome, sob suas próprias permissões e regras de linha. Requer um servidor mnemiq rodando. | Agentic Fabriq | <a href="https://superset.apache.org/img/extensions/mnemiq.png" target="_blank"><img src="https://superset.apache.org/img/extensions/mnemiq.png" alt="mnemiq" width="120" /></a> |

<a id="how-to-add-your-extension"></a>

## Como adicionar sua extensão

Para adicionar sua extensão a este registro, envie um pull request ao [repositório do Apache Superset](https://github.com/apache/superset) com as seguintes mudanças:

1. Adicione uma linha à tabela **Extensions** acima, neste formato:

```markdown
| [Your Extension](https://github.com/your-username/your-repo) | A brief description of your extension. | Your Name | <a href="/img/extensions/your-screenshot.png" target="_blank"><img src="/img/extensions/your-screenshot.png" alt="Your Extension" width="120" /></a> |
```

2. Adicione uma captura de tela em `docs/static/img/extensions/` (tamanho recomendado: 800x450px, PNG ou JPG)

3. Envie o PR com um título como "docs: Add [Extension Name] to community extensions registry"
