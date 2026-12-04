// Package supersetmcp é um cliente mínimo (só biblioteca padrão) para o MCP server
// do Apache Superset: JSON-RPC 2.0 sobre Streamable HTTP, com respostas JSON ou SSE.
package supersetmcp

import (
	"bufio"
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"strings"
	"sync/atomic"
	"time"
)

const ProtocolVersion = "2025-06-18"

type Client struct {
	URL       string
	Token     string // API key do Superset ou JWT; vazio = modo dev
	HTTP      *http.Client
	sessionID string
	nextID    atomic.Int64
}

func New(url, token string) *Client {
	return &Client{URL: url, Token: token, HTTP: &http.Client{Timeout: 60 * time.Second}}
}

type rpcError struct {
	Code    int    `json:"code"`
	Message string `json:"message"`
}

type rpcResponse struct {
	ID     *int64          `json:"id"`
	Result json.RawMessage `json:"result"`
	Error  *rpcError       `json:"error"`
}

// Initialize faz o handshake (initialize + notifications/initialized).
func (c *Client) Initialize(ctx context.Context) (map[string]any, error) {
	var out map[string]any
	err := c.rpc(ctx, "initialize", map[string]any{
		"protocolVersion": ProtocolVersion,
		"capabilities":    map[string]any{},
		"clientInfo":      map[string]any{"name": "exemplo-go", "version": "1.0"},
	}, &out)
	if err != nil {
		return nil, err
	}
	_, err = c.post(ctx, map[string]any{"jsonrpc": "2.0", "method": "notifications/initialized"}, 0)
	return out, err
}

type Tool struct {
	Name        string          `json:"name"`
	Description string          `json:"description"`
	InputSchema json.RawMessage `json:"inputSchema"`
}

// ListTools devolve todas as ferramentas, seguindo nextCursor.
func (c *Client) ListTools(ctx context.Context) ([]Tool, error) {
	var all []Tool
	cursor := ""
	for {
		params := map[string]any{}
		if cursor != "" {
			params["cursor"] = cursor
		}
		var page struct {
			Tools      []Tool `json:"tools"`
			NextCursor string `json:"nextCursor"`
		}
		if err := c.rpc(ctx, "tools/list", params, &page); err != nil {
			return nil, err
		}
		all = append(all, page.Tools...)
		if page.NextCursor == "" {
			return all, nil
		}
		cursor = page.NextCursor
	}
}

// CallTool chama uma ferramenta e decodifica o resultado (structuredContent ou texto JSON) em out.
func (c *Client) CallTool(ctx context.Context, name string, args map[string]any, out any) error {
	if args == nil {
		args = map[string]any{}
	}
	var res struct {
		Content []struct {
			Type string `json:"type"`
			Text string `json:"text"`
		} `json:"content"`
		StructuredContent json.RawMessage `json:"structuredContent"`
		IsError           bool            `json:"isError"`
	}
	if err := c.rpc(ctx, "tools/call", map[string]any{"name": name, "arguments": args}, &res); err != nil {
		return err
	}
	var text strings.Builder
	for _, ct := range res.Content {
		text.WriteString(ct.Text)
	}
	if res.IsError {
		return fmt.Errorf("%s falhou: %s", name, text.String())
	}
	if len(res.StructuredContent) > 0 && string(res.StructuredContent) != "null" {
		return json.Unmarshal(res.StructuredContent, out)
	}
	return json.Unmarshal([]byte(text.String()), out)
}

func (c *Client) rpc(ctx context.Context, method string, params any, out any) error {
	id := c.nextID.Add(1)
	resp, err := c.post(ctx, map[string]any{"jsonrpc": "2.0", "id": id, "method": method, "params": params}, id)
	if err != nil {
		return err
	}
	if resp.Error != nil {
		return fmt.Errorf("JSON-RPC %d: %s", resp.Error.Code, resp.Error.Message)
	}
	return json.Unmarshal(resp.Result, out)
}

func (c *Client) post(ctx context.Context, payload map[string]any, id int64) (*rpcResponse, error) {
	body, _ := json.Marshal(payload)
	req, err := http.NewRequestWithContext(ctx, http.MethodPost, c.URL, bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Accept", "application/json, text/event-stream")
	if c.Token != "" {
		req.Header.Set("Authorization", "Bearer "+c.Token)
	}
	if c.sessionID != "" {
		req.Header.Set("Mcp-Session-Id", c.sessionID)
	}
	res, err := c.HTTP.Do(req)
	if err != nil {
		return nil, err
	}
	defer res.Body.Close()
	if res.StatusCode == http.StatusUnauthorized {
		return nil, errors.New("401: token ausente ou inválido")
	}
	if res.StatusCode >= 400 {
		b, _ := io.ReadAll(res.Body)
		return nil, fmt.Errorf("HTTP %d: %s", res.StatusCode, b)
	}
	if sid := res.Header.Get("Mcp-Session-Id"); sid != "" {
		c.sessionID = sid
	}
	if _, isRequest := payload["id"]; !isRequest {
		io.Copy(io.Discard, res.Body) // notificação: 202 sem corpo
		return nil, nil
	}
	if strings.HasPrefix(res.Header.Get("Content-Type"), "text/event-stream") {
		return readSSE(res.Body, id)
	}
	var r rpcResponse
	return &r, json.NewDecoder(res.Body).Decode(&r)
}

// readSSE lê eventos "data:" até encontrar a resposta com o id esperado.
func readSSE(body io.Reader, id int64) (*rpcResponse, error) {
	sc := bufio.NewScanner(body)
	sc.Buffer(make([]byte, 0, 64*1024), 16*1024*1024)
	var data []string
	flush := func() (*rpcResponse, bool) {
		if len(data) == 0 {
			return nil, false
		}
		var r rpcResponse
		err := json.Unmarshal([]byte(strings.Join(data, "\n")), &r)
		data = data[:0]
		if err == nil && r.ID != nil && *r.ID == id {
			return &r, true
		}
		return nil, false
	}
	for sc.Scan() {
		line := sc.Text()
		if strings.HasPrefix(line, "data:") {
			data = append(data, strings.TrimLeft(line[5:], " "))
		} else if line == "" {
			if r, ok := flush(); ok {
				return r, nil
			}
		}
	}
	if r, ok := flush(); ok {
		return r, nil
	}
	return nil, errors.New("resposta SSE sem a mensagem esperada")
}
