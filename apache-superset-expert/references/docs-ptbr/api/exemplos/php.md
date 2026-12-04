# Conectando à API do Superset com PHP

[← API](../README.md) · Outras linguagens: [Python](python.md) · [Node.js](nodejs.md) · [Go](go.md) · [Rust](rust.md)

## Requisitos

- PHP 8.1+ com as extensões `curl` e `json` (padrão na maioria das instalações)
- Nenhuma dependência do Composer

## Configuração

```bash
export SUPERSET_URL="https://superset.suaempresa.com.br"
export SUPERSET_USER="svc_integracao"
export SUPERSET_PASSWORD="********"
# ou: export SUPERSET_API_KEY="sst_..."
```

## O cliente

Arquivo: [`codigo/php/SupersetClient.php`](codigo/php/SupersetClient.php)

- Login JWT com `refresh: true`, refresh automático em `401` (ou API key)
- Cookie de sessão em arquivo temporário (`CURLOPT_COOKIEJAR`/`COOKIEFILE`) + `X-CSRFToken` e `Referer` em escritas
- `iterList()` é um *generator*: pagina sob demanda sem carregar tudo em memória

```php
<?php
/**
 * Cliente mínimo para a API REST do Apache Superset (PHP 8.1+, extensões curl e json).
 *
 * - Login JWT com refresh automático em 401, ou API key
 * - Cookie de sessão + token CSRF automáticos para POST/PUT/DELETE
 * - Paginação com o parâmetro `q` (JSON aceito pelo Flask-AppBuilder)
 *
 * Uso: SUPERSET_URL=... SUPERSET_USER=... SUPERSET_PASSWORD=... php SupersetClient.php
 */

declare(strict_types=1);

final class SupersetException extends RuntimeException
{
    public function __construct(public readonly int $status, public readonly string $body)
    {
        parent::__construct("HTTP {$status}: " . substr($body, 0, 500));
    }
}

final class SupersetClient
{
    private ?string $accessToken = null;
    private ?string $refreshToken = null;
    private ?string $csrfToken = null;
    private string $cookieFile;

    public function __construct(
        private string $baseUrl,
        private ?string $username = null,
        private ?string $password = null,
        private string $provider = 'db',
        private ?string $apiKey = null,
        private int $timeout = 60,
        private bool $verifySsl = true,
    ) {
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->cookieFile = tempnam(sys_get_temp_dir(), 'superset_cookies_');
        if ($apiKey) {
            $this->accessToken = $apiKey;
        } else {
            $this->login();
        }
    }

    public function __destruct()
    {
        @unlink($this->cookieFile);
    }

    // ---------- HTTP de baixo nível ----------
    /** @return array{0:int,1:string} */
    private function http(string $method, string $url, array $headers, ?string $body): array
    {
        $ch = curl_init($url);
        curl_setopt_array($ch, [
            CURLOPT_CUSTOMREQUEST  => $method,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER     => $headers,
            CURLOPT_TIMEOUT        => $this->timeout,
            CURLOPT_COOKIEJAR      => $this->cookieFile,   // grava o cookie "session"
            CURLOPT_COOKIEFILE     => $this->cookieFile,   // e o reenvia
            CURLOPT_SSL_VERIFYPEER => $this->verifySsl,
            CURLOPT_SSL_VERIFYHOST => $this->verifySsl ? 2 : 0,
        ]);
        if ($body !== null) {
            curl_setopt($ch, CURLOPT_POSTFIELDS, $body);
        }
        $resp = curl_exec($ch);
        if ($resp === false) {
            $err = curl_error($ch);
            curl_close($ch);
            throw new RuntimeException("Falha de rede: {$err}");
        }
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        curl_close($ch);
        return [$status, (string) $resp];
    }

    // ---------- autenticação ----------
    public function login(): void
    {
        [$status, $body] = $this->http('POST', "{$this->baseUrl}/api/v1/security/login",
            ['Content-Type: application/json'],
            json_encode([
                'username' => $this->username, 'password' => $this->password,
                'provider' => $this->provider, 'refresh' => true,
            ]));
        if ($status !== 200) {
            throw new SupersetException($status, $body);
        }
        $data = json_decode($body, true);
        $this->accessToken = $data['access_token'];
        $this->refreshToken = $data['refresh_token'] ?? null;
        $this->csrfToken = null;
    }

    private function refresh(): bool
    {
        if ($this->apiKey) {
            return false;
        }
        if ($this->refreshToken) {
            [$status, $body] = $this->http('POST', "{$this->baseUrl}/api/v1/security/refresh",
                ["Authorization: Bearer {$this->refreshToken}"], null);
            if ($status === 200) {
                $this->accessToken = json_decode($body, true)['access_token'];
                $this->csrfToken = null;
                return true;
            }
        }
        $this->login();
        return true;
    }

    private function ensureCsrf(): string
    {
        if ($this->csrfToken === null) {
            $this->csrfToken = $this->request('GET', '/api/v1/security/csrf_token/')['result'];
        }
        return $this->csrfToken;
    }

    // ---------- requisição genérica ----------
    public function request(string $method, string $path, array $params = [], mixed $json = null,
                            bool $raw = false, bool $retry = true): mixed
    {
        $method = strtoupper($method);
        $url = $this->baseUrl . $path . ($params ? '?' . http_build_query($params) : '');
        $headers = ["Authorization: Bearer {$this->accessToken}", 'Accept: application/json'];
        if (in_array($method, ['POST', 'PUT', 'PATCH', 'DELETE'], true)) {
            $headers[] = 'X-CSRFToken: ' . $this->ensureCsrf();
            $headers[] = "Referer: {$this->baseUrl}";
        }
        $body = null;
        if ($json !== null) {
            $headers[] = 'Content-Type: application/json';
            $body = json_encode($json, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
        }

        [$status, $resp] = $this->http($method, $url, $headers, $body);

        if ($status === 401 && $retry && $this->refresh()) {
            return $this->request($method, $path, $params, $json, $raw, false);
        }
        if ($status >= 400) {
            throw new SupersetException($status, $resp);
        }
        if ($raw) {
            return $resp;
        }
        return $resp === '' ? null : json_decode($resp, true, 512, JSON_THROW_ON_ERROR);
    }

    // ---------- helpers ----------
    public static function q(mixed $obj): string
    {
        // JSON é aceito no parâmetro `q`; Rison equivalente: (page:0,page_size:25)
        return json_encode($obj, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    }

    /** Itera por todas as páginas de GET /api/v1/{resource}/ */
    public function iterList(string $resource, array $filters = [], int $pageSize = 100, array $extra = []): Generator
    {
        for ($page = 0; ; $page++) {
            $query = ['page' => $page, 'page_size' => $pageSize] + $extra;
            if ($filters) {
                $query['filters'] = $filters;
            }
            $data = $this->request('GET', "/api/v1/{$resource}/", ['q' => self::q($query)]);
            yield from $data['result'];
            if (($page + 1) * $pageSize >= $data['count']) {
                break;
            }
        }
    }

    public function chartData(int $chartId): array
    {
        return $this->request('GET', "/api/v1/chart/{$chartId}/data/", ['format' => 'json']);
    }

    public function executeSql(int $databaseId, string $sql, ?string $schema = null, int $limit = 1000): array
    {
        $body = ['database_id' => $databaseId, 'sql' => $sql, 'runAsync' => false, 'queryLimit' => $limit];
        if ($schema !== null) {
            $body['schema'] = $schema;
        }
        return $this->request('POST', '/api/v1/sqllab/execute/', json: $body);
    }

    public function guestToken(string $embeddedUuid, ?string $rlsClause = null, string $username = 'convidado'): string
    {
        $body = [
            'user'      => ['username' => $username, 'first_name' => 'Convidado', 'last_name' => 'Embed'],
            'resources' => [['type' => 'dashboard', 'id' => $embeddedUuid]],
            'rls'       => $rlsClause ? [['clause' => $rlsClause]] : [],
        ];
        return $this->request('POST', '/api/v1/security/guest_token/', json: $body)['token'];
    }

    /** Retorna os bytes do ZIP de exportação. */
    public function exportDashboards(array $ids): string
    {
        return $this->request('GET', '/api/v1/dashboard/export/', ['q' => self::q($ids)], raw: true);
    }
}

// ---------- demonstração ----------
if (PHP_SAPI === 'cli' && realpath($argv[0] ?? '') === __FILE__) {
    $client = new SupersetClient(
        getenv('SUPERSET_URL') ?: 'http://localhost:8088',
        getenv('SUPERSET_USER') ?: 'admin',
        getenv('SUPERSET_PASSWORD') ?: 'admin',
        apiKey: getenv('SUPERSET_API_KEY') ?: null,
    );

    echo "== Dashboards com 'vendas' no título ==\n";
    foreach ($client->iterList('dashboard',
        [['col' => 'dashboard_title', 'opr' => 'ct', 'value' => 'vendas']], 2) as $d) {
        echo "  #{$d['id']}: {$d['dashboard_title']}\n";
    }

    echo "== Dados do gráfico 1 ==\n  ";
    echo json_encode($client->chartData(1)['result'][0]['data']), "\n";

    echo "== SQL Lab ==\n  ";
    echo json_encode($client->executeSql(1, 'SELECT 1 AS ok')['data']), "\n";

    echo "== Guest token ==\n  ";
    echo $client->guestToken('00000000-0000-0000-0000-000000000000', 'cliente_id = 123'), "\n";
}
```

## Exemplos de uso

```php
<?php
require __DIR__ . '/SupersetClient.php';

$sc = new SupersetClient(getenv('SUPERSET_URL'), getenv('SUPERSET_USER'), getenv('SUPERSET_PASSWORD'));

// 1) Listar datasets de um banco (filtro por relação)
foreach ($sc->iterList('dataset', [['col' => 'database', 'opr' => 'rel_o_m', 'value' => 1]]) as $ds) {
    echo "{$ds['id']} - {$ds['table_name']}\n";
}

// 2) Dados de um gráfico em CSV
file_put_contents('grafico.csv', $sc->request('GET', '/api/v1/chart/123/data/', ['format' => 'csv'], raw: true));

// 3) SQL Lab
$res = $sc->executeSql(1, 'SELECT uf, SUM(valor) total FROM vendas GROUP BY uf', 'public');
print_r($res['data']);

// 4) Atualizar um gráfico (PUT)
$sc->request('PUT', '/api/v1/chart/123', json: ['slice_name' => 'Vendas por UF']);

// 5) Exportar dashboards (ZIP)
file_put_contents('dashboards.zip', $sc->exportDashboards([1, 2, 3]));

// 6) Guest token para um portal em Laravel/Symfony (gerar no backend!)
$token = $sc->guestToken('uuid-do-embedded', "cliente_id = {$clienteId}");
// entregue $token ao frontend, que chama embedDashboard({ fetchGuestToken: () => token, ... })

// Tratamento de erro
try {
    $sc->request('GET', '/api/v1/dashboard/999999');
} catch (SupersetException $e) {
    error_log("{$e->status}: {$e->body}");
}
```

### Upload multipart (importação de ZIP)

O método `request()` envia JSON. Para importar um ZIP, use cURL diretamente reaproveitando o token e o CSRF — ou estenda a classe:

```php
$ch = curl_init(getenv('SUPERSET_URL') . '/api/v1/dashboard/import/');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => ["Authorization: Bearer {$token}", "X-CSRFToken: {$csrf}", 'Referer: ' . getenv('SUPERSET_URL')],
    CURLOPT_COOKIEFILE => $cookieFile,
    CURLOPT_POSTFIELDS => [
        'formData'  => new CURLFile('dashboards.zip', 'application/zip'),
        'overwrite' => 'true',
    ],
]);
$resp = curl_exec($ch);
```

## Dicas

- Em frameworks (Laravel, Symfony), registre o cliente como *singleton* para reaproveitar o token entre chamadas da mesma requisição; para workers longos, o refresh automático cuida da expiração.
- Se usar Guzzle, a lógica é idêntica: `GuzzleHttp\Client(['cookies' => true])`, header `Authorization`, e `X-CSRFToken` + `Referer` nas escritas.
- Referência completa: [../referencia/README.md](../referencia/README.md).
