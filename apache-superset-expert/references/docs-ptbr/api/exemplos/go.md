# Conectando à API do Superset com Go

[← API](../README.md) · Outras linguagens: [Python](python.md) · [PHP](php.md) · [Node.js](nodejs.md) · [Rust](rust.md)

## Requisitos

- Go 1.21+
- Somente biblioteca padrão (`net/http`, `net/http/cookiejar`, `encoding/json`)

## Estrutura

```
codigo/go/
├── go.mod
├── superset/client.go      # pacote reutilizável
└── cmd/exemplo/main.go     # demonstração
```

```bash
cd codigo/go
export SUPERSET_URL=https://superset.suaempresa.com.br SUPERSET_USER=svc SUPERSET_PASSWORD=...
go run ./cmd/exemplo
```

## O pacote `superset`

Arquivo: [`codigo/go/superset/client.go`](codigo/go/superset/client.go)

- `New(ctx, Config{...})` faz login (ou usa `APIKey`)
- `http.Client` com `cookiejar` para a sessão; `X-CSRFToken`/`Referer` automáticos em escritas
- Refresh automático em `401`; seguro para uso concorrente (`sync.Mutex`)
- `Request(ctx, método, caminho, params, in, out)` genérico — passe `*[]byte` em `out` para corpo bruto

```go
// Package superset é um cliente mínimo para a API REST do Apache Superset
// usando apenas a biblioteca padrão do Go.
//
//   - Login JWT com refresh automático em 401, ou API key
//   - Cookie de sessão + token CSRF automáticos para POST/PUT/DELETE
//   - Paginação com o parâmetro `q` (JSON aceito pelo Flask-AppBuilder)
package superset

import (
	"bytes"
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/http/cookiejar"
	"net/url"
	"strings"
	"sync"
	"time"
)

// Error representa uma resposta HTTP >= 400.
type Error struct {
	Status int
	Body   string
}

func (e *Error) Error() string {
	b := e.Body
	if len(b) > 500 {
		b = b[:500]
	}
	return fmt.Sprintf("HTTP %d: %s", e.Status, b)
}

// Config define como se autenticar.
type Config struct {
	BaseURL  string
	Username string
	Password string
	Provider string // "db" (padrão) ou "ldap"
	APIKey   string // se preenchido, ignora usuário/senha
	Timeout  time.Duration
}

// Client é seguro para uso concorrente.
type Client struct {
	cfg  Config
	http *http.Client

	mu           sync.Mutex
	accessToken  string
	refreshToken string
	csrfToken    string
}

// New cria o cliente e faz login (quando não há API key).
func New(ctx context.Context, cfg Config) (*Client, error) {
	if cfg.Provider == "" {
		cfg.Provider = "db"
	}
	if cfg.Timeout == 0 {
		cfg.Timeout = 60 * time.Second
	}
	cfg.BaseURL = strings.TrimRight(cfg.BaseURL, "/")
	jar, _ := cookiejar.New(nil) // guarda o cookie "session"
	c := &Client{cfg: cfg, http: &http.Client{Jar: jar, Timeout: cfg.Timeout}}
	if cfg.APIKey != "" {
		c.accessToken = cfg.APIKey
		return c, nil
	}
	return c, c.Login(ctx)
}

func (c *Client) do(ctx context.Context, method, rawURL string, headers map[string]string, body []byte) (int, []byte, error) {
	var rdr io.Reader
	if body != nil {
		rdr = bytes.NewReader(body)
	}
	req, err := http.NewRequestWithContext(ctx, method, rawURL, rdr)
	if err != nil {
		return 0, nil, err
	}
	for k, v := range headers {
		req.Header.Set(k, v)
	}
	resp, err := c.http.Do(req)
	if err != nil {
		return 0, nil, err
	}
	defer resp.Body.Close()
	b, err := io.ReadAll(resp.Body)
	return resp.StatusCode, b, err
}

// Login autentica com usuário/senha e guarda access/refresh tokens.
func (c *Client) Login(ctx context.Context) error {
	payload, _ := json.Marshal(map[string]any{
		"username": c.cfg.Username, "password": c.cfg.Password,
		"provider": c.cfg.Provider, "refresh": true,
	})
	st, b, err := c.do(ctx, http.MethodPost, c.cfg.BaseURL+"/api/v1/security/login",
		map[string]string{"Content-Type": "application/json"}, payload)
	if err != nil {
		return err
	}
	if st != http.StatusOK {
		return &Error{st, string(b)}
	}
	var out struct {
		AccessToken  string `json:"access_token"`
		RefreshToken string `json:"refresh_token"`
	}
	if err := json.Unmarshal(b, &out); err != nil {
		return err
	}
	c.mu.Lock()
	c.accessToken, c.refreshToken, c.csrfToken = out.AccessToken, out.RefreshToken, ""
	c.mu.Unlock()
	return nil
}

func (c *Client) refresh(ctx context.Context) error {
	if c.cfg.APIKey != "" {
		return fmt.Errorf("API key rejeitada")
	}
	c.mu.Lock()
	rt := c.refreshToken
	c.mu.Unlock()
	if rt != "" {
		st, b, err := c.do(ctx, http.MethodPost, c.cfg.BaseURL+"/api/v1/security/refresh",
			map[string]string{"Authorization": "Bearer " + rt}, nil)
		if err == nil && st == http.StatusOK {
			var out struct {
				AccessToken string `json:"access_token"`
			}
			if json.Unmarshal(b, &out) == nil {
				c.mu.Lock()
				c.accessToken, c.csrfToken = out.AccessToken, ""
				c.mu.Unlock()
				return nil
			}
		}
	}
	return c.Login(ctx)
}

func (c *Client) ensureCSRF(ctx context.Context) (string, error) {
	c.mu.Lock()
	tok := c.csrfToken
	c.mu.Unlock()
	if tok != "" {
		return tok, nil
	}
	var out struct {
		Result string `json:"result"`
	}
	if err := c.Request(ctx, http.MethodGet, "/api/v1/security/csrf_token/", nil, nil, &out); err != nil {
		return "", err
	}
	c.mu.Lock()
	c.csrfToken = out.Result
	c.mu.Unlock()
	return out.Result, nil
}

// Request faz uma chamada genérica. `in` é serializado como JSON (pode ser nil);
// `out` recebe o JSON da resposta (pode ser nil, ou *[]byte para corpo bruto).
func (c *Client) Request(ctx context.Context, method, path string, params url.Values, in, out any) error {
	return c.request(ctx, method, path, params, in, out, true)
}

func (c *Client) request(ctx context.Context, method, path string, params url.Values, in, out any, retry bool) error {
	u := c.cfg.BaseURL + path
	if len(params) > 0 {
		u += "?" + params.Encode()
	}
	c.mu.Lock()
	h := map[string]string{"Authorization": "Bearer " + c.accessToken, "Accept": "application/json"}
	c.mu.Unlock()
	switch method {
	case http.MethodPost, http.MethodPut, http.MethodPatch, http.MethodDelete:
		csrf, err := c.ensureCSRF(ctx)
		if err != nil {
			return err
		}
		h["X-CSRFToken"] = csrf
		h["Referer"] = c.cfg.BaseURL
	}
	var body []byte
	if in != nil {
		var err error
		if body, err = json.Marshal(in); err != nil {
			return err
		}
		h["Content-Type"] = "application/json"
	}
	st, b, err := c.do(ctx, method, u, h, body)
	if err != nil {
		return err
	}
	if st == http.StatusUnauthorized && retry {
		if err := c.refresh(ctx); err != nil {
			return err
		}
		return c.request(ctx, method, path, params, in, out, false)
	}
	if st >= 400 {
		return &Error{st, string(b)}
	}
	switch o := out.(type) {
	case nil:
		return nil
	case *[]byte:
		*o = b
		return nil
	default:
		if len(b) == 0 {
			return nil
		}
		return json.Unmarshal(b, out)
	}
}

// Q serializa o parâmetro `q` (JSON é aceito pelo FAB; o equivalente Rison seria (page:0,...)).
func Q(v any) string {
	b, _ := json.Marshal(v)
	return string(b)
}

// Filter é um filtro de listagem.
type Filter struct {
	Col   string `json:"col"`
	Opr   string `json:"opr"`
	Value any    `json:"value"`
}

// ListAll percorre todas as páginas de GET /api/v1/{resource}/ e chama fn para cada item.
func (c *Client) ListAll(ctx context.Context, resource string, filters []Filter, pageSize int,
	fn func(item map[string]any) error) error {
	if pageSize <= 0 {
		pageSize = 100
	}
	for page := 0; ; page++ {
		q := map[string]any{"page": page, "page_size": pageSize}
		if len(filters) > 0 {
			q["filters"] = filters
		}
		var resp struct {
			Count  int              `json:"count"`
			Result []map[string]any `json:"result"`
		}
		if err := c.Request(ctx, http.MethodGet, "/api/v1/"+resource+"/",
			url.Values{"q": {Q(q)}}, nil, &resp); err != nil {
			return err
		}
		for _, it := range resp.Result {
			if err := fn(it); err != nil {
				return err
			}
		}
		if (page+1)*pageSize >= resp.Count {
			return nil
		}
	}
}

// ChartData retorna o payload de dados de um gráfico salvo.
func (c *Client) ChartData(ctx context.Context, chartID int) (map[string]any, error) {
	var out map[string]any
	err := c.Request(ctx, http.MethodGet, fmt.Sprintf("/api/v1/chart/%d/data/", chartID),
		url.Values{"format": {"json"}}, nil, &out)
	return out, err
}

// SQLResult é o subconjunto útil da resposta do SQL Lab.
type SQLResult struct {
	Status  string           `json:"status"`
	QueryID int              `json:"query_id"`
	Columns []map[string]any `json:"columns"`
	Data    []map[string]any `json:"data"`
}

// ExecuteSQL executa uma consulta síncrona no SQL Lab.
func (c *Client) ExecuteSQL(ctx context.Context, databaseID int, sql, schema string, limit int) (*SQLResult, error) {
	in := map[string]any{"database_id": databaseID, "sql": sql, "runAsync": false, "queryLimit": limit}
	if schema != "" {
		in["schema"] = schema
	}
	var out SQLResult
	return &out, c.Request(ctx, http.MethodPost, "/api/v1/sqllab/execute/", nil, in, &out)
}

// GuestToken gera um token de convidado para um dashboard incorporado.
func (c *Client) GuestToken(ctx context.Context, embeddedUUID, rlsClause string) (string, error) {
	rls := []map[string]any{}
	if rlsClause != "" {
		rls = append(rls, map[string]any{"clause": rlsClause})
	}
	in := map[string]any{
		"user":      map[string]string{"username": "convidado", "first_name": "Convidado", "last_name": "Embed"},
		"resources": []map[string]string{{"type": "dashboard", "id": embeddedUUID}},
		"rls":       rls,
	}
	var out struct {
		Token string `json:"token"`
	}
	err := c.Request(ctx, http.MethodPost, "/api/v1/security/guest_token/", nil, in, &out)
	return out.Token, err
}

// ExportDashboards retorna os bytes do ZIP de exportação.
func (c *Client) ExportDashboards(ctx context.Context, ids []int) ([]byte, error) {
	var b []byte
	err := c.Request(ctx, http.MethodGet, "/api/v1/dashboard/export/", url.Values{"q": {Q(ids)}}, nil, &b)
	return b, err
}
```

## Programa de exemplo

Arquivo: [`codigo/go/cmd/exemplo/main.go`](codigo/go/cmd/exemplo/main.go)

```go
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"exemplo/superset-client/superset"
)

func env(k, def string) string {
	if v := os.Getenv(k); v != "" {
		return v
	}
	return def
}

func main() {
	ctx := context.Background()
	c, err := superset.New(ctx, superset.Config{
		BaseURL:  env("SUPERSET_URL", "http://localhost:8088"),
		Username: env("SUPERSET_USER", "admin"),
		Password: env("SUPERSET_PASSWORD", "admin"),
		APIKey:   os.Getenv("SUPERSET_API_KEY"),
	})
	if err != nil {
		log.Fatal(err)
	}

	fmt.Println("== Dashboards com 'vendas' no título ==")
	err = c.ListAll(ctx, "dashboard",
		[]superset.Filter{{Col: "dashboard_title", Opr: "ct", Value: "vendas"}}, 2,
		func(d map[string]any) error {
			fmt.Printf("  #%v: %v\n", d["id"], d["dashboard_title"])
			return nil
		})
	if err != nil {
		log.Fatal(err)
	}

	fmt.Println("== Dados do gráfico 1 ==")
	data, err := c.ChartData(ctx, 1)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(" ", data["result"].([]any)[0].(map[string]any)["data"])

	fmt.Println("== SQL Lab ==")
	res, err := c.ExecuteSQL(ctx, 1, "SELECT 1 AS ok", "", 1000)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(" ", res.Data)

	fmt.Println("== Guest token ==")
	tok, err := c.GuestToken(ctx, "00000000-0000-0000-0000-000000000000", "cliente_id = 123")
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(" ", tok)
}
```

## Mais exemplos

```go
// Tipar a resposta com structs
type Dashboard struct {
	ID    int    `json:"id"`
	Title string `json:"dashboard_title"`
	URL   string `json:"url"`
}
var page struct {
	Count  int         `json:"count"`
	Result []Dashboard `json:"result"`
}
q := superset.Q(map[string]any{"page": 0, "page_size": 50, "order_column": "changed_on_delta_humanized", "order_direction": "desc"})
err := c.Request(ctx, http.MethodGet, "/api/v1/dashboard/", url.Values{"q": {q}}, nil, &page)

// PUT: renomear um gráfico
err = c.Request(ctx, http.MethodPut, "/api/v1/chart/123", nil, map[string]any{"slice_name": "Vendas por UF"}, nil)

// Exportar dashboards para arquivo
zip, err := c.ExportDashboards(ctx, []int{1, 2, 3})
_ = os.WriteFile("dashboards.zip", zip, 0o644)

// Tratamento de erro HTTP
var apiErr *superset.Error
if errors.As(err, &apiErr) && apiErr.Status == http.StatusForbidden {
	log.Println("sem permissão:", apiErr.Body)
}
```

### Handler HTTP para guest token (embedding)

```go
http.HandleFunc("/api/superset/guest-token", func(w http.ResponseWriter, r *http.Request) {
	clienteID := r.Context().Value("clienteID").(int) // vindo da SUA autenticação
	tok, err := c.GuestToken(r.Context(), os.Getenv("EMBEDDED_UUID"), fmt.Sprintf("cliente_id = %d", clienteID))
	if err != nil {
		http.Error(w, err.Error(), http.StatusBadGateway)
		return
	}
	json.NewEncoder(w).Encode(map[string]string{"token": tok})
})
```

### Gerar um cliente a partir do OpenAPI

Para cobertura total e tipada, gere código com [oapi-codegen](https://github.com/oapi-codegen/oapi-codegen) a partir de `$SUPERSET_URL/api/v1/_openapi` e use o `Client` acima apenas para autenticação/CSRF (via `RequestEditorFn`).

Referência completa: [../referencia/README.md](../referencia/README.md).
