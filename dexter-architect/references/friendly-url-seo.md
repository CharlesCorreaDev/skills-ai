# Friendly URL (SEO-Friendly URL / URL Amigável) — Guia Completo

> **Objetivo:** Guia definitivo para criação, implementação e configuração de URLs amigáveis (SEO-friendly) em múltiplas linguagens, servidores web e frameworks.

---

## 🎯 O que são URLs Amigáveis?

**URLs Amigáveis** (SEO-Friendly URLs / Clean URLs) são endereços web legíveis por humanos e máquinas, que descrevem o conteúdo da página de forma clara, sem parâmetros técnicos, IDs numéricos ou caracteres especiais desnecessários.

### ❌ URL NÃO Amigável
```
https://example.com/produto.php?id=12345&cat=3&pag=2&ord=desc
https://example.com/index.php?controller=produto&action=detalhe&id=12345
https://example.com/blog/post.php?year=2024&month=12&slug=como-fazer-seo
```

### ✅ URL Amigável
```
https://example.com/produtos/notebook-gamer-rtx-4080
https://example.com/categoria/notebooks/notebook-gamer-rtx-4080
https://example.com/blog/como-fazer-seo-tecnico-completo
```

---

## 🎯 Benefícios SEO & UX

| Benefício | Descrição |
|---|---|
| **CTR Orgânico** | URLs descritivas aumentam taxa de cliques nos SERPs |
| **Compartilhamento** | URLs legíveis são mais compartilhadas em redes sociais |
| **Memorabilidade** | Usuários lembram e digitam URLs intuitivas |
| **Semântica** | Search engines entendem hierarquia e relevância |
| **Link Building** | Anchor texts naturais quando URLs são compartilhadas |
| **Crawl Efficiency** | Estrutura clara facilita rastreamento e indexação |
| **Trust** | URLs limpas transmitem profissionalismo e confiança |

---

## 📐 Boas Princípios de Design

### Estrutura Ideal
```
https://dominio.com/{categoria}/{subcategoria}/{slug-kebab-case}
```

### Regras de Ouro
| Regra | Correto | Incorreto |
|---|---|---|
| **Minúsculas** | `/produtos/notebook-gamer` | `/Produtos/Notebook-Gamer` |
| **Separador** | Hífen (`-`) | Underscore (`_`) ou espaços |
| **Palavras-chave** | Incluir keyword principal | IDs, códigos, parâmetros técnicos |
| **Hierarquia** | `/categoria/subcategoria/produto` | Plano sem estrutura |
| **Curto & Descritivo** | `/blog/como-fazer-seo` | `/blog/post/12345/como-fazer-seo-tecnico-completo-guia` |
| **Sem stopwords excessivas** | `/como-fazer-seo` | `/como-que-faz-para-fazer-seo` |
| **UTF-8 / ASCII** | `/cafe-com-leite` | `/café-com-leite` (encoded) |
| **Trailing slash** | Consistente (escolha um) | Misturar com/sem |

### Comprimento Recomendado
| Tipo | Máximo Recomendado |
|---|---|
| **URL Total** | < 100 caracteres (ideal < 75) |
| **Slug** | < 60 caracteres |
| **Segmentos** | Máx 4-5 níveis de profundidade |

---

## 🔧 Implementação por Linguagem

### 🐘 PHP

#### 1. Função Slug Generator
```php
<?php
function generateSlug(string $string, int $maxLength = 60): string {
    // Normalizar UTF-8
    $string = Normalizer::normalize($string, Normalizer::FORM_KD);
    
    // Remover acentos
    $string = preg_replace('/[\p{Mn}]/u', '', $string);
    
    // Lowercase
    $string = mb_strtolower($string, 'UTF-8');
    
    // Remover caracteres não alfanuméricos (exceto hífen)
    $string = preg_replace('/[^a-z0-9\-]/', '-', $string);
    
    // Colapsar múltiplos hífens
    $string = preg_replace('/-+/', '-', $string);
    
    // Trim hífens nas pontas
    $string = trim($string, '-');
    
    // Truncar
    if (mb_strlen($string) > $maxLength) {
        $string = mb_substr($string, 0, $maxLength);
        $string = rtrim($string, '-');
    }
    
    return $string ?: 'sem-titulo';
}

// Uso
$slug = generateSlug('Como Fazer SEO Técnico Completo!'); 
// Resultado: como-fazer-seo-tecnico-completo
```

#### 2. Roteamento (Slim / Laravel / Symfony / Native)

**Slim 4:**
```php
<?php
$app->get('/produtos/{categoria}/{slug}', function ($request, $response, $args) {
    $categoria = $args['categoria'];
    $slug = $args['slug'];
    
    $produto = $this->get('db')->fetchOne(
        "SELECT * FROM produtos WHERE categoria_slug = ? AND slug = ?",
        [$categoria, $slug]
    );
    
    if (!$produto) {
        return $response->withStatus(404);
    }
    
    return $response->withJson($produto);
})->setName('produto.detalhe');
```

**Native PHP (htaccess + router simples):**
```php
<?php
// router.php
$uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
$uri = rtrim($uri, '/');

$routes = [
    '^/produtos/([a-z0-9-]+)/([a-z0-9-]+)$' => 'produto_detalhe.php',
    '^/categoria/([a-z0-9-]+)$' => 'categoria.php',
    '^/blog/([a-z0-9-]+)$' => 'blog_post.php',
];

foreach ($routes as $pattern => $handler) {
    if (preg_match($pattern, $uri, $matches)) {
        array_shift($matches);
        $_GET['params'] = $matches;
        require __DIR__ . "/$handler";
        exit;
    }
}

http_response_code(404);
require '404.php';
```

#### 3. .htaccess (Apache)
```apache
RewriteEngine On

# Remover www
RewriteCond %{HTTP_HOST} ^www\.(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [R=301,L]

# HTTPS
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [R=301,L]

# Remover .php
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}\.php -f
RewriteRule ^(.*)$ $1.php [L]

# Friendly URLs - Produtos
RewriteRule ^produtos/([a-z0-9-]+)/([a-z0-9-]+)/?$ produto.php?categoria=$1&slug=$2 [L,QSA]

# Categorias
RewriteRule ^categoria/([a-z0-9-]+)/?$ categoria.php?slug=$1 [L,QSA]

# Blog
RewriteRule ^blog/([a-z0-9-]+)/?$ blog.php?slug=$1 [L,QSA]

# Fallback para SPA / 404
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule . index.php [L]
```

---

### 🐍 Python

#### 1. Slug Generator
```python
import re
import unicodedata
from typing import Optional

def generate_slug(text: str, max_length: int = 60) -> str:
    """Gera slug SEO-friendly a partir de string."""
    # Normalizar Unicode (NFKD separa acentos)
    text = unicodedata.normalize('NFKD', text)
    
    # Remover acentos (categoria Mn = Mark, Nonspacing)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    
    # Lowercase
    text = text.lower()
    
    # Substituir não-alfanuméricos por hífen
    text = re.sub(r'[^a-z0-9]+', '-', text)
    
    # Colapsar hífens múltiplos
    text = re.sub(r'-+', '-', text)
    
    # Trim hífens
    text = text.strip('-')
    
    # Truncar
    if len(text) > max_length:
        text = text[:max_length].rstrip('-')
    
    return text or 'sem-titulo'

# Uso
slug = generate_slug('Como Fazer SEO Técnico Completo!')
# 'como-fazer-seo-tecnico-completo'
```

#### 2. FastAPI / Starlette
```python
from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

class Produto(BaseModel):
    id: int
    nome: str
    slug: str
    categoria: str
    preco: float

@app.get("/produtos/{categoria_slug}/{produto_slug}")
async def get_produto(
    categoria_slug: str = Path(..., regex=r"^[a-z0-9-]+$"),
    produto_slug: str = Path(..., regex=r"^[a-z0-9-]+$")
):
    produto = await db.fetchone(
        "SELECT * FROM produtos WHERE categoria_slug = $1 AND slug = $2",
        categoria_slug, produto_slug
    )
    if not produto:
        raise HTTPException(404, "Produto não encontrado")
    return produto

@app.get("/categoria/{slug}")
async def get_categoria(slug: str = Path(..., regex=r"^[a-z0-9-]+$")):
    ...

@app.get("/blog/{slug}")
async def get_blog_post(slug: str = Path(..., regex=r"^[a-z0-9-]+$")):
    ...
```

#### 3. Django
```python
# urls.py
from django.urls import path, re_path
from . import views

urlpatterns = [
    path('produtos/<slug:categoria_slug>/<slug:produto_slug>/', 
         views.produto_detalhe, name='produto_detalhe'),
    path('categoria/<slug:slug>/', views.categoria, name='categoria'),
    path('blog/<slug:slug>/', views.blog_post, name='blog_post'),
]

# models.py
class Produto(models.Model):
    nome = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    categoria = models.ForeignKey('Categoria', on_delete=models.CASCADE)
    
    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['categoria', 'slug'], name='unique_produto_categoria')
        ]
```

---

### 🐹 Go

```go
package main

import (
    "regexp"
    "strings"
    "unicode"
    "golang.org/x/text/transform"
    "golang.org/x/text/unicode/norm"
)

var slugRegex = regexp.MustCompile(`[^a-z0-9]+`)

func GenerateSlug(text string, maxLength int) string {
    // Normalize Unicode (NFKD)
    t := transform.Chain(norm.NFD, transform.RemoveFunc(isMn), norm.NFC)
    text, _, _ := transform.String(t, text)
    
    // Lowercase
    text = strings.ToLower(text)
    
    // Replace non-alphanumeric with hyphen
    text = slugRegex.ReplaceAllString(text, "-")
    
    // Collapse multiple hyphens
    text = regexp.MustCompile(`-+`).ReplaceAllString(text, "-")
    
    // Trim hyphens
    text = strings.Trim(text, "-")
    
    // Truncate
    if len(text) > maxLength {
        text = text[:maxLength]
        text = strings.TrimRight(text, "-")
    }
    
    if text == "" {
        return "sem-titulo"
    }
    return text
}

func isMn(r rune) bool {
    return unicode.Is(unicode.Mn, r) // Mark, nonspacing
}

// Gin Router
func SetupRoutes(r *gin.Engine) {
    r.GET("/produtos/:categoria_slug/:produto_slug", handlers.ProdutoDetalhe)
    r.GET("/categoria/:slug", handlers.CategoriaDetalhe)
    r.GET("/blog/:slug", handlers.BlogPost)
}

// Handler
func ProdutoDetalhe(c *gin.Context) {
    categoriaSlug := c.Param("categoria_slug")
    produtoSlug := c.Param("produto_slug")
    
    // Validar formato
    if !regexp.MustCompile(`^[a-z0-9-]+$`).MatchString(categoriaSlug) ||
       !regexp.MustCompile(`^[a-z0-9-]+$`).MatchString(produtoSlug) {
        c.AbortWithStatus(404)
        return
    }
    
    // Buscar no banco
    produto, err := repo.GetBySlugs(categoriaSlug, produtoSlug)
    if err != nil {
        c.AbortWithStatus(404)
        return
    }
    c.JSON(200, produto)
}
```

---

### 🦀 Rust

```rust
use slug::slugify; // crate: slug

fn generate_slug(text: &str, max_length: usize) -> String {
    let mut slug = slugify(text);
    if slug.len() > max_length {
        slug.truncate(max_length);
        slug = slug.trim_end_matches('-').to_string();
    }
    if slug.is_empty() { "sem-titulo".to_string() } else { slug }
}

// Axum Router
use axum::{
    routing::get,
    Router,
    extract::Path,
};

async fn produto_detalhe(
    Path((categoria_slug, produto_slug)): Path<(String, String)>,
) -> impl IntoResponse {
    // Validar formato
    if !regex::Regex::new(r"^[a-z0-9-]+$").unwrap().is_match(&categoria_slug) ||
       !regex::Regex::new(r"^[a-z0-9-]+$").unwrap().is_match(&produto_slug) {
        return (StatusCode::NOT_FOUND, "Not found").into_response();
    }
    
    // ... buscar no banco
    Json(produto).into_response()
}

let app = Router::new()
    .route("/produtos/:categoria_slug/:produto_slug", get(produto_detalhe))
    .route("/categoria/:slug", get(categoria_detalhe))
    .route("/blog/:slug", get(blog_post));
```

---

### 🔷 C# (ASP.NET Core)

```csharp
// Models
public class Produto
{
    public int Id { get; set; }
    public string Nome { get; set; }
    public string Slug { get; set; }
    public string CategoriaSlug { get; set; }
    public decimal Preco { get; set; }
}

// Slug Helper
public static class SlugHelper
{
    public static string Generate(string text, int maxLength = 60)
    {
        if (string.IsNullOrWhiteSpace(text)) return "sem-titulo";
        
        // Normalize
        var normalized = text.Normalize(NormalizationForm.FormKD);
        var sb = new StringBuilder();
        
        foreach (char c in normalized)
        {
            if (CharUnicodeInfo.GetUnicodeCategory(c) != UnicodeCategory.NonSpacingMark)
                sb.Append(c);
        }
        
        var text = sb.ToString().Normalize(NormalizationForm.FormC).ToLowerInvariant();
        
        // Replace non-alphanumeric with hyphen
        text = Regex.Replace(text, @"[^a-z0-9]+", "-");
        text = Regex.Replace(text, @"-+", "-");
        text = text.Trim('-');
        
        if (text.Length > 60)
            text = text.Substring(0, 60).TrimEnd('-');
        
        return string.IsNullOrEmpty(text) ? "sem-titulo" : text;
    }
}

// Controller
[ApiController]
[Route("api/[controller]")]
public class ProdutosController : ControllerBase
{
    [HttpGet("{categoriaSlug}/{produtoSlug}")]
    public async Task<ActionResult<Produto>> GetProduto(
        [FromRoute] string categoriaSlug, 
        [FromRoute] string produtoSlug)
    {
        if (!Regex.IsMatch(categoriaSlug, @"^[a-z0-9-]+$") ||
            !Regex.IsMatch(produtoSlug, @"^[a-z0-9-]+$"))
            return NotFound();
        
        var produto = await _repo.GetBySlugsAsync(categoriaSlug, produtoSlug);
        if (produto == null) return NotFound();
        
        return Ok(produto);
    }
}

// Startup.cs
app.MapControllerRoute(
    name: "produto",
    pattern: "produtos/{categoriaSlug}/{produtoSlug}",
    defaults: new { controller = "Produtos", action = "GetProduto" }
);

app.MapControllerRoute(
    name: "categoria",
    pattern: "categoria/{slug}",
    defaults: new { controller = "Categorias", action = "Get" }
);
```

---

### 🟨 Node.js / JavaScript

#### 1. Slug Generator (Native / Utils)
```javascript
// utils/slug.js
function generateSlug(text, maxLength = 60) {
    if (!text) return 'sem-titulo';
    
    return text
        .normalize('NFKD')                    // Separar acentos
        .replace(/[\u0300-\u036f]/g, '')      // Remover diacríticos
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')          // Não alfanumérico → hífen
        .replace(/-+/g, '-')                  // Colapsar hífens
        .replace(/^-|-$/g, '')                // Trim hífens
        .substring(0, maxLength)              // Truncar
        .replace(/-+$/, '') || 'sem-titulo';  // Trim final
}

// Express Routes
app.get('/produtos/:categoriaSlug/:produtoSlug', async (req, res) => {
    const { categoriaSlug, produtoSlug } = req.params;
    
    // Validar formato
    if (!/^[a-z0-9-]+$/.test(categoriaSlug) || 
        !/^[a-z0-9-]+$/.test(produtoSlug)) {
        return res.status(404).send('Não encontrado');
    }
    
    const produto = await db.produtos.findOne({
        categoriaSlug: req.params.categoriaSlug,
        slug: req.params.produtoSlug
    });
    
    if (!produto) return res.status(404).send('Não encontrado');
    res.json(produto);
});

// Express Router com validação regex
const router = express.Router();
router.get('/produtos/:categoriaSlug([a-z0-9-]+)/:produtoSlug([a-z0-9-]+)', controller.getProduto);
router.get('/categoria/:slug([a-z0-9-]+)', controller.getCategoria);
router.get('/blog/:slug([a-z0-9-]+)', controller.getBlogPost);
```

#### 2. Next.js (App Router)
```tsx
// app/produtos/[categoriaSlug]/[produtoSlug]/page.tsx
import { notFound } from 'next/navigation';

export async function generateStaticParams() {
    const produtos = await db.produtos.findMany();
    return produtos.map(p => ({
        categoriaSlug: p.categoriaSlug,
        produtoSlug: p.slug
    }));
}

export default async function ProdutoPage({ 
    params 
}: { 
    params: { categoriaSlug: string; produtoSlug: string } 
}) {
    const produto = await db.produto.findUnique({
        where: {
            categoriaSlug_produtoSlug: {
                categoriaSlug: params.categoriaSlug,
                slug: params.produtoSlug
            }
        }
    });
    
    if (!produto) notFound();
    
    return <ProdutoView produto={produto} />;
}

// next.config.js - Trailing slash
module.exports = {
    trailingSlash: true, // ou false, mas consistente
}
```

---

## 🌐 Configuração por Servidor Web

### 🐘 Apache (.htaccess)

```apache
RewriteEngine On

# HTTPS & WWW
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\. [NC]
RewriteCond %{HTTP_HOST} ^(?:www\.)?(.+)$ [NC]
RewriteRule ^ https://%1%{REQUEST_URI} [R=301,L,NE]

# Remover .php
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{DOCUMENT_ROOT}/$1.php -f
RewriteRule ^(.+?)/?$ /$1.php [L]

# Friendly URLs
# Produtos: /categoria/produto-slug
RewriteRule ^([a-z0-9-]+)/([a-z0-9-]+)/?$ produto.php?cat=$1&slug=$2 [L,QSA,NC]

# Categoria: /categoria/slug
RewriteRule ^categoria/([a-z0-9-]+)/?$ categoria.php?slug=$1 [L,QSA,NC]

# Blog: /blog/slug
RewriteRule ^blog/([a-z0-9-]+)/?$ blog.php?slug=$1 [L,QSA,NC]

# Remover trailing slash (exceto raiz)
RewriteCond %{REQUEST_URI} /+[^\.]+$
RewriteRule ^(.+)/$ /$1 [R=301,L]

# Fallback 404
RewriteCond %{REQUEST_FILENAME} !-f
RewriteCond %{REQUEST_FILENAME} !-d
RewriteRule . /404.php [L]
```

### 🐧 Nginx

```nginx
server {
    listen 80;
    server_name example.com www.example.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name example.com;
    
    root /var/www/html;
    index index.php;
    
    # SSL config...
    
    # Remove trailing slash (except root)
    rewrite ^/(.*)/$ /$1 permanent;
    
    # Friendly URLs
    location / {
        try_files $uri $uri/ /index.php?$query_string;
    }
    
    # Produtos: /categoria/produto-slug
    location ~ ^/([a-z0-9-]+)/([a-z0-9-]+)/?$ {
        try_files $uri $uri/ /produto.php?cat=$1&slug=$2;
    }
    
    # Categoria
    location ~ ^/categoria/([a-z0-9-]+)/?$ {
        try_files $uri $uri/ /categoria.php?slug=$1;
    }
    
    # Blog
    location ~ ^/blog/([a-z0-9-]+)/?$ {
        try_files $uri $uri/ /blog.php?slug=$1;
    }
    
    # PHP
    location ~ \.php$ {
        include snippets/fastcgi-php.conf;
        fastcgi_pass unix:/run/php/php8.2-fpm.sock;
    }
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN";
    add_header X-Content-Type-Options "nosniff";
    add_header Referrer-Policy "strict-origin-when-cross-origin";
}
```

### 🪟 IIS (web.config)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <system.webServer>
        <rewrite>
            <rules>
                <!-- HTTPS & WWW -->
                <rule name="HTTPS & WWW" stopProcessing="true">
                    <match url="(.*)" />
                    <conditions logicalGrouping="MatchAny">
                        <add input="{HTTPS}" pattern="off" />
                        <add input="{HTTP_HOST}" pattern "^www\." />
                    </conditions>
                    <action type="Redirect" url="https://{HTTP_HOST}/{R:1}" redirectType="Permanent" />
                </rule>
                
                <!-- Friendly URLs -->
                <rule name="Produtos" stopProcessing="true">
                    <match url="^([a-z0-9-]+)/([a-z0-9-]+)/?$" />
                    <action type="Rewrite" url="produto.php?cat={R:1}&amp;slug={R:2}" />
                </rule>
                
                <rule name="Categorias" stopProcessing="true">
                    <match url="^categoria/([a-z0-9-]+)/?$" />
                    <action type="Rewrite" url="categoria.php?slug={R:1}" />
                </rule>
                
                <rule name="Blog" stopProcessing="true">
                    <match url="^blog/([a-z0-9-]+)/?$" />
                    <action type="Rewrite" url="blog.php?slug={R:1}" />
                </rule>
                
                <!-- Remove .php -->
                <rule name="Remove PHP Extension" stopProcessing="true">
                    <match url="^(.+?)/?$" />
                    <conditions>
                        <add input="{REQUEST_FILENAME}" matchType="IsFile" negate="true" />
                        <add input="{REQUEST_FILENAME}" matchType="IsDirectory" negate="true" />
                        <add input="{DOCUMENT_ROOT}/{R:1}.php" matchType="IsFile" />
                    </conditions>
                    <action type="Rewrite" url="{R:1}.php" />
                </rule>
                
                <!-- Trailing slash removal -->
                <rule name="Remove Trailing Slash" stopProcessing="true">
                    <match url="^(.+)/$" />
                    <conditions>
                        <add input="{REQUEST_FILENAME}" matchType="IsDirectory" negate="true" />
                        <add input="{REQUEST_FILENAME}" matchType="IsFile" negate="true" />
                    </conditions>
                    <action type="Redirect" url="{R:1}" redirectType="Permanent" />
                </rule>
            </rules>
        </rewrite>
        
        <httpErrors errorMode="Custom" existingResponse="Replace">
            <remove statusCode="404" />
            <error statusCode="404" path="/404.php" responseMode="ExecuteURL" />
        </httpErrors>
    </system.webServer>
</configuration>
```

### ⚡ LiteSpeed (htaccess compatível)
```apache
# Mesmo .htaccess do Apache funciona nativamente
# LiteSpeed lê .htaccess nativamente
```

### 🦊 OpenResty (Nginx + Lua)

```nginx
location / {
    access_by_lua_block {
        local uri = ngx.var.uri
        -- Validar slug format
        if ngx.re.match(uri, "^/([a-z0-9-]+)/([a-z0-9-]+)/?$") then
            ngx.req.set_uri_args({cat = m[1], slug = m[2]})
            ngx.exec("/produto.php")
        end
    }
}
```

---

## 🔄 Redirecionamentos & Migração

### Padrões de Redirect 301

```apache
# Apache - URLs antigas para novas
Redirect 301 /produto.php?id=123 /produtos/notebooks/notebook-gamer-rtx-4080
Redirect 301 /categoria.php?id=5 /categoria/notebooks

# Nginx
rewrite ^/produto\.php$ /produtos/notebooks/notebook-gamer-rtx-4080 permanent;
rewrite ^/categoria\.php$ /categoria/notebooks permanent;

# PHP (header)
<?php
$oldUrls = [
    '/produto.php?id=123' => '/produtos/notebooks/notebook-gamer-rtx-4080',
    '/categoria.php?id=5' => '/categoria/notebooks',
];

if (isset($oldUrls[$_SERVER['REQUEST_URI']])) {
    header('Location: ' . $oldUrls[$_SERVER['REQUEST_URI']], true, 301);
    exit;
}
```

### Mapa de Migração (CSV/JSON)
```json
{
  "redirects": [
    { "from": "/produto.php?id=123", "to": "/produtos/notebooks/notebook-gamer-rtx-4080", "code": 301 },
    { "from": "/categoria.php?id=5", "to": "/categoria/notebooks", "code": 301 },
    { "from": "/blog/post.php?id=100", "to": "/blog/como-fazer-seo-tecnico", "code": 301 }
  ]
}
```

---

## 🔍 Validação & Testes

### Checklist de Validação
- [ ] URLs retornam 200 OK (não 404, não 302)
- [ ] Canonical tag presente e correta
- [ ] Hreflang correto (se multi-idioma)
- [ ] Sitemap.xml inclui URLs amigáveis
- [ ] Robots.txt permite rastreamento
- [ ] Structured data (JSON-LD) presente
- [ ] Open Graph / Twitter Cards com URL canônica
- [ ] Internal linking usa URLs amigáveis (não IDs)
- [ ] Breadcrumbs refletem estrutura de URL
- [ ] 404 page amigável com busca/sugestões

### Testes Automatizados
```python
# tests/test_friendly_urls.py
import pytest

FRIENDLY_URLS = [
    ("/produtos/notebooks/notebook-gamer-rtx-4080", 200),
    ("/categoria/notebooks", 200),
    ("/blog/como-fazer-seo-tecnico", 200),
    ("/produto.php?id=123", 301),  # Redirect
]

@pytest.mark.parametrize("url,expected", FRIENDLY_URLS)
def test_friendly_urls(client, url, expected):
    response = client.get(url, follow_redirects=False)
    assert response.status_code == expected
```

---

## 📚 Referências

- **Google Search Central** — [URL Structure](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- **RFC 3986** — URI Syntax
- **W3C** — [Cool URIs don't change](https://www.w3.org/Provider/Style/URI)
- **Moz** — [URL Structure Best Practices](https://moz.com/learn/seo/url)
- **Ahrefs** — [URL Structure for SEO](https://ahrefs.com/blog/url-structure-seo/)
- **TiagoPGR skills-ia** — SEO skills, Marketing skills