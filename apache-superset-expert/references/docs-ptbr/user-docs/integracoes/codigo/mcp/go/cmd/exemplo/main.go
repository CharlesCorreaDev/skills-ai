package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"exemplo/superset-mcp/supersetmcp"
)

func main() {
	url := os.Getenv("SUPERSET_MCP_URL")
	if url == "" {
		url = "http://localhost:5008/mcp"
	}
	c := supersetmcp.New(url, os.Getenv("SUPERSET_MCP_TOKEN"))
	ctx := context.Background()

	info, err := c.Initialize(ctx)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("servidor:", info["serverInfo"])

	tools, err := c.ListTools(ctx)
	if err != nil {
		log.Fatal(err)
	}
	for i, t := range tools {
		if i == 10 {
			break
		}
		fmt.Println("  ferramenta:", t.Name)
	}

	var health map[string]any
	if err := c.CallTool(ctx, "health_check", nil, &health); err != nil {
		log.Fatal(err)
	}
	fmt.Println("health_check ->", health)

	// Os parâmetros das ferramentas do Superset vão dentro de "request"
	var dash struct {
		Dashboards []struct {
			ID    int    `json:"id"`
			Title string `json:"dashboard_title"`
		} `json:"dashboards"`
	}
	err = c.CallTool(ctx, "list_dashboards",
		map[string]any{"request": map[string]any{"page": 1, "page_size": 5}}, &dash)
	if err != nil {
		log.Fatal(err)
	}
	for _, d := range dash.Dashboards {
		fmt.Printf("  #%d %s\n", d.ID, d.Title)
	}

	var sql struct {
		Rows []map[string]any `json:"rows"`
	}
	err = c.CallTool(ctx, "execute_sql",
		map[string]any{"request": map[string]any{"database_id": 1, "sql": "SELECT 1"}}, &sql)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("execute_sql ->", sql.Rows)
}
