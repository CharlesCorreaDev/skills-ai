# Componentes — pendências (TODO)

Estes componentes foram encontrados, mas ainda não são suportados pela geração automática de documentação.
Fases futuras vão adicionar suporte a essas fontes.

## Resumo

- **Total ignorado:** 19 arquivos de story
- **Motivo:** a resolução de caminhos de import ainda não foi implementada

## Ignorados por origem


### Componentes da aplicação

9 componentes

- [ ] `superset-frontend/src/components/AlteredSliceTag/AlteredSliceTag.stories.tsx`
- [ ] `superset-frontend/src/components/Chart/DrillDetail/DrillDetailTableControls.stories.tsx`
- [ ] `superset-frontend/src/components/CopyToClipboard/CopyToClipboard.stories.tsx`
- [ ] `superset-frontend/src/components/ErrorMessage/ErrorAlert.stories.tsx`
- [ ] `superset-frontend/src/components/FacePile/FacePile.stories.tsx`
- [ ] `superset-frontend/src/components/FilterableTable/FilterableTable.stories.tsx`
- [ ] `superset-frontend/src/components/RowCountLabel/RowCountLabel.stories.tsx`
- [ ] `superset-frontend/src/components/Tag/Tag.stories.tsx`
- [ ] `superset-frontend/src/components/TagsList/TagsList.stories.tsx`

### Componentes de dashboard

2 componentes

- [ ] `superset-frontend/src/dashboard/components/AnchorLink/AnchorLink.stories.tsx`
- [ ] `superset-frontend/src/dashboard/components/nativeFilters/FilterBar/FilterControls/FilterDivider.stories.tsx`

### Componentes do Explore

4 componentes

- [ ] `superset-frontend/src/explore/components/ControlHeader.stories.tsx`
- [ ] `superset-frontend/src/explore/components/RunQueryButton/RunQueryButton.stories.tsx`
- [ ] `superset-frontend/src/explore/components/controls/BoundsControl.stories.tsx`
- [ ] `superset-frontend/src/explore/components/controls/SliderControl.stories.tsx`

### Componentes de funcionalidades

2 componentes

- [ ] `superset-frontend/src/features/datasets/AddDataset/DatasetPanel/DatasetPanel.stories.tsx`
- [ ] `superset-frontend/src/features/home/LanguagePicker.stories.tsx`

### Componentes de filtro

2 componentes

- [ ] `superset-frontend/src/filters/components/Range/RangeFilterPlugin.stories.tsx`
- [ ] `superset-frontend/src/filters/components/Select/SelectFilterPlugin.stories.tsx`

## Como adicionar suporte

1. Determine o caminho de import correto para a origem
2. Atualize o `generate-superset-components.mjs` para tratar a origem
3. Adicione a origem ao array `SUPPORTED_SOURCES`
4. Rode o gerador novamente

---

*Gerado automaticamente por generate-superset-components.mjs*
