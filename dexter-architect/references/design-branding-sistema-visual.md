# Design & Branding — Sistema Visual, UI/UX, Design System

> **Objetivo:** Guia completo para design system, branding, UI/UX, acessibilidade e handoff design-dev.

---

## 🎨 Brand Identity — Sistema de Marca

### Brand Architecture
| Modelo | Descrição | Quando Usar |
|---|---|---|
| **Branded House** | Uma marca mãe forte, sub-marcas descritivas | Google, FedEx, Virgin |
| **House of Brands** | Marcas independentes, mãe invisível | P&G, Unilever, Nestlé |
| **Endorsed Brands** | Mãe visível endossa sub-marcas | Marriott (Courtyard by Marriott) |
| **Hybrid** | Combinação estratégica | Microsoft, Apple, Amazon |

### Brand Guidelines — Entregáveis Mínimos
| Entregável | Conteúdo Obrigatório |
|---|---|
| **Logo System** | Primário, secundário, icon/favicon, monochrome, clear space, minimum size, misuse examples |
| **Color Palette** | Primary (1-3), Secondary (2-5), Neutrals (grays 50-950), Semantic (success/warning/error), Accessibility (WCAG AA/AAA ratios) |
| **Typography** | Font families (heading/body/mono), scale (type scale), weights, line-height, letter-spacing, fallback fonts |
| **Iconography** | Style (outline/filled/duotone), grid (24px/16px), stroke weight, corner radius, states (default/hover/active/disabled) |
| **Imagery** | Photography style, illustration style, treatment (filters, overlays), icon vs photo rules |
| **Spacing & Layout** | Base unit (4px/8px), spacing scale, container widths, grid system, breakpoints |
| **Components** | Buttons, inputs, cards, modals, navigation, tables, feedback states |
| **Motion** | Easing curves, duration tokens, choreography principles, reduced motion |
| **Voice & Tone** | Principles, vocabulary, do/don't examples per channel (UI, marketing, support, error) |

---

## 🎨 Design System — Arquitetura & Componentes

### Atomic Design (Brad Frost)
| Nível | Descrição | Exemplos |
|---|---|---|
| **Atoms** | Elementos básicos indivisíveis | Button, Input, Icon, Avatar, Badge, Tooltip |
| **Molecules** | Combinação de átomos com função | Search Form, Card Header, Dropdown, Form Field Group |
| **Organisms** | Seções complexas, independentes | Header, Sidebar, Data Table, Form Wizard, Modal |
| **Templates** | Layout de página sem conteúdo real | Dashboard Layout, Auth Layout, Landing Template |
| **Pages** | Instâncias reais com conteúdo | Dashboard Page, Settings Page, Login Page |

### Tokens de Design (Design Tokens)
```json
{
  "color": {
    "primary": { "50": "#f0f9ff", "100": "#e0f2fe", "500": "#0ea5e9", "600": "#0284c7", "900": "#0c4a6e" },
    "neutral": { "50": "#fafafa", "100": "#f5f5f5", "500": "#737373", "900": "#171717" },
    "semantic": { "success": "{color.green.600}", "warning": "{color.amber.600}", "error": "{color.red.600}" }
  },
  "spacing": { "0": "0", "1": "0.25rem", "2": "0.5rem", "3": "0.75rem", "4": "1rem", "6": "1.5rem", "8": "2rem", "12": "3rem", "16": "4rem" },
  "typography": {
    "fontFamilies": { "sans": "Inter, system-ui, sans-serif", "mono": "JetBrains Mono, monospace" },
    "fontSizes": { "xs": "0.75rem", "sm": "0.875rem", "base": "1rem", "lg": "1.125rem", "xl": "1.25rem", "2xl": "1.5rem", "3xl": "1.875rem", "4xl": "2.25rem" },
    "fontWeights": { "normal": "400", "medium": "500", "semibold": "600", "bold": "700" },
    "lineHeights": { "tight": "1.25", "normal": "1.5", "relaxed": "1.75" }
  },
  "borderRadius": { "none": "0", "sm": "0.125rem", "md": "0.375rem", "lg": "0.5rem", "xl": "0.75rem", "full": "9999px" },
  "shadows": { "sm": "0 1px 2px 0 rgb(0 0 0 / 0.05)", "md": "0 4px 6px -1px rgb(0 0 0 / 0.1)", "lg": "0 10px 15px -3px rgb(0 0 0 / 0.1)" },
  "animation": { "fast": "150ms", "normal": "200ms", "slow": "300ms", "easing": { "easeOut": "cubic-bezier(0.4, 0, 0.2, 1)", "easeIn": "cubic-bezier(0.4, 0, 1, 1)" } }
}
```

### Estrutura de Pastas (Monorepo)
```
design-system/
├── packages/
│   ├── tokens/           # Design tokens (JSON, TS, CSS vars)
│   ├── core/             # Componentes base (atoms)
│   ├── components/       # Componentes compostos (molecules, organisms)
│   ├── patterns/         # Padrões compostos (forms, tables, navigation)
│   ├── templates/        # Page templates
│   ├── hooks/            # Custom hooks (useTheme, useMediaQuery)
│   ├── utils/            # Helpers (cn, format, a11y)
│   └── icons/            # Icon system (SVG, React components)
├── tools/
│   ├── token-transformer/    # Transform tokens to platforms (CSS, iOS, Android)
│   ├── build/                # Build pipeline (Vite, Rollup, tsup)
│   └── docs/                 # Storybook, documentation site
└── docs/
    ├── foundations/          # Colors, typography, spacing, motion
    ├── components/           # Component docs + playground
    ├── patterns/             # Composition patterns
    └── guides/               # Migration, theming, contributing
```

### Versionamento & Distribuição
| Estratégia | Descrição |
|---|---|
| **SemVer** | `MAJOR.MINOR.PATCH` — breaking/minor/patch |
| **Distribution** | npm packages (`@design-system/core`, `@design-system/react`, `@design-system/tokens`) |
| **Version Lock** | `peerDependencies` para React; `workspace:*` no monorepo |
| **Changelog** | Keep a Changelog por pacote |
| **Deprecation** | 2 majors de aviso; migration guide; codemods |

---

## ♿ Acessibilidade (WCAG 2.2 AA)

### Checklist Mínimo (WCAG 2.2 AA)
| Critério | Requisito | Teste |
|---|---|---|
| **1.1.1 Non-text Content** | Alt text em imagens; labels em inputs | Screen reader (NVDA/VoiceOver) |
| **1.3.1 Info & Relationships** | HTML semântico; heading hierarchy; labels | HTML validator + screen reader |
| **1.4.3 Contrast (Minimum)** | 4.5:1 (texto normal); 3:1 (large text/UI) | axe-core, Lighthouse, Stark |
| **1.4.11 Non-text Contrast** | 3:1 para UI components, gráficos | axe-core, Stark |
| **2.1.1 Keyboard** | Todos os elementos interativos acessíveis por teclado | Tab navigation test |
| **2.1.2 No Keyboard Trap** | Foco não prende em componente | Tab through all |
| **2.4.3 Focus Order** | Ordem lógica de foco | Tab sequence visual |
| **2.4.7 Focus Visible** | Focus indicator visível (3:1 vs adjacent) | Tab test visual |
| **2.5.3 Label in Name** | Accessible name inclui label visível | Screen reader |
| **3.2.1 On Focus** | Foco não dispara mudança de contexto | Navegação por teclado |
| **3.2.2 On Input** | Input não dispara mudança inesperada | Form interaction test |
| **4.1.2 Name, Role, Value** | ARIA roles, states, properties corretos | axe-core, accessibility tree |

### Tokens de Acessibilidade (Design Tokens a11y)
```json
{
  "a11y": {
    "focusRing": { "width": "2px", "offset": "2px", "color": "{color.primary.600}" },
    "focusRingOffset": { "color": "white" },
    "motionReduction": { "disableAnimations": true, "respectPrefersReducedMotion": true },
    "touchTarget": { "minSize": "44px", "spacing": "8px" },
    "colorBlindSafe": { "palette": "colorBrewerSafe" }
  }
}
```

---

## 🧭 UX & Product Design

### Design Process (Double Diamond)
```
DISCOVER          DEFINE          DEVELOP          DELIVER
    │                │                │                │
  Research       Synthesize       Ideate           Test & Iterate
  Interviews     Insights         Sketches         Usability Tests
  Analytics      Problem Stmt     Prototypes       Analytics
  Audit          HMW Questions    Design System    Metrics
  Competitors    Success Metrics  Design Reviews   Launch
```

### User Research — Métodos
| Método | Quando Usar | Output |
|---|---|---|
| **Entrevistas** | Descoberta, necessidades, dores | Quotes, insights, personas |
| **Usability Testing** | Validação de protótipo/produto | Task success, time, errors, quotes |
| **Surveys** | Quantitativo, satisfação (NPS, CSAT, CES) | Scores, segmentação |
| **Analytics** | Comportamento real, funis, drop-offs | Funis, drop-off points, segmentos |
| **Card Sorting** | Arquitetura de informação | IA, navegação, labeling |
| **Tree Testing** | Validação de IA | Task success, time, path |
| **A/B Testing** | Validação quantitativa de hipóteses | Lift, significância estatística |

### Design Handoff (Design → Dev)
| Artefato | Formato | Ferramenta |
|---|---|---|
| **Design Specs** | Figma (DevMode), Zeplin, Storybook | Figma DevMode |
| **Assets** | SVG (icons), WebP/AVIF (images), fonts (WOFF2) | Figma export |
| **Tokens** | JSON/TS/CSS vars (Style Dictionary) | Style Dictionary, Token Studio |
| **Component Specs** | Props, states, variants, a11y notes | Storybook, Figma |
| **Flows** | User flows, edge cases, empty/error states | FigJam, Miro, Whimsical |
| **Annotations** | Redlines, spacing, responsive breakpoints | Figma annotations |

---

## 🎯 UI Patterns — Componentes Essenciais

### Formulários (Forms)
| Padrão | Requisitos |
|---|---|
| **Label + Input** | Label associado (`for`/`id`); placeholder ≠ label |
| **Validação** | Inline, tempo real (on blur), mensagem clara + ícone |
| **Error State** | Cor + ícone + texto; `aria-invalid`, `aria-describedby` |
| **Success State** | Verde + check; feedback positivo |
| **Disabled/Readonly** | Visual distinct; `aria-disabled` / `readonly` |
| **Field Groups** | `fieldset` + `legend` para grupos relacionados |
| **Autocomplete** | `autocomplete` attributes (email, address, cc, etc.) |

### Tabelas de Dados (Data Tables)
| Feature | Requisito |
|---|---|
| **Sortable** | `aria-sort` nos headers; teclado (Enter/Space) |
| **Filterable** | Filtros acessíveis (select, input, date picker) |
| **Pagination** | `aria-label` nos botões; `aria-current` na página ativa |
| **Row Selection** | Checkbox no header (select all) + rows; `aria-selected` |
| **Expandable Rows** | `aria-expanded` no trigger; painel associado |
| **Responsive** | Horizontal scroll em mobile; colunas prioritárias |
| **Virtualization** | Para > 100 linhas (react-window, tanstack-virtual) |

### Navegação & Layout
| Componente | Requisitos A11y |
|---|---|
| **Header/Nav** | Skip link (`<a href="#main">Skip to content</a>`); `nav` + `aria-label`; mobile drawer com `aria-expanded` |
| **Breadcrumb** | `nav aria-label="Breadcrumb"`; `ol` + `li` + `aria-current="page"` |
| **Sidebar** | `aside` + `aria-label`; collapsible com `aria-expanded`; focus trap quando aberta |
| **Tabs** | `role="tablist"` + `role="tab"` + `aria-selected`; `tabpanel` + `aria-labelledby` |
| **Dropdown/Menu** | `role="menu"` + `role="menuitem"`; keyboard (Esc, Arrows, Home/End) |
| **Modal/Dialog** | `role="dialog"` + `aria-modal="true"` + `aria-labelledby`; focus trap; Esc fecha; overlay click fecha |
| **Toast/Alert** | `role="alert"` / `role="status"`; `aria-live="polite/assertive"`; auto-dismiss opcional |

---

## 🎨 Visual Design Principles

### Hierarquia Visual
| Princípio | Aplicação |
|---|---|
| **Contraste** | Tamanho, peso, cor, espaço — guiar o olhar |
| **Alinhamento** | Grid consistente (8px base); alinhamento óptico |
| **Proximidade** | Agrupar relacionado; espaço entre grupos |
| **Repetição** | Padrões consistentes (botões, cards, spacing) |
| **Espaço em Branco** | Respiração; agrupação; foco; não "preencher tudo" |

### Color System
| Categoria | Uso | Acessibilidade |
|---|---|---|
| **Primary** | Ações principais, links, brand | 4.5:1 vs background |
| **Secondary** | Ações secundárias, outlines | 3:1 vs background |
| **Neutral** | Texto, borders, backgrounds, dividers | 4.5:1 (text), 3:1 (UI) |
| **Semantic** | Success (verde), Warning (âmbar), Error (vermelho), Info (azul) | Não depender só da cor — ícone + texto |
| **Surface** | Backgrounds, cards, modals | Contraste com conteúdo |

### Dark Mode
- [ ] Tokens separados (`color.bg.primary`, `color.text.primary`)
- [ ] Imagens/ilustrações adaptadas (SVG `currentColor`, imagens com `filter`)
- [ ] Shadows ajustadas (mais sutis)
- [ ] `prefers-color-scheme` + toggle manual + persistência
- [ ] Transição suave (`transition: background-color 0.2s`)

---

## 📱 Responsive & Mobile-First

### Breakpoints Padrão
| Breakpoint | Valor | Target |
|---|---|---|
| **xs** | 320px | Mobile pequeno |
| **sm** | 640px | Mobile grande / Tablet portrait |
| **md** | 768px | Tablet landscape |
| **lg** | 1024px | Desktop pequeno |
| **xl** | 1280px | Desktop padrão |
| **2xl** | 1536px | Desktop grande |

### Mobile-First CSS
```css
/* Base = mobile */
.component { padding: var(--space-4); }

/* Tablet up */
@media (min-width: 640px) {
  .component { padding: var(--space-6); }
}

/* Desktop up */
@media (min-width: 1024px) {
  .component { padding: var(--space-8); }
}
```

### Touch Targets
- **Mínimo 44×44px** (iOS) / **48×48dp** (Android Material)
- **Espaçamento mínimo 8px** entre targets adjacentes
- **Área de toque** > elemento visual (padding invisível)

---

## 📚 Referências

- **WCAG 2.2** — w3.org/WAI/WCAG22/quickref
- **Material Design 3** — m3.material.io
- **Apple Human Interface Guidelines** — developer.apple.com/design/human-interface-guidelines
- **IBM Carbon Design System** — carbondesignsystem.com
- **Atlassian Design System** — atlassian.design
- **Tailwind CSS** — tailwindcss.com (utility-first, tokens)
- **Style Dictionary** — styledictionary.amazon.com (tokens multi-platform)
- **Storybook** — storybook.js.org (component docs)
- **Figma DevMode** — figma.com/dev-mode
- **TiagoPGR skills-ia** — Bootstrap-UX-UI-Plus, Design Skills