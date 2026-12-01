# Exemplos Poliglotas (Python, PHP, Node.js, Rust e Go)

> *Implementações idiomáticas sem dependências externas obrigatórias, estritamente aderentes às normas vigentes:* **Fator de Vencimento Pós-22/02/2025 (`1000..9999`)**, **CNPJ Alfanumérico (IN RFB 2.229/2024)**, **Código de Barras (44) → Linha Digitável (47)**, **BR Code Pix (EMV + CRC16-CCITT-FALSE)** e **Tradutor Declarativo de Retorno CNAB**.

---

## 1. Python 3.12+

```python
from datetime import date
import re

BASE_DATE = date(1997, 10, 7)


def fator_vencimento(vencimento: date | None) -> str:
    """Calcula fator de vencimento vigente (reset para 1000 em 2025-02-22)."""
    if vencimento is None:
        return "0000"
    dias = (vencimento - BASE_DATE).days
    if dias < 0:
        raise ValueError("Data anterior a 1997-10-07")
    resto = dias % 9000
    fator = resto if resto >= 1000 else resto + 9000
    return f"{fator:04d}"


def validar_cnpj_alfa(cnpj: str) -> bool:
    """Valida CNPJ numerico ou alfanumerico (IN RFB 2.229/2024: ord(c) - 48)."""
    limpo = re.sub(r"[^A-Z0-9]", "", cnpj.upper())
    if not re.fullmatch(r"[A-Z0-9]{12}[0-9]{2}", limpo):
        return False
    if len(set(limpo)) == 1:
        return False

    def calc_dv(base: str, pesos: list[int]) -> int:
        soma = sum((ord(ch) - 48) * p for ch, p in zip(base, pesos))
        resto = soma % 11
        return 0 if resto < 2 else 11 - resto

    dv1 = calc_dv(limpo[:12], [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2])
    dv2 = calc_dv(limpo[:12] + str(dv1), [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2])
    return limpo[12:] == f"{dv1}{dv2}"


def modulo10(numero: str) -> int:
    soma, mult = 0, 2
    for ch in reversed(numero):
        prod = int(ch) * mult
        soma += (prod // 10) + (prod % 10)
        mult = 1 if mult == 2 else 2
    resto = soma % 10
    return 0 if resto == 0 else 10 - resto


def modulo11_codigo_barras(sem_dv: str) -> int:
    soma, peso = 0, 2
    for ch in reversed(sem_dv):
        soma += int(ch) * peso
        peso = 2 if peso == 9 else peso + 1
    dv = 11 - (soma % 11)
    return 1 if dv in (0, 1, 10, 11) else dv


def codigo_barras_para_linha_digitavel(bar44: str) -> str:
    assert len(bar44) == 44 and bar44.isdigit()
    c1 = bar44[0:4] + bar44[19:24]
    c2 = bar44[24:34]
    c3 = bar44[34:44]
    f1 = f"{c1}{modulo10(c1)}"
    f2 = f"{c2}{modulo10(c2)}"
    f3 = f"{c3}{modulo10(c3)}"
    return f"{f1[:5]}.{f1[5:]} {f2[:5]}.{f2[5:]} {f3[:5]}.{f3[5:]} {bar44[4]} {bar44[5:19]}"


def crc16_ccitt_false(payload: str) -> str:
    crc = 0xFFFF
    for byte in payload.encode("utf-8"):
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if (crc & 0x8000) else (crc << 1) & 0xFFFF
    return f"{crc:04X}"


def tlv(tag: str, valor: str) -> str:
    return f"{tag}{len(valor):02d}{valor}"


def gerar_brcode_pix(chave_ou_url: str, nome: str, cidade: str, valor: str = "", txid: str = "***", dinamico: bool = False) -> str:
    mai = tlv("00", "br.gov.bcb.pix") + tlv("25" if dinamico else "01", chave_ou_url)
    partes = [
        tlv("00", "01"),
        tlv("01", "12" if dinamico else "11"),
        tlv("26", mai),
        tlv("52", "0000"),
        tlv("53", "986"),
        tlv("54", valor) if valor else "",
        tlv("58", "BR"),
        tlv("59", nome[:25]),
        tlv("60", cidade[:15]),
        tlv("62", tlv("05", txid[:25] or "***")),
    ]
    sem_crc = "".join(partes) + "6304"
    return sem_crc + crc16_ccitt_false(sem_crc)


def traduzir_ocorrencia(mapa_oc: dict, mapa_mot: dict, codigo_oc: str, raw_motivos: str = "") -> dict:
    oc = mapa_oc.get(codigo_oc)
    if not oc:
        return {
            "evento_canonico": "OCORRENCIA_DESCONHECIDA",
            "impacto_status": None,
            "gera_movimento_financeiro": False,
            "ocorrencia": {"codigo": codigo_oc, "descricao": "Ocorrencia nao mapeada"},
            "motivos": [],
        }
    motivos = []
    for i in range(0, len(raw_motivos), 2):
        sub = raw_motivos[i:i + 2].strip()
        if not sub or sub == "00":
            continue
        m = mapa_mot.get((codigo_oc, sub))
        motivos.append(m or {
            "codigo": sub,
            "categoria_motivo": "OUTROS",
            "acao_sugerida": "REVISAO_MANUAL",
            "descricao": "Motivo nao mapeado no dicionario",
        })
    return {
        "evento_canonico": oc["evento_canonico"],
        "impacto_status": oc["impacto_status_titulo"],
        "gera_movimento_financeiro": oc["gera_movimento_financeiro"],
        "ocorrencia": {"codigo": codigo_oc, "descricao": oc["descricao_oficial"]},
        "motivos": motivos,
    }
```

---

## 2. PHP 8.4+

```php
<?php
declare(strict_types=1);

final class PagamentosBr
{
    public static function fatorVencimento(?DateTimeInterface $vencimento): string
    {
        if ($vencimento === null) {
            return '0000';
        }
        $base = new DateTimeImmutable('1997-10-07 00:00:00', $vencimento->getTimezone());
        $dias = (int) $base->diff($vencimento)->format('%r%a');
        if ($dias < 0) {
            throw new InvalidArgumentException('Data anterior a 1997-10-07.');
        }
        $resto = $dias % 9000;
        $fator = $resto >= 1000 ? $resto : $resto + 9000;
        return str_pad((string) $fator, 4, '0', STR_PAD_LEFT);
    }

    public static function validarCnpjAlfa(string $cnpj): bool
    {
        $limpo = preg_replace('/[^A-Z0-9]/', '', strtoupper($cnpj)) ?? '';
        if (!preg_match('/^[A-Z0-9]{12}[0-9]{2}$/', $limpo)) {
            return false;
        }
        if (count(array_unique(str_split($limpo))) === 1) {
            return false;
        }
        $calcDv = static function (string $base, array $pesos): int {
            $soma = 0;
            foreach ($pesos as $i => $peso) {
                $soma += (ord($base[$i]) - 48) * $peso;
            }
            $resto = $soma % 11;
            return $resto < 2 ? 0 : 11 - $resto;
        };
        $base12 = substr($limpo, 0, 12);
        $dv1 = $calcDv($base12, [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
        $dv2 = $calcDv($base12 . $dv1, [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
        return substr($limpo, 12, 2) === "{$dv1}{$dv2}";
    }

    public static function modulo10(string $num): int
    {
        $soma = 0;
        $mult = 2;
        for ($i = strlen($num) - 1; $i >= 0; $i--) {
            $prod = ((int) $num[$i]) * $mult;
            $soma += intdiv($prod, 10) + ($prod % 10);
            $mult = ($mult === 2) ? 1 : 2;
        }
        $resto = $soma % 10;
        return $resto === 0 ? 0 : 10 - $resto;
    }

    public static function modulo11CodigoBarras(string $semDv43): int
    {
        $soma = 0;
        $peso = 2;
        for ($i = strlen($semDv43) - 1; $i >= 0; $i--) {
            $soma += ((int) $semDv43[$i]) * $peso;
            $peso = ($peso === 9) ? 2 : $peso + 1;
        }
        $dv = 11 - ($soma % 11);
        return in_array($dv, [0, 1, 10, 11], true) ? 1 : $dv;
    }

    public static function codigoBarrasParaLinhaDigitavel(string $bar44): string
    {
        $c1 = substr($bar44, 0, 4) . substr($bar44, 19, 5);
        $c2 = substr($bar44, 24, 10);
        $c3 = substr($bar44, 34, 10);
        $f1 = $c1 . self::modulo10($c1);
        $f2 = $c2 . self::modulo10($c2);
        $f3 = $c3 . self::modulo10($c3);
        return sprintf(
            '%s.%s %s.%s %s.%s %s %s',
            substr($f1, 0, 5), substr($f1, 5),
            substr($f2, 0, 5), substr($f2, 5),
            substr($f3, 0, 5), substr($f3, 5),
            $bar44[4],
            substr($bar44, 5, 14)
        );
    }

    public static function crc16CcittFalse(string $payload): string
    {
        $crc = 0xFFFF;
        $len = strlen($payload);
        for ($i = 0; $i < $len; $i++) {
            $crc ^= (ord($payload[$i]) << 8);
            for ($b = 0; $b < 8; $b++) {
                $crc = ($crc & 0x8000) ? ((($crc << 1) ^ 0x1021) & 0xFFFF) : (($crc << 1) & 0xFFFF);
            }
        }
        return strtoupper(str_pad(dechex($crc), 4, '0', STR_PAD_LEFT));
    }

    public static function traduzirOcorrencia(
        array $mapaOcorrencias,
        array $mapaMotivos,
        string $codigoOcorrencia,
        string $rawMotivos = ''
    ): array {
        $oc = $mapaOcorrencias[$codigoOcorrencia] ?? null;
        if ($oc === null) {
            return [
                'evento_canonico' => 'OCORRENCIA_DESCONHECIDA',
                'impacto_status' => null,
                'gera_movimento_financeiro' => false,
                'ocorrencia' => ['codigo' => $codigoOcorrencia, 'descricao' => 'Ocorrencia nao mapeada'],
                'motivos' => [],
            ];
        }

        $motivos = [];
        if ($rawMotivos !== '') {
            foreach (str_split($rawMotivos, 2) as $sub) {
                $sub = trim($sub);
                if ($sub === '' || $sub === '00') {
                    continue;
                }
                $motivos[] = $mapaMotivos[$codigoOcorrencia][$sub] ?? [
                    'codigo' => $sub,
                    'categoria' => 'OUTROS',
                    'acao_sugerida' => 'REVISAO_MANUAL',
                    'descricao' => 'Motivo nao mapeado no dicionario',
                ];
            }
        }

        return [
            'evento_canonico' => $oc['evento_canonico'],
            'impacto_status' => $oc['impacto_status_titulo'],
            'gera_movimento_financeiro' => (bool) $oc['gera_movimento_financeiro'],
            'ocorrencia' => ['codigo' => $codigoOcorrencia, 'descricao' => $oc['descricao_oficial']],
            'motivos' => $motivos,
        ];
    }
}
```

---

## 3. Node.js 22+ (ESM)

```javascript
export function fatorVencimento(dataIso /* YYYY-MM-DD */) {
  if (!dataIso) return '0000';
  const base = Date.UTC(1997, 9, 7);
  const [y, m, d] = dataIso.split('-').map(Number);
  const dias = Math.floor((Date.UTC(y, m - 1, d) - base) / 86_400_000);
  if (dias < 0) throw new RangeError('Data anterior a 1997-10-07');
  const resto = dias % 9000;
  const fator = resto >= 1000 ? resto : resto + 9000;
  return String(fator).padStart(4, '0');
}

export function validarCnpjAlfa(cnpj) {
  const limpo = cnpj.toUpperCase().replace(/[^A-Z0-9]/g, '');
  if (!/^[A-Z0-9]{12}[0-9]{2}$/.test(limpo) || new Set(limpo).size === 1) return false;
  const calcDv = (base, pesos) => {
    const soma = pesos.reduce((acc, p, i) => acc + (base.charCodeAt(i) - 48) * p, 0);
    const resto = soma % 11;
    return resto < 2 ? 0 : 11 - resto;
  };
  const dv1 = calcDv(limpo.slice(0, 12), [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
  const dv2 = calcDv(limpo.slice(0, 12) + dv1, [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
  return limpo.slice(12) === `${dv1}${dv2}`;
}

export function modulo10(num) {
  let soma = 0, mult = 2;
  for (let i = num.length - 1; i >= 0; i--) {
    const prod = Number(num[i]) * mult;
    soma += Math.floor(prod / 10) + (prod % 10);
    mult = mult === 2 ? 1 : 2;
  }
  const resto = soma % 10;
  return resto === 0 ? 0 : 10 - resto;
}

export function modulo11CodigoBarras(semDv43) {
  let soma = 0, peso = 2;
  for (let i = semDv43.length - 1; i >= 0; i--) {
    soma += Number(semDv43[i]) * peso;
    peso = peso === 9 ? 2 : peso + 1;
  }
  const dv = 11 - (soma % 11);
  return [0, 1, 10, 11].includes(dv) ? 1 : dv;
}

export function codigoBarrasParaLinhaDigitavel(bar44) {
  const c1 = bar44.slice(0, 4) + bar44.slice(19, 24);
  const c2 = bar44.slice(24, 34);
  const c3 = bar44.slice(34, 44);
  const f1 = c1 + modulo10(c1), f2 = c2 + modulo10(c2), f3 = c3 + modulo10(c3);
  return `${f1.slice(0, 5)}.${f1.slice(5)} ${f2.slice(0, 5)}.${f2.slice(5)} ${f3.slice(0, 5)}.${f3.slice(5)} ${bar44[4]} ${bar44.slice(5, 19)}`;
}

export function crc16CcittFalse(payload) {
  let crc = 0xFFFF;
  for (const byte of Buffer.from(payload, 'utf8')) {
    crc ^= byte << 8;
    for (let b = 0; b < 8; b++) {
      crc = (crc & 0x8000) ? (((crc << 1) ^ 0x1021) & 0xFFFF) : ((crc << 1) & 0xFFFF);
    }
  }
  return crc.toString(16).toUpperCase().padStart(4, '0');
}

export function traduzirOcorrencia(mapaOc, mapaMot, codigoOc, rawMotivos = '') {
  const oc = mapaOc.get(codigoOc);
  if (!oc) {
    return { evento_canonico: 'OCORRENCIA_DESCONHECIDA', impacto_status: null, motivos: [], codigo: codigoOc };
  }
  const motivos = [];
  for (let i = 0; i < rawMotivos.length; i += 2) {
    const sub = rawMotivos.slice(i, i + 2).trim();
    if (!sub || sub === '00') continue;
    motivos.push(mapaMot.get(`${codigoOc}:${sub}`) ?? {
      codigo: sub, categoria_motivo: 'OUTROS', acao_sugerida: 'REVISAO_MANUAL', descricao: 'Motivo nao mapeado',
    });
  }
  return { ...oc, ocorrencia: codigoOc, motivos };
}
```

---

## 4. Rust (2021+)

```rust
pub fn fator_vencimento_from_days(dias_desde_1997_10_07: i64) -> String {
    let resto = dias_desde_1997_10_07.rem_euclid(9000);
    let fator = if resto >= 1000 { resto } else { resto + 9000 };
    format!("{:04}", fator)
}

pub fn validar_cnpj_alfa(cnpj: &str) -> bool {
    let limpo: Vec<u8> = cnpj
        .bytes()
        .map(|b| b.to_ascii_uppercase())
        .filter(|b| b.is_ascii_alphanumeric())
        .collect();
    if limpo.len() != 14 || !limpo[12..].iter().all(|b| b.is_ascii_digit()) {
        return false;
    }
    if limpo.iter().all(|&b| b == limpo[0]) {
        return false;
    }
    let calc_dv = |base: &[u8], pesos: &[u32]| -> u8 {
        let soma: u32 = base.iter().zip(pesos).map(|(&b, &p)| ((b - 48) as u32) * p).sum();
        let resto = soma % 11;
        if resto < 2 { 0 } else { (11 - resto) as u8 }
    };
    let dv1 = calc_dv(&limpo[..12], &[5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
    let mut base13 = limpo[..12].to_vec();
    base13.push(dv1 + b'0');
    let dv2 = calc_dv(&base13, &[6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]);
    limpo[12] == dv1 + b'0' && limpo[13] == dv2 + b'0'
}

pub fn modulo10(num: &str) -> u32 {
    let (mut soma, mut mult) = (0u32, 2u32);
    for b in num.bytes().rev() {
        let prod = ((b - b'0') as u32) * mult;
        soma += (prod / 10) + (prod % 10);
        mult = if mult == 2 { 1 } else { 2 };
    }
    let resto = soma % 10;
    if resto == 0 { 0 } else { 10 - resto }
}

pub fn modulo11_codigo_barras(sem_dv43: &str) -> u32 {
    let (mut soma, mut peso) = (0u32, 2u32);
    for b in sem_dv43.bytes().rev() {
        soma += ((b - b'0') as u32) * peso;
        peso = if peso == 9 { 2 } else { peso + 1 };
    }
    let dv = 11 - (soma % 11);
    if matches!(dv, 0 | 1 | 10 | 11) { 1 } else { dv }
}

pub fn crc16_ccitt_false(payload: &str) -> String {
    let mut crc: u16 = 0xFFFF;
    for &byte in payload.as_bytes() {
        crc ^= (byte as u16) << 8;
        for _ in 0..8 {
            crc = if (crc & 0x8000) != 0 { (crc << 1) ^ 0x1021 } else { crc << 1 };
        }
    }
    format!("{:04X}", crc)
}
```

---

## 5. Go 1.22+

```go
package pagamentosbr

import (
	"fmt"
	"strings"
	"time"
)

func FatorVencimento(venc time.Time) string {
	base := time.Date(1997, 10, 7, 0, 0, 0, 0, time.UTC)
	v := time.Date(venc.Year(), venc.Month(), venc.Day(), 0, 0, 0, 0, time.UTC)
	dias := int(v.Sub(base).Hours() / 24)
	resto := dias % 9000
	if resto < 1000 {
		resto += 9000
	}
	return fmt.Sprintf("%04d", resto)
}

func ValidarCNPJAlfa(cnpj string) bool {
	var b strings.Builder
	for _, r := range strings.ToUpper(cnpj) {
		if (r >= '0' && r <= '9') || (r >= 'A' && r <= 'Z') {
			b.WriteRune(r)
		}
	}
	s := b.String()
	if len(s) != 14 || s[12] < '0' || s[12] > '9' || s[13] < '0' || s[13] > '9' {
		return false
	}
	calcDv := func(base string, pesos []int) int {
		soma := 0
		for i, p := range pesos {
			soma += int(base[i]-48) * p
		}
		resto := soma % 11
		if resto < 2 {
			return 0
		}
		return 11 - resto
	}
	dv1 := calcDv(s[:12], []int{5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2})
	dv2 := calcDv(s[:12]+fmt.Sprint(dv1), []int{6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2})
	return s[12:] == fmt.Sprintf("%d%d", dv1, dv2)
}

func Modulo10(num string) int {
	soma, mult := 0, 2
	for i := len(num) - 1; i >= 0; i-- {
		prod := int(num[i]-'0') * mult
		soma += (prod / 10) + (prod % 10)
		if mult == 2 {
			mult = 1
		} else {
			mult = 2
		}
	}
	if resto := soma % 10; resto != 0 {
		return 10 - resto
	}
	return 0
}

func Modulo11CodigoBarras(semDv43 string) int {
	soma, peso := 0, 2
	for i := len(semDv43) - 1; i >= 0; i-- {
		soma += int(semDv43[i]-'0') * peso
		if peso == 9 {
			peso = 2
		} else {
			peso++
		}
	}
	dv := 11 - (soma % 11)
	if dv == 0 || dv == 1 || dv == 10 || dv == 11 {
		return 1
	}
	return dv
}

func CRC16CCITTFalse(payload string) string {
	var crc uint16 = 0xFFFF
	for i := 0; i < len(payload); i++ {
		crc ^= uint16(payload[i]) << 8
		for b := 0; b < 8; b++ {
			if crc&0x8000 != 0 {
				crc = (crc << 1) ^ 0x1021
			} else {
				crc <<= 1
			}
		}
	}
	return fmt.Sprintf("%04X", crc)
}
```
