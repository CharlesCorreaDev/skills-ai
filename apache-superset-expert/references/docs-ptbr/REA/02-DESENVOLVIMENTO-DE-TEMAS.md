# 02 — Engenharia Reversa do Sistema de Temas (Theming)

O Apache Superset possui um **motor de temas nativo** baseado nos **Design Tokens do Ant Design v5**, combinado com tokens exclusivos (`SupersetSpecificTokens`), algoritmos **Light / Dark / Compact / System**, administração via **UI e API REST** e override por **Dashboard**.

---

## 1. Localização no Código-Fonte

| Camada | Arquivos Principais | Papel |
| :--- | :--- | :--- |
| **Configuração Backend** | `superset/config.py` (L1382–1455) | `THEME_DEFAULT`, `THEME_DARK`, `ENABLE_UI_THEME_ADMINISTRATION`, `THEME_DEFAULT_MODE`, `THEME_FONTS_MAX_URLS`, `THEME_FONT_URL_ALLOWED_DOMAINS`. |
| **API Backend** | `superset/themes/api.py`, `types.py`, `schemas.py`, `utils.py` | CRUD REST `/api/v1/theme/`, validação estrutural e sanitização de URLs de fontes. |
| **SDK de Temas** | `superset-frontend/packages/superset-core/src/theme/types.ts`, `Theme.tsx`, `SupersetThemeProvider.tsx`, `GlobalStyles.tsx`, `exampleThemes.ts` | Tokens, algoritmos, provedor React e estilos globais. |
| **Controlador SPA** | `superset-frontend/src/theme/ThemeController.ts`, `ThemeProvider.tsx`, `utils/antdTokenNames.ts`, `utils/themeStructureValidation.ts` | Alternância em tempo real, persistência de preferência, temas de dashboard e validação no editor. |
| **CSS Templates** | `superset/css_templates/` | CSS customizado complementar por dashboard. |

---

## 2. Contrato de Dados (`SerializableThemeConfig`)

Definido em `superset/themes/types.py` e `superset-frontend/packages/superset-core/src/theme/types.ts`:

```typescript
export type ThemeAlgorithmOption =
  | 'default'
  | 'dark'
  | 'compact'
  | Array<'default' | 'dark' | 'compact'>;

export type SerializableThemeConfig = {
  token?: Record<string, any>;       // Seed/Map tokens Antd v5 + SupersetSpecificTokens
  components?: Record<string, any>;  // Overrides por componente (Menu, Button, Table, etc.)
  algorithm?: ThemeAlgorithmOption;  // Ex: 'dark' ou ['dark', 'compact']
  hashed?: boolean;
  inherit?: boolean;
  cssVar?: boolean | { key?: string; prefix?: string };
};
```

---

## 3. Categorias de Tokens Customizáveis

1. **System Colors (Ant Design Seed Tokens):** `colorPrimary`, `colorError`, `colorWarning`, `colorSuccess`, `colorInfo`, `colorBgBase`, `colorTextBase`, `fontFamily`, `borderRadius`.
2. **SupersetSpecificTokens:** Tokens semânticos próprios da aplicação (ex.: `labelPublishedColor`, `labelPublishedBg`, `labelDraftColor`, `labelDraftBg`, marca/logo, tipografia).
3. **Component-Level Overrides (`components`):** Customização granular de componentes Antd sem depender de seletores CSS frágeis.
4. **Fontes Externas (`fontUrls`):** Controladas por `THEME_FONTS_MAX_URLS = 15` e whitelist `THEME_FONT_URL_ALLOWED_DOMAINS` em `superset_config.py`.

---

## 4. Fluxo de Aplicação de Temas

```mermaid
flowchart LR
    A["superset_config.py\n(THEME_DEFAULT / THEME_DARK)"] --> D["ThemeController.ts"]
    B["UI Admin / API REST\n(/api/v1/theme/)"] --> D
    C["Dashboard Theme\n(Override por Dashboard)"] --> D
    D --> E["SupersetThemeProvider\n(Antd ConfigProvider + Emotion)"]
```

- **Via Código:** Configure `THEME_DEFAULT`, `THEME_DARK` e `THEME_DEFAULT_MODE` (`"default"`, `"dark"` ou `"system"`) em `superset_config.py`.
- **Via UI / REST API:** Com `ENABLE_UI_THEME_ADMINISTRATION = True`, administradores gerenciam e aplicam temas JSON em tempo real sem reiniciar o servidor.
- **Via Dashboard:** Cada dashboard pode definir um tema próprio (ideal para cenários *white-label* multi-cliente).
