<a id="mobile-experience"></a>

# Experiência em dispositivos móveis

O Superset traz uma experiência móvel opcional, apenas de consumo, para visualizar
dashboards em celulares e outras telas pequenas. Quando habilitada, telas com menos de
768px de largura recebem um layout feito para toque: os dashboards renderizam os gráficos
empilhados em largura total, a navegação se recolhe em uma gaveta e os filtros do
dashboard abrem em um painel deslizante.

A experiência móvel é **somente leitura por design**. Ela é voltada a quem consome
análises — pessoas conferindo um dashboard pelo celular —, e não a quem cria
dashboards. As superfícies de autoria (construtor de gráficos, SQL Lab, gestão de datasets
e telas administrativas) continuam exclusivas do desktop.

<a id="enabling-the-mobile-experience"></a>

## Habilitando a experiência móvel

A experiência móvel fica atrás da feature flag `MOBILE_CONSUMPTION_MODE`,
desligada por padrão. Habilite-a no seu `superset_config.py`:

```python
FEATURE_FLAGS = {
    "MOBILE_CONSUMPTION_MODE": True,
}
```

Com a flag desabilitada, o Superset renderiza igual em qualquer tamanho de tela,
e os celulares exibem o layout de desktop reduzido (o comportamento
anterior). A flag também controla se o Superset envia a meta tag de
viewport, necessária para que os navegadores móveis apliquem o layout responsivo
na largura nativa.

<a id="what-works-on-mobile"></a>

## O que funciona no celular

| Área | Comportamento no celular |
| --- | --- |
| **Dashboards** | Os gráficos são empilhados verticalmente em largura total, dimensionados para a tela. As barras de abas são fixas e deslizáveis. Os filtros nativos abrem em uma gaveta pelo ícone de filtro no cabeçalho. |
| **Lista de dashboards** | Visualização em cards de largura total; busca e filtros abrem em uma gaveta. |
| **Home** | Recentes (apenas dashboards) e cards de dashboards; seções exclusivas do desktop ficam ocultas. |
| **Navegação** | Um menu hambúrguer abre uma gaveta com links para dashboards, seleção de tema e idioma, e informações do usuário/logout. |

<p>
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_dashboard.jpg" alt="Dashboard no celular com gráficos empilhados em largura total" width="260" />
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_filter_drawer.jpg" alt="Gaveta de filtros do dashboard no celular" width="260" />
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_dashboard_list.jpg" alt="Lista de dashboards em cards no celular" width="260" />
</p>
<p>
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_home.jpg" alt="Página inicial do Superset no celular" width="260" />
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_nav_drawer.jpg" alt="Gaveta de navegação no celular" width="260" />
  <img src="https://superset.apache.org/img/screenshots/mobile/mobile_unsupported.jpg" alt="Tela exibida para views indisponíveis no celular" width="260" />
</p>

<a id="what-doesnt-work-on-mobile"></a>

## O que não funciona no celular

Tudo o que não está listado acima mostra uma tela amigável "This view isn't available on
mobile", com atalhos de volta para os dashboards e a página inicial. Isso
inclui:

- Construtor de gráficos (Explore) e links no nível do gráfico — os títulos dos gráficos nos
  dashboards são texto simples no celular, e os gráficos são filtrados
  do feed de Recentes da página inicial
- SQL Lab e histórico de consultas
- Criar ou editar dashboards, gráficos, datasets e bancos de dados
- Listagens que não sejam de dashboards (gráficos, datasets, consultas salvas etc.)
- Telas administrativas e de configurações

Os controles de edição também são removidos das telas que *são* suportadas:
o cabeçalho do dashboard oculta os controles de editar, publicar e favoritar, e
os menus de três pontos de dashboards/gráficos ficam reduzidos a ações de visualização.

Se um dispositivo cruzar o limite de 768px — por exemplo, ao girar um tablet
para paisagem ou redimensionar uma janela —, a experiência completa de desktop fica
disponível imediatamente.

<a id="notes-for-operators"></a>

## Notas para operadores

- A flag vale para toda a instalação; não há segmentação por papel ou por usuário.
- Permalinks de dashboards e links compartilhados a partir do desktop funcionam normalmente no
  celular, desde que apontem para dashboards.
- Dashboards incorporados não são afetados: o SDK de embedding controla seu próprio
  layout, e a meta tag de viewport só é interpretada pela página de
  nível superior.
- Dashboards carregados com o parâmetro de URL `standalone` (usado em embeds via iframe
  e telas tipo quiosque) sempre renderizam o layout de desktop, qualquer que seja
  a largura da viewport, já que o modo standalone não expõe o gatilho da gaveta
  de filtros móvel.
