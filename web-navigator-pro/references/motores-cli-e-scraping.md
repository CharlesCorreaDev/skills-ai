# ⚙️ Motores CLI e Scraping (Camadas 1 e 2)

> **Autor:** Charles Corrêa · **Versão:** `0.1.0-beta`

## Camada 1 — Leitura Leve & Conversão para Markdown

### 1.1 `fetch-markdown` / `cascade_runner.py` (Nativo Python Stdlib)
- Zero dependências externas. Converte HTML direto para Markdown limpo, descartando `<script>`, `<style>`, `<noscript>` e `<svg>`.
- Ideal como primeiro passo em qualquer URL:
```bash
python scripts/cascade_runner.py --url "https://docs.exemplo.com" --mode read --json
```

### 1.2 `r.jina.ai` (Leitor Markdown Remoto)
- Prefixando `https://r.jina.ai/<URL>` em domínios **públicos** (nunca em `localhost`/`127.0.0.1`/intranet privada com segredos).
- Se retornar `< 120` caracteres úteis ou exigir login, a cascata escala automaticamente para Firecrawl/Crawl4AI ou Camada 2.

### 1.3 Firecrawl (`firecrawl-cli` ou Docker Self-Hosted)
- Bom para SPAs públicas, mapas de URLs (`map`) e raspagem limpa em Markdown/JSON estruturado:
```bash
firecrawl scrape "https://exemplo.com/guia" --format markdown
```

### 1.4 Crawl4AI (Python `crawl4ai`)
- Excelente para extração semântica em lote e Markdown pronto para RAG/skills:
```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        res = await crawler.arun(url="https://exemplo.com")
        print(res.markdown)

asyncio.run(main())
```

---

## Camada 2 — CLIs Compactas de Browser

### 2.1 Vercel Agent Browser (`agent-browser`)
- Gera snapshots enxutos com referências curtas `@e1`, `@e2`, `@e3` em vez de despejar todo o HTML no contexto do modelo:
```bash
agent-browser open "https://exemplo.com/login"
agent-browser snapshot -i
agent-browser fill @e2 "usuario@exemplo.com"
agent-browser click @e4
```
- **Regra Gate 4:** antes do clique final de submissão/pagamento/exclusão, confirme os valores preenchidos com o usuário.

### 2.2 Microsoft Playwright CLI (`playwright-cli`)
- Suporta sessões persistentes e reutilização legítima de autenticação via `storageState` (sem precisar refazer login a cada execução):
```bash
playwright-cli open "https://app.exemplo.com"
# Para salvar/reutilizar sessão após login manual do usuário:
# playwright-cli state-save auth-state.json
# playwright-cli --state auth-state.json open "https://app.exemplo.com/dashboard"
```

### 2.3 `dev-browser`
- CLI rápida com persistência de páginas entre turnos para fluxos iterativos de inspeção e depuração local.
