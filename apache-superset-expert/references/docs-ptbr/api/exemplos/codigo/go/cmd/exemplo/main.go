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
