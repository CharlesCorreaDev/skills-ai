# SEO — Otimização para Motores de Busca

> **Objetivo:** Guia prático para SEO técnico, on-page, off-page, conteúdo e métricas — aplicável a sites, documentações, landing pages e produtos digitais.

---

## 🎯 Pilares do SEO

| Pilar | Foco | Métricas-Chave |
|---|---|---|
| **Técnico** | Rastreabilidade, indexação, velocidade, Core Web Vitals | Crawl budget, index coverage, CLS/LCP/INP |
| **On-Page** | Conteúdo, semântica, UX, palavras-chave | Rankings, CTR, dwell time, bounce rate |
| **Conteúdo** | Autoridade tópica (E-E-A-T), cluster de tópicos | Organic traffic, conversions, topical authority |
| **Off-Page** | Backlinks, menções de marca, sinais sociais | Domain Authority, referring domains, brand searches |
| **Local/Vertical** | Google Business, schema.org, vertical search | Map pack rankings, rich snippets |

---

## 🔧 SEO Técnico — Checklist Obrigatório

### Rastreabilidade & Indexação
- [ ] **robots.txt** — Permite crawlers essenciais, bloqueia admin/privado
- [ ] **Sitemap XML** — Atualizado, < 50k URLs, submetido no GSC/Bing
- [ ] **Canonical tags** — Self-referencing em todas as páginas canônicas
- [ ] **Noindex/NoFollow** — Aplicado em páginas thin, duplicadas, staging
- [ ] **Hreflang** — Se multi-idioma/região (`x-default` obrigatório)
- [ ] **Redirects** — 301 para mudanças permanentes; evitar cadeias (>3)

### Core Web Vitals (CWV)
| Métrica | Bom | Precisa Melhorar | Ruim | Ferramenta |
|---|---|---|---|---|
| **LCP** (Largest Contentful Paint) | ≤ 2.5s | 2.5–4s | > 4s | PageSpeed, CrUX, Lighthouse |
| **INP** (Interaction to Next Paint) | ≤ 200ms | 200–500ms | > 500ms | PageSpeed, CrUX |
| **CLS** (Cumulative Layout Shift) | ≤ 0.1 | 0.1–0.25 | > 0.25 | PageSpeed, CrUX |

> **Meta:** 75% dos usuários no "Bom" (percentil 75)

### Performance — Otimizações Prioritárias
| Área | Ação | Impacto |
|---|---|---|
| **Imagens** | WebP/AVIF, `srcset`, `sizes`, lazy-loading, dimensões explícitas | Alto |
| **Fonts** | `font-display: swap`, preload critical, subset, WOFF2 | Alto |
| **CSS/JS** | Minify, critical CSS inline, defer non-critical, code splitting | Alto |
| **Third-party** | `async`/`defer`, `preconnect`, `dns-prefetch`, lazy-load | Médio |
| **Server** | HTTP/2/3, compression (Brotli/Gzip), cache headers, CDN | Alto |
| **Cache** | `Cache-Control: immutable` (assets), `stale-while-revalidate` (HTML) | Alto |

### Estrutura & Semântica
- [ ] **HTML5 Semântico** — `<header>`, `<main>`, `<article>`, `<section>`, `<nav>`, `<aside>`, `<footer>`
- [ ] **Heading Hierarchy** — Um `<h1>` por página, hierarquia lógica (h1→h2→h3)
- [ ] **Schema.org (JSON-LD)** — `Article`, `Product`, `FAQ`, `Breadcrumb`, `Organization`, `WebSite`
- [ ] **Open Graph / Twitter Cards** — `og:title`, `og:description`, `og:image`, `twitter:card`
- [ ] **Meta Tags** — `title` (50-60 chars), `description` (150-160 chars), únicas por página

---

## 📝 SEO On-Page & Conteúdo

### Palavras-chave & Intenção
| Tipo de Intenção | Exemplos | Formato de Conteúdo |
|---|---|---|
| **Informacional** | "como fazer X", "o que é Y" | Guia, tutorial, glossário, FAQ |
| **Navegacional** | "login github", "dashboard stripe" | Landing page, docs, app shell |
| **Transacional** | "comprar X", "preço Y" | Product page, pricing, checkout |
| **Comercial/Investigação** | "melhor X vs Y", "review Z" | Comparativo, review, case study |

### Estrutura de Cluster Tópico (Topic Clusters)
```
Pillar Page (Broad Keyword) → "Guia Completo de SEO Técnico"
    ├── Cluster 1: Core Web Vitals
    ├── Cluster 2: Schema.org
    ├── Cluster 3: Crawl/Index
    └── Cluster 4: Ferramentas
```
- **Internal Linking** — Pillar → Clusters (bidirecional), Clusters → Pillar
- **Anchor Text** — Descritivo, variado, sem over-optimization

### E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness)
| Sinal | Implementação |
|---|---|
| **Experience** | Autor com bio, foto, credenciais; conteúdo "eu testei/usei" |
| **Expertise** | Credenciais visíveis, citações de fontes primárias, dados originais |
| **Authoritativeness** | Backlinks de sites autoridade; menções em veículos respeitados |
| **Trustworthiness** | HTTPS, políticas claras (privacidade, cookies), contato fácil, reviews |

---

## 🔗 Off-Page & Authority

### Link Building Ético (White Hat)
| Tática | Descrição | Esforço | Risco |
|---|---|---|---|
| **Digital PR** | Dados originais, estudos, surveys → press release | Alto | Baixo |
| **Guest Posting** | Conteúdo de valor em sites autoridade do nicho | Médio | Baixo (se relevante) |
| **Broken Link Building** | Encontrar 404s em sites autoridade → sugerir seu conteúdo | Médio | Baixo |
| **Resource Pages** | Sugerir seu recurso em listas curadas | Baixo | Baixo |
| **Unlinked Mentions** | Monitorar menções sem link → solicitar link | Baixo | Baixo |
| **HARO/Help a Reporter** | Responder queries de jornalistas | Médio | Baixo |

### Sinais de Marca (Brand Signals)
- **Branded Search Volume** — Buscas diretas pelo nome da marca
- **Direct Traffic** — Usuários digitando URL diretamente
- **Social Signals** — Menções, shares, engajamento (indireto)
- **Knowledge Panel** — Presença no Google Knowledge Graph

---

## 🛠️ Ferramentas Essenciais

| Categoria | Ferramentas | Uso |
|---|---|---|
| **All-in-One** | Ahrefs, Semrush, Moz Pro, Similarweb | Keywords, backlinks, audit, rank tracking |
| **Google** | Search Console, Analytics, PageSpeed, Trends, Business Profile | Oficial, gratuito |
| **Técnico** | Screaming Frog, Sitebulb, Lumar, DeepCrawl | Crawl, audit técnico |
| **Conteúdo** | Clearscope, SurferSEO, MarketMuse, Frase | Otimização on-page, gaps |
| **Backlinks** | Ahrefs, Semrush, Majestic, BuzzStream, Pitchbox | Link building, outreach |
| **Rank Tracking** | Ahrefs, Semrush, AccuRanker, SERPWatcher | Posicionamento diário |
| **Core Web Vitals** | PageSpeed, CrUX Dashboard, Web Vitals Extension, Lighthouse | CWV monitoring |
| **Schema** | Schema.org Validator, Rich Results Test, JSON-LD Generator | Structured data |

---

## 📊 Métricas & KPIs

| KPI | Definição | Target Típico |
|---|---|---|
| **Organic Traffic** | Sessões vindas de busca orgânica | Crescimento MoM 5-10% |
| **Organic Conversions** | Leads/vendas de tráfego orgânico | Crescimento QoQ 10-20% |
| **Keyword Rankings** | Posição média keywords alvo | Top 3 para branded; Top 10 para money |
| **CTR Orgânico** | Cliques / Impressões (GSC) | > 3% (varia por posição) |
| **Index Coverage** | % páginas indexadas / submetidas | > 95% |
| **Core Web Vitals** | % usuários no "Bom" | > 75% (p75) |
| **Backlink Profile** | Referring Domains, DR/DA, toxic score | Crescimento RD mensal; toxic < 5% |
| **Topical Authority** | Tráfego por cluster tópico | Domínio do cluster alvo |

---

## 🛡️ SEO Defensivo & Riscos

| Risco | Prevenção | Monitoramento |
|---|---|---|
| **Algorithmic Updates** | Diversificar tráfego; não depender de um canal; E-E-A-T forte | Monitorar volatilidade (Semrush Sensor, MozCast) |
| **Manual Penalty** | White hat only; disavow tóxico; GSC manual actions | GSC Manual Actions semanal |
| **Negative SEO** | Disavow file atualizado; monitorar anchor text suspeito | Ahrefs/SEMrush alertas semanais |
| **Canonicalização Incorreta** | Auditoria trimestral de canonicals | Screaming Frog trimestral |
| **Duplicate Content** | Canonicals + noindex em faceted nav/paginação | Siteliner / Copyscape mensal |
| **Core Web Vitals Regression** | CI/CD performance budgets (Lighthouse CI) | Lighthouse CI em cada PR |

---

## 📚 Referências

- **Google Search Central** — developers.google.com/search
- **Google SEO Starter Guide** — developers.google.com/search/docs/fundamentals/seo-starter-guide
- **Core Web Vitals** — web.dev/vitals
- **Schema.org** — schema.org/docs
- **Web Vitals** — web.dev/vitals
- **Ahrefs Blog / Semrush Blog / Moz Blog** — Referências da indústria
- **TiagoPGR skills-ia** — SEO, Marketing skills