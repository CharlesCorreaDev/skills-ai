# Exemplos Poliglotas — Open Finance Brasil: JWS (`PS256`), Idempotência (`x-idempotency-key`), PKCE (`S256`) & Webhook (`v1.3.0`)

> *by Charles Corrêa — Ecossistema Skills AI (`pagamentos-br-pro`)*  
> Implementações idiomáticas em **Python 3.12+**, **PHP 8.4+**, **Node.js 22+**, **Rust 2021+** e **Go 1.22+** estritamente aderentes ao **FAPI-BR v2.2.1**, **`[SV] Pagamentos v5.0.0`**, **`[SV] Pagamentos Automáticos v2.2.1`** e **`Webhook v1.3.0`**.

---

## Regras Invariantes Aplicadas em Todas as 5 Linguagens
1. **JWS Compact Serialization (`Content-Type: application/jwt`):** JOSE Header `{"alg":"PS256","kid":"...","typ":"JWT"}` (RSA-PSS com SHA-256 e salt length = 32 bytes).
2. **Ordem de Validação na Detentora:** validar `alg == "PS256"`, assinatura criptográfica contra JWKS do Diretório (`400 BAD_SIGNATURE`), `iss == organisationId`, `aud == endpoint_url`, `iat` em `GMT+0` com tolerância de **`±60s`** e unicidade de `jti` por `(client_id, jti)` durante **`86.400s` (24h)** (`403 Forbidden` em replay) **antes** de avaliar `x-idempotency-key`.
3. **Idempotência Isolada por Endpoint (24h):** comparar hash SHA-256 canônico apenas da claim `data` (pois retentativas trazem novos `jti` e `iat`!). Divergência de `data` para o mesmo `(endpoint, x-idempotency-key)` → **HTTP `422` (`ERRO_IDEMPOTENCIA`)**.
4. **Webhook v1.3.0:** exigir `x-webhook-interaction-id` (UUID RFC 4122), espelhá-lo no header de resposta e devolver **HTTP `202 Accepted`** imediato sem bloqueio síncrono e sem `3XX`.

---

## 1. Python 3.12+ (`cryptography` padrão FAPI + `hashlib`/`hmac` stdlib)

```python
from __future__ import annotations
import base64
import hashlib
import json
import time
import uuid
from typing import Any
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def _b64url_encode(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def _b64url_decode(seg: str) -> bytes:
    pad = "=" * (-len(seg) % 4)
    return base64.urlsafe_b64decode(seg + pad)


def pkce_s256_challenge(code_verifier: str) -> str:
    """RFC 7636 PKCE S256 obrigatorio no FAPI-BR v2.2.1."""
    digest = hashlib.sha256(code_verifier.encode("ascii")).digest()
    return _b64url_encode(digest)


def sign_ofb_jws_ps256(
    private_key_pem: bytes,
    kid: str,
    iss_org_id: str,
    aud: str,
    data_payload: dict[str, Any],
) -> str:
    """Assina payload Open Finance em JWS Compact Serialization (PS256 / BRSeal)."""
    header = {"alg": "PS256", "kid": kid, "typ": "JWT"}
    claims = {
        "iss": iss_org_id,
        "aud": aud,
        "jti": str(uuid.uuid4()),
        "iat": int(time.time()),
        "data": data_payload,
    }
    signing_input = (
        f"{_b64url_encode(json.dumps(header, separators=(',', ':')).encode())}."
        f"{_b64url_encode(json.dumps(claims, separators=(',', ':')).encode())}"
    )
    priv_key = serialization.load_pem_private_key(private_key_pem, password=None)
    assert isinstance(priv_key, rsa.RSAPrivateKey)
    signature = priv_key.sign(
        signing_input.encode("ascii"),
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=hashes.SHA256.digest_size),
        hashes.SHA256(),
    )
    return f"{signing_input}.{_b64url_encode(signature)}"


def verify_ofb_jws_and_idempotency(
    jws_compact: str,
    public_key_pem: bytes,
    expected_iss: str,
    expected_aud: str,
    endpoint_key: str,
    idempotency_key: str,
    seen_jti_cache: dict[str, int],
    idemp_store: dict[tuple[str, str], tuple[str, int, dict[str, Any]]],
) -> tuple[int, dict[str, Any]]:
    """Valida JWS PS256, anti-replay jti (24h), iat (+-60s) e x-idempotency-key."""
    try:
        h_b64, p_b64, s_b64 = jws_compact.split(".")
        header = json.loads(_b64url_decode(h_b64))
        claims = json.loads(_b64url_decode(p_b64))
        if header.get("alg") != "PS256" or header.get("typ") != "JWT" or not header.get("kid"):
            return 400, {"errors": [{"code": "BAD_SIGNATURE", "detail": "JOSE header invalido"}]}
        pub_key = serialization.load_pem_public_key(public_key_pem)
        assert isinstance(pub_key, rsa.RSAPublicKey)
        pub_key.verify(
            _b64url_decode(s_b64),
            f"{h_b64}.{p_b64}".encode("ascii"),
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=hashes.SHA256.digest_size),
            hashes.SHA256(),
        )
    except Exception:
        return 400, {"errors": [{"code": "BAD_SIGNATURE", "detail": "Assinatura JWS PS256 invalida"}]}

    now = int(time.time())
    if claims.get("iss") != expected_iss:
        return 403, {"errors": [{"code": "FORBIDDEN", "detail": "iss divergente do organisationId"}]}
    if claims.get("aud") != expected_aud or abs(now - int(claims.get("iat", 0))) > 60:
        return 400, {"errors": [{"code": "BAD_SIGNATURE", "detail": "aud ou iat (+-60s) invalido"}]}

    jti = str(claims.get("jti", ""))
    if not jti or (jti in seen_jti_cache and now - seen_jti_cache[jti] < 86400):
        return 403, {"errors": [{"code": "FORBIDDEN", "detail": "Replay de jti detectado (<24h)"}]}
    seen_jti_cache[jti] = now

    data_hash = hashlib.sha256(
        json.dumps(claims.get("data"), sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    slot = (endpoint_key, idempotency_key)
    if slot in idemp_store:
        saved_hash, saved_ts, saved_resp = idemp_store[slot]
        if now - saved_ts < 86400:
            if saved_hash != data_hash:
                return 422, {"errors": [{"code": "ERRO_IDEMPOTENCIA", "detail": "Payload alterado para mesma chave"}]}
            return 201, saved_resp

    created = {"data": {"paymentId": str(uuid.uuid4()), "status": "RCVD"}}
    idemp_store[slot] = (data_hash, now, created)
    return 201, created
```

---

## 2. PHP 8.4+ (OpenSSL Nativo / Zero Dependências Externas para PKCE & Webhook)

> **Nota PHP OpenSSL:** o `openssl_sign` nativo do PHP usa PKCS#1 v1.5; para **RSA-PSS (`PS256`)** em produção sem bibliotecas antigas, utilize `phpseclib/phpseclib:^3.0` (`RSA::SIGNATURE_PSS` com `sha256` e `MGF1`) ou extensão `sodium`/FFI OpenSSL `EVP_PKEY_CTX_set_rsa_padding(RSA_PKCS1_PSS_PADDING)`. Abaixo está o pipeline completo de PKCE `S256`, Idempotência Open Finance e Receptor de Webhook `v1.3.0` em PHP 8.4 puro:

```php
<?php
declare(strict_types=1);

final class OpenFinanceBrHelper
{
    public static function base64UrlEncode(string $bytes): string
    {
        return rtrim(strtr(base64_encode($bytes), '+/', '-_'), '=');
    }

    public static function pkceChallengeS256(string $verifier): string
    {
        return self::base64UrlEncode(hash('sha256', $verifier, true));
    }

    /**
     * Valida x-idempotency-key isolado por endpoint (TTL 24h) comparando apenas a claim "data".
     * @param array<string, array{hash: string, ts: int, status: int, body: array<string, mixed>}> $store
     * @return array{status: int, body: array<string, mixed>}
     */
    public static function evaluateIdempotency(
        string $endpoint,
        string $idempotencyKey,
        array $jwtClaimsData,
        array &$store,
        callable $createResource
    ): array {
        $canonicalJson = json_encode(self::ksortRecursive($jwtClaimsData), JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        $dataHash = hash('sha256', $canonicalJson);
        $slot = $endpoint . '::' . $idempotencyKey;
        $now = time();

        if (isset($store[$slot]) && ($now - $store[$slot]['ts']) < 86400) {
            if (!hash_equals($store[$slot]['hash'], $dataHash)) {
                return [
                    'status' => 422,
                    'body' => ['errors' => [['code' => 'ERRO_IDEMPOTENCIA', 'detail' => 'Claim data divergente da requisicao original.']]],
                ];
            }
            return ['status' => $store[$slot]['status'], 'body' => $store[$slot]['body']];
        }

        $result = $createResource(); // Retorna ['status' => 201|422, 'body' => [...]]
        if (in_array($result['status'], [201, 422], true)) {
            $store[$slot] = ['hash' => $dataHash, 'ts' => $now, 'status' => $result['status'], 'body' => $result['body']];
        }
        return $result;
    }

    /**
     * Receptor Webhook Open Finance v1.3.0 (mTLS BRCAC validado no Nginx/Caddy/Envoy).
     * Espelha x-webhook-interaction-id e responde HTTP 202 Accepted imediato sem processamento sincrono.
     * @param array<string, string> $headersLower
     * @return array{status: int, headers: array<string, string>}
     */
    public static function handleWebhookNotification(array $headersLower, string $rawBody, callable $enqueueAsync): array
    {
        $interactionId = $headersLower['x-webhook-interaction-id'] ?? '';
        if (!preg_match('/^[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i', $interactionId)) {
            return ['status' => 400, 'headers' => []];
        }
        $enqueueAsync($interactionId, $rawBody);
        return [
            'status' => 202,
            'headers' => ['x-webhook-interaction-id' => $interactionId],
        ];
    }

    private static function ksortRecursive(mixed $value): mixed
    {
        if (!is_array($value)) {
            return $value;
        }
        if (!array_is_list($value)) {
            ksort($value);
        }
        foreach ($value as $k => $v) {
            $value[$k] = self::ksortRecursive($v);
        }
        return $value;
    }
}
```

---

## 3. Node.js 22+ (`node:crypto` Nativo — Zero Dependências Externas!)

```javascript
import crypto from 'node:crypto';

const b64url = (buf) => Buffer.from(buf).toString('base64url');

/**
 * Assina requisicao/resposta Open Finance Brasil em JWS Compact Serialization (PS256 / BRSeal).
 */
export function signOfbJwsPs256({ privateKeyPem, kid, issOrgId, aud, data }) {
  const header = { alg: 'PS256', kid, typ: 'JWT' };
  const payload = {
    iss: issOrgId,
    aud,
    jti: crypto.randomUUID(),
    iat: Math.floor(Date.now() / 1000),
    data,
  };
  const signingInput = `${b64url(JSON.stringify(header))}.${b64url(JSON.stringify(payload))}`;
  const signature = crypto.sign('sha256', Buffer.from(signingInput, 'ascii'), {
    key: privateKeyPem,
    padding: crypto.constants.RSA_PKCS1_PSS_PADDING,
    saltLength: 32,
  });
  return `${signingInput}.${b64url(signature)}`;
}

/**
 * Verifica assinatura JWS PS256, jti unico por 24h (86400s) e tolerancia iat +-60s.
 */
export function verifyOfbJwsPs256({ jws, publicKeyPem, expectedIss, expectedAud, jtiSet24h }) {
  const parts = String(jws).split('.');
  if (parts.length !== 3) return { ok: false, status: 400, code: 'BAD_SIGNATURE' };

  const [h64, p64, s64] = parts;
  let header, claims;
  try {
    header = JSON.parse(Buffer.from(h64, 'base64url').toString('utf8'));
    claims = JSON.parse(Buffer.from(p64, 'base64url').toString('utf8'));
  } catch {
    return { ok: false, status: 400, code: 'BAD_SIGNATURE' };
  }

  if (header.alg !== 'PS256' || header.typ !== 'JWT' || !header.kid) {
    return { ok: false, status: 400, code: 'BAD_SIGNATURE' };
  }

  const validSig = crypto.verify(
    'sha256',
    Buffer.from(`${h64}.${p64}`, 'ascii'),
    {
      key: publicKeyPem,
      padding: crypto.constants.RSA_PKCS1_PSS_PADDING,
      saltLength: 32,
    },
    Buffer.from(s64, 'base64url')
  );
  if (!validSig) return { ok: false, status: 400, code: 'BAD_SIGNATURE' };

  const now = Math.floor(Date.now() / 1000);
  if (claims.iss !== expectedIss) return { ok: false, status: 403, code: 'FORBIDDEN_ISS' };
  if (claims.aud !== expectedAud || Math.abs(now - Number(claims.iat)) > 60) {
    return { ok: false, status: 400, code: 'BAD_SIGNATURE' };
  }
  if (!claims.jti || jtiSet24h.has(claims.jti)) {
    return { ok: false, status: 403, code: 'JTI_REPLAY' };
  }
  jtiSet24h.add(claims.jti);
  return { ok: true, status: 200, claims };
}
```

---

## 4. Rust 2021+ (`std` para Controle Anti-Replay `jti`, Idempotência & Webhook `v1.3.0`)

```rust
use std::collections::HashMap;

#[derive(Clone, Debug)]
pub struct IdempEntry {
    pub data_hash: String,
    pub created_at_unix: i64,
    pub http_status: u16,
    pub response_jws: String,
}

pub struct OfbSecurityGuard {
    jti_seen_until: HashMap<(String, String), i64>,
    idemp_ledger: HashMap<(String, String), IdempEntry>,
}

impl OfbSecurityGuard {
    pub fn new() -> Self {
        Self {
            jti_seen_until: HashMap::new(),
            idemp_ledger: HashMap::new(),
        }
    }

    /// Valida iat (+-60s) e anti-replay jti por clientId durante 86.400s (24h) ANTES da idempotencia.
    pub fn check_jwt_temporal_and_jti(
        &mut self,
        client_id: &str,
        jti: &str,
        iat: i64,
        now_unix: i64,
    ) -> Result<(), (u16, &'static str)> {
        if (now_unix - iat).abs() > 60 {
            return Err((400, "BAD_SIGNATURE"));
        }
        let key = (client_id.to_string(), jti.to_string());
        if let Some(&expires_at) = self.jti_seen_until.get(&key) {
            if now_unix < expires_at {
                return Err((403, "FORBIDDEN_JTI_REPLAY"));
            }
        }
        self.jti_seen_until.insert(key, now_unix + 86_400);
        Ok(())
    }

    /// Verifica x-idempotency-key no escopo do endpoint (24h).
    pub fn check_idempotency(
        &self,
        endpoint: &str,
        idempotency_key: &str,
        canonical_data_hash: &str,
        now_unix: i64,
    ) -> Result<Option<IdempEntry>, (u16, &'static str)> {
        let key = (endpoint.to_string(), idempotency_key.to_string());
        if let Some(entry) = self.idemp_ledger.get(&key) {
            if now_unix - entry.created_at_unix < 86_400 {
                if entry.data_hash != canonical_data_hash {
                    return Err((422, "ERRO_IDEMPOTENCIA"));
                }
                return Ok(Some(entry.clone()));
            }
        }
        Ok(None)
    }

    pub fn store_idempotency(&mut self, endpoint: &str, idempotency_key: &str, entry: IdempEntry) {
        if entry.http_status == 201 || entry.http_status == 422 {
            self.idemp_ledger
                .insert((endpoint.to_string(), idempotency_key.to_string()), entry);
        }
    }
}
```

---

## 5. Go 1.22+ (Biblioteca Padrão `crypto/rsa` `SignPSS`/`VerifyPSS` — Zero Deps!)

```go
package openfinancebr

import (
	"crypto"
	"crypto/rand"
	"crypto/rsa"
	"crypto/sha256"
	"encoding/base64"
	"encoding/json"
	"errors"
	"fmt"
	"math"
	"strings"
	"time"
)

type JoseHeader struct {
	Alg string `json:"alg"`
	Kid string `json:"kid"`
	Typ string `json:"typ"`
}

type OfbClaims struct {
	Iss  string          `json:"iss"`
	Aud  string          `json:"aud"`
	Jti  string          `json:"jti"`
	Iat  int64           `json:"iat"`
	Data json.RawMessage `json:"data"`
}

// SignOfbJwsPS256 assina payload Open Finance (application/jwt) com RSA-PSS SHA-256 usando apenas stdlib.
func SignOfbJwsPS256(priv *rsa.PrivateKey, kid, issOrgID, aud, jtiUUID string, data any) (string, error) {
	hdrBytes, err := json.Marshal(JoseHeader{Alg: "PS256", Kid: kid, Typ: "JWT"})
	if err != nil {
		return "", err
	}
	rawData, err := json.Marshal(data)
	if err != nil {
		return "", err
	}
	claimsBytes, err := json.Marshal(OfbClaims{
		Iss:  issOrgID,
		Aud:  aud,
		Jti:  jtiUUID,
		Iat:  time.Now().UTC().Unix(),
		Data: rawData,
	})
	if err != nil {
		return "", err
	}

	b64 := base64.RawURLEncoding
	signingInput := b64.EncodeToString(hdrBytes) + "." + b64.EncodeToString(claimsBytes)
	digest := sha256.Sum256([]byte(signingInput))

	sig, err := rsa.SignPSS(rand.Reader, priv, crypto.SHA256, digest[:], &rsa.PSSOptions{
		SaltLength: rsa.PSSSaltLengthEqualsHash,
		Hash:       crypto.SHA256,
	})
	if err != nil {
		return "", err
	}
	return signingInput + "." + b64.EncodeToString(sig), nil
}

// VerifyOfbJwsPS256 valida assinatura PS256, iss, aud e tolerancia iat +-60s.
func VerifyOfbJwsPS256(jws string, pub *rsa.PublicKey, expectedIss, expectedAud string) (*OfbClaims, int, error) {
	parts := strings.Split(jws, ".")
	if len(parts) != 3 {
		return nil, 400, errors.New("BAD_SIGNATURE")
	}
	b64 := base64.RawURLEncoding
	hdrBytes, err1 := b64.DecodeString(parts[0])
	payBytes, err2 := b64.DecodeString(parts[1])
	sigBytes, err3 := b64.DecodeString(parts[2])
	if err1 != nil || err2 != nil || err3 != nil {
		return nil, 400, errors.New("BAD_SIGNATURE")
	}

	var hdr JoseHeader
	if err := json.Unmarshal(hdrBytes, &hdr); err != nil || hdr.Alg != "PS256" || hdr.Typ != "JWT" || hdr.Kid == "" {
		return nil, 400, errors.New("BAD_SIGNATURE")
	}

	digest := sha256.Sum256([]byte(parts[0] + "." + parts[1]))
	if err := rsa.VerifyPSS(pub, crypto.SHA256, digest[:], sigBytes, &rsa.PSSOptions{
		SaltLength: rsa.PSSSaltLengthEqualsHash,
		Hash:       crypto.SHA256,
	}); err != nil {
		return nil, 400, fmt.Errorf("BAD_SIGNATURE: %w", err)
	}

	var claims OfbClaims
	if err := json.Unmarshal(payBytes, &claims); err != nil {
		return nil, 400, errors.New("BAD_SIGNATURE")
	}
	if claims.Iss != expectedIss {
		return nil, 403, errors.New("FORBIDDEN_ISS")
	}
	now := time.Now().UTC().Unix()
	if claims.Aud != expectedAud || math.Abs(float64(now-claims.Iat)) > 60 {
		return nil, 400, errors.New("BAD_SIGNATURE")
	}
	return &claims, 200, nil
}
```
