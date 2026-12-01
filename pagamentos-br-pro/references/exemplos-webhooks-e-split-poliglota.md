# Exemplos Poliglotas: Webhooks (HMAC), Split em Centavos & Tradutor de Gateways

> *Implementações idiomáticas sem dependências externas em **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+** e **Go 1.22+**:*
> 1. Validação **HMAC-SHA256 em tempo constante** (proteção contra *timing attacks*).
> 2. **Calculador de Split em centavos inteiros** (basis points + alocação determinística de resto no recebedor principal, zero `float`).
> 3. **Tradutor Declarativo de Webhooks** multi-provedor com fallback `EVENTO_DESCONHECIDO`.

---

## 1. Python 3.12+

```python
import hashlib
import hmac


def verificar_hmac_sha256(payload_bruto: bytes, segredo: str, assinatura_recebida: str) -> bool:
    """Valida assinatura HMAC-SHA256 em tempo constante."""
    esperada = hmac.new(segredo.encode("utf-8"), payload_bruto, hashlib.sha256).hexdigest()
    limpa = assinatura_recebida.lower().removeprefix("sha256=")
    return hmac.compare_digest(esperada, limpa)


def calcular_split_centavos(valor_bruto_centavos: int, regras: list[dict]) -> list[dict]:
    """
    Divide valor_bruto_centavos sem erro de ponto flutuante.
    Cada regra tem: recipient_id, tipo ('FIXO'|'PERCENTUAL_BPS'), valor (centavos ou bps 0..10000), principal (bool).
    """
    if valor_bruto_centavos <= 0:
        raise ValueError("valor_bruto_centavos deve ser positivo")

    restante = valor_bruto_centavos
    resultados = []
    idx_principal = next((i for i, r in enumerate(regras) if r.get("principal")), 0)

    # 1. Aloca valores fixos primeiro
    for r in regras:
        if r["tipo"] == "FIXO":
            v = min(r["valor"], restante)
            restante -= v
            resultados.append({"recipient_id": r["recipient_id"], "valor_centavos": v})
        else:
            resultados.append({"recipient_id": r["recipient_id"], "valor_centavos": 0})

    # 2. Aloca percentuais em basis points sobre o restante (ou sobre o bruto conforme politica)
    base_pct = restante
    alocado_pct = 0
    for i, r in enumerate(regras):
        if r["tipo"] == "PERCENTUAL_BPS":
            parte = (base_pct * r["valor"]) // 10_000
            resultados[i]["valor_centavos"] += parte
            alocado_pct += parte

    # 3. Atribui residuo de divisao (ex.: 1 centavo) ao recebedor principal
    residuo = base_pct - alocado_pct
    if residuo:
        resultados[idx_principal]["valor_centavos"] += residuo

    assert sum(x["valor_centavos"] for x in resultados) == valor_bruto_centavos
    return resultados


def traduzir_webhook(mapa: dict[tuple[str, str], dict], provedor: str, evento_bruto: str, event_id: str) -> dict:
    reg = mapa.get((provedor.lower(), evento_bruto))
    if not reg:
        return {
            "provedor": provedor,
            "event_id": event_id,
            "evento_canonico": "EVENTO_DESCONHECIDO",
            "impacto_status_pedido": None,
            "gera_movimento_financeiro": False,
            "evento_bruto": evento_bruto,
        }
    return {
        "provedor": provedor,
        "event_id": event_id,
        "evento_canonico": reg["evento_canonico"],
        "impacto_status_pedido": reg["impacto_status_pedido"],
        "gera_movimento_financeiro": reg["gera_movimento_financeiro"],
        "evento_bruto": evento_bruto,
    }
```

---

## 2. PHP 8.4+

```php
<?php
declare(strict_types=1);

final class GatewayUtils
{
    public static function verificarHmacSha256(string $payloadBruto, string $segredo, string $assinatura): bool
    {
        $esperada = hash_hmac('sha256', $payloadBruto, $segredo);
        $limpa = strtolower(preg_replace('/^sha256=/i', '', $assinatura) ?? '');
        return hash_equals($esperada, $limpa);
    }

    /** @param array<int, array{recipient_id:string, tipo:string, valor:int, principal?:bool}> $regras */
    public static function calcularSplitCentavos(int $valorBrutoCentavos, array $regras): array
    {
        if ($valorBrutoCentavos <= 0) {
            throw new InvalidArgumentException('Valor bruto deve ser positivo.');
        }

        $restante = $valorBrutoCentavos;
        $resultados = [];
        $idxPrincipal = 0;

        foreach ($regras as $i => $r) {
            if (!empty($r['principal'])) {
                $idxPrincipal = $i;
            }
            if ($r['tipo'] === 'FIXO') {
                $v = min($r['valor'], $restante);
                $restante -= $v;
                $resultados[$i] = ['recipient_id' => $r['recipient_id'], 'valor_centavos' => $v];
            } else {
                $resultados[$i] = ['recipient_id' => $r['recipient_id'], 'valor_centavos' => 0];
            }
        }

        $basePct = $restante;
        $alocadoPct = 0;
        foreach ($regras as $i => $r) {
            if ($r['tipo'] === 'PERCENTUAL_BPS') {
                $parte = intdiv($basePct * $r['valor'], 10_000);
                $resultados[$i]['valor_centavos'] += $parte;
                $alocadoPct += $parte;
            }
        }

        $residuo = $basePct - $alocadoPct;
        if ($residuo !== 0) {
            $resultados[$idxPrincipal]['valor_centavos'] += $residuo;
        }

        return $resultados;
    }

    public static function traduzirWebhook(array $mapa, string $provedor, string $eventoBruto, string $eventId): array
    {
        $chave = strtolower($provedor) . ':' . $eventoBruto;
        $reg = $mapa[$chave] ?? null;
        if ($reg === null) {
            return [
                'provedor' => $provedor,
                'event_id' => $eventId,
                'evento_canonico' => 'EVENTO_DESCONHECIDO',
                'impacto_status_pedido' => null,
                'gera_movimento_financeiro' => false,
                'evento_bruto' => $eventoBruto,
            ];
        }
        return [
            'provedor' => $provedor,
            'event_id' => $eventId,
            'evento_canonico' => $reg['evento_canonico'],
            'impacto_status_pedido' => $reg['impacto_status_pedido'],
            'gera_movimento_financeiro' => (bool) $reg['gera_movimento_financeiro'],
            'evento_bruto' => $eventoBruto,
        ];
    }
}
```

---

## 3. Node.js 22+ (ESM)

```javascript
import crypto from 'node:crypto';

export function verificarHmacSha256(payloadBruto, segredo, assinaturaRecebida) {
  const esperada = crypto.createHmac('sha256', segredo).update(payloadBruto).digest('hex');
  const limpa = assinaturaRecebida.toLowerCase().replace(/^sha256=/, '');
  const a = Buffer.from(esperada, 'utf8');
  const b = Buffer.from(limpa, 'utf8');
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

export function calcularSplitCentavos(valorBrutoCentavos, regras) {
  let restante = valorBrutoCentavos;
  const idxPrincipal = Math.max(0, regras.findIndex((r) => r.principal));
  const res = regras.map((r) => {
    if (r.tipo === 'FIXO') {
      const v = Math.min(r.valor, restante);
      restante -= v;
      return { recipient_id: r.recipient_id, valor_centavos: v };
    }
    return { recipient_id: r.recipient_id, valor_centavos: 0 };
  });

  const basePct = restante;
  let alocadoPct = 0;
  regras.forEach((r, i) => {
    if (r.tipo === 'PERCENTUAL_BPS') {
      const parte = Math.floor((basePct * r.valor) / 10_000);
      res[i].valor_centavos += parte;
      alocadoPct += parte;
    }
  });
  res[idxPrincipal].valor_centavos += basePct - alocadoPct;
  return res;
}

export function traduzirWebhook(mapa, provedor, eventoBruto, eventId) {
  const reg = mapa.get(`${provedor.toLowerCase()}:${eventoBruto}`);
  return reg
    ? { provedor, event_id: eventId, ...reg, evento_bruto: eventoBruto }
    : { provedor, event_id: eventId, evento_canonico: 'EVENTO_DESCONHECIDO', impacto_status_pedido: null, gera_movimento_financeiro: false, evento_bruto: eventoBruto };
}
```

---

## 4. Rust (2021+)

```rust
#[derive(Clone)]
pub struct RegraSplit {
    pub recipient_id: String,
    pub is_fixo: bool,
    pub valor: u64, // centavos se fixo, bps (0..=10000) se percentual
    pub principal: bool,
}

pub fn constant_time_eq(a: &[u8], b: &[u8]) -> bool {
    if a.len() != b.len() {
        return false;
    }
    let mut diff: u8 = 0;
    for (&x, &y) in a.iter().zip(b.iter()) {
        diff |= x ^ y;
    }
    diff == 0
}

pub fn calcular_split_centavos(valor_bruto: u64, regras: &[RegraSplit]) -> Vec<(String, u64)> {
    let mut restante = valor_bruto;
    let idx_principal = regras.iter().position(|r| r.principal).unwrap_or(0);
    let mut out: Vec<(String, u64)> = regras
        .iter()
        .map(|r| {
            if r.is_fixo {
                let v = r.valor.min(restante);
                restante -= v;
                (r.recipient_id.clone(), v)
            } else {
                (r.recipient_id.clone(), 0)
            }
        })
        .collect();

    let base_pct = restante;
    let mut alocado_pct = 0u64;
    for (i, r) in regras.iter().enumerate() {
        if !r.is_fixo {
            let parte = (base_pct * r.valor) / 10_000;
            out[i].1 += parte;
            alocado_pct += parte;
        }
    }
    out[idx_principal].1 += base_pct - alocado_pct;
    out
}
```

---

## 5. Go 1.22+

```go
package pagamentosbr

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
	"strings"
)

func VerificarHMACSHA256(payload []byte, segredo, assinaturaRecebida string) bool {
	mac := hmac.New(sha256.New, []byte(segredo))
	mac.Write(payload)
	esperada := mac.Sum(nil)
	limpa := strings.TrimPrefix(strings.ToLower(assinaturaRecebida), "sha256=")
	recebida, err := hex.DecodeString(limpa)
	if err != nil {
		return false
	}
	return hmac.Equal(esperada, recebida)
}

type RegraSplit struct {
	RecipientID string
	Fixo        bool
	Valor       int64 // centavos ou bps (0..10000)
	Principal   bool
}

type ResultadoSplit struct {
	RecipientID   string
	ValorCentavos int64
}

func CalcularSplitCentavos(valorBruto int64, regras []RegraSplit) []ResultadoSplit {
	restante := valorBruto
	idxPrincipal := 0
	out := make([]ResultadoSplit, len(regras))
	for i, r := range regras {
		if r.Principal {
			idxPrincipal = i
		}
		out[i].RecipientID = r.RecipientID
		if r.Fixo {
			v := min(r.Valor, restante)
			restante -= v
			out[i].ValorCentavos = v
		}
	}
	basePct := restante
	var alocadoPct int64
	for i, r := range regras {
		if !r.Fixo {
			parte := (basePct * r.Valor) / 10_000
			out[i].ValorCentavos += parte
			alocadoPct += parte
		}
	}
	out[idxPrincipal].ValorCentavos += basePct - alocadoPct
	return out
}
```
