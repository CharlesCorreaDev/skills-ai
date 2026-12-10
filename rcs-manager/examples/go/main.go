package main

import (
	"bytes"
	"crypto/rand"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"time"
)

func newUUID() string {
	b := make([]byte, 16)
	if _, err := rand.Read(b); err != nil {
		return fmt.Sprintf("%d", time.Now().UnixNano())
	}
	b[6] = (b[6] & 0x0f) | 0x40
	b[8] = (b[8] & 0x3f) | 0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:])
}

func main() {
	agentID := os.Getenv("RBM_AGENT_ID")
	token := os.Getenv("RBM_ACCESS_TOKEN")
	phone := "+5551999999999"
	if len(os.Args) > 1 {
		phone = os.Args[1]
	}
	if agentID == "" || token == "" {
		fmt.Fprintln(os.Stderr, "Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.")
		os.Exit(1)
	}

	client := &http.Client{Timeout: 20 * time.Second}
	ep := url.QueryEscape(phone)

	capURL := fmt.Sprintf("https://rcsbusinessmessaging.googleapis.com/v1/phones/%s/capabilities?requestId=%s&agentId=%s",
		ep, newUUID(), url.QueryEscape(agentID))
	reqCap, err := http.NewRequest("GET", capURL, nil)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	reqCap.Header.Set("Authorization", "Bearer "+token)
	respCap, err := client.Do(reqCap)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer respCap.Body.Close()

	var capBody map[string]any
	if err := json.NewDecoder(respCap.Body).Decode(&capBody); err != nil || respCap.StatusCode != http.StatusOK {
		fmt.Printf("Aparelho %s sem RCS (HTTP %d). Acionar fallback SMS.\n", phone, respCap.StatusCode)
		return
	}
	if enabled, _ := capBody["rbmEnabled"].(bool); !enabled {
		fmt.Printf("Aparelho %s sem RCS. Acionar fallback SMS.\n", phone)
		return
	}

	payload := map[string]any{
		"contentMessage": map[string]any{
			"text": "Olá! Confirmação do seu agendamento para amanhã às 14h.",
			"suggestions": []map[string]any{
				{"reply": map[string]string{"text": "Confirmar", "postbackData": "CONFIRM_YES"}},
				{"reply": map[string]string{"text": "Reagendar", "postbackData": "RESCHEDULE"}},
			},
		},
	}
	raw, err := json.Marshal(payload)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	msgURL := fmt.Sprintf("https://rcsbusinessmessaging.googleapis.com/v1/phones/%s/agentMessages?messageId=%s&agentId=%s",
		ep, newUUID(), url.QueryEscape(agentID))
	reqMsg, err := http.NewRequest("POST", msgURL, bytes.NewReader(raw))
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	reqMsg.Header.Set("Authorization", "Bearer "+token)
	reqMsg.Header.Set("Content-Type", "application/json")

	respMsg, err := client.Do(reqMsg)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer respMsg.Body.Close()
	out, _ := io.ReadAll(respMsg.Body)
	fmt.Printf("HTTP %d\n%s\n", respMsg.StatusCode, string(out))
	if respMsg.StatusCode < 200 || respMsg.StatusCode >= 300 {
		os.Exit(1)
	}
}
