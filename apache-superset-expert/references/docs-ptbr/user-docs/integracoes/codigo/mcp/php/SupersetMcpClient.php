<?php
/**
 * Cliente do MCP server do Superset em PHP puro (curl + JSON-RPC 2.0 sobre Streamable HTTP).
 *
 *   SUPERSET_MCP_URL=http://localhost:5008/mcp SUPERSET_MCP_TOKEN=<api key> php SupersetMcpClient.php
 *
 * Requer ext-curl e ext-json (PHP 8.1+).
 */
declare(strict_types=1);

final class SupersetMcpClient
{
    private const PROTOCOL_VERSION = '2025-06-18';
    private int $nextId = 1;
    private ?string $sessionId = null;

    public function __construct(
        private string $url,
        private ?string $token = null,
        private int $timeout = 60,
    ) {}

    /** Faz o handshake MCP (initialize + notifications/initialized). */
    public function initialize(): array
    {
        $result = $this->rpc('initialize', [
            'protocolVersion' => self::PROTOCOL_VERSION,
            'capabilities'    => new stdClass(),
            'clientInfo'      => ['name' => 'exemplo-php', 'version' => '1.0'],
        ]);
        $this->post(['jsonrpc' => '2.0', 'method' => 'notifications/initialized']);
        return $result;
    }

    /** Lista todas as ferramentas (segue nextCursor). */
    public function listTools(): array
    {
        $tools = [];
        $cursor = null;
        do {
            $res = $this->rpc('tools/list', $cursor ? ['cursor' => $cursor] : new stdClass());
            $tools = array_merge($tools, $res['tools'] ?? []);
            $cursor = $res['nextCursor'] ?? null;
        } while ($cursor);
        return $tools;
    }

    /** Chama uma ferramenta e devolve structuredContent ou o texto decodificado. */
    public function call(string $name, array $arguments = []): mixed
    {
        $res = $this->rpc('tools/call', [
            'name'      => $name,
            'arguments' => $arguments ?: new stdClass(),
        ]);
        if (!empty($res['isError'])) {
            throw new RuntimeException("$name falhou: " . json_encode($res['content'] ?? null));
        }
        if (isset($res['structuredContent'])) {
            return $res['structuredContent'];
        }
        $text = implode('', array_map(fn($c) => $c['text'] ?? '', $res['content'] ?? []));
        $decoded = json_decode($text, true);
        return json_last_error() === JSON_ERROR_NONE ? $decoded : $text;
    }

    private function rpc(string $method, array|stdClass $params): array
    {
        $id = $this->nextId++;
        $resp = $this->post(['jsonrpc' => '2.0', 'id' => $id, 'method' => $method, 'params' => $params]);
        if (isset($resp['error'])) {
            throw new RuntimeException("JSON-RPC {$resp['error']['code']}: {$resp['error']['message']}");
        }
        return $resp['result'];
    }

    private function post(array $payload): ?array
    {
        $headers = [
            'Content-Type: application/json',
            'Accept: application/json, text/event-stream',
        ];
        if ($this->token) {
            $headers[] = 'Authorization: Bearer ' . $this->token;
        }
        if ($this->sessionId) {
            $headers[] = 'Mcp-Session-Id: ' . $this->sessionId;
        }
        $respHeaders = [];
        $ch = curl_init($this->url);
        curl_setopt_array($ch, [
            CURLOPT_POST           => true,
            CURLOPT_POSTFIELDS     => json_encode($payload),
            CURLOPT_HTTPHEADER     => $headers,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT        => $this->timeout,
            CURLOPT_HEADERFUNCTION => function ($ch, $line) use (&$respHeaders) {
                $parts = explode(':', $line, 2);
                if (count($parts) === 2) {
                    $respHeaders[strtolower(trim($parts[0]))] = trim($parts[1]);
                }
                return strlen($line);
            },
        ]);
        $body = curl_exec($ch);
        if ($body === false) {
            throw new RuntimeException('curl: ' . curl_error($ch));
        }
        $status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        curl_close($ch);

        if ($status === 401) {
            throw new RuntimeException('401: token ausente ou inválido');
        }
        if ($status >= 400) {
            throw new RuntimeException("HTTP $status: $body");
        }
        if (isset($respHeaders['mcp-session-id'])) {
            $this->sessionId = $respHeaders['mcp-session-id'];
        }
        if ($status === 202 || $body === '') {
            return null; // notificação: sem corpo
        }
        if (str_starts_with($respHeaders['content-type'] ?? '', 'text/event-stream')) {
            return $this->parseSse($body, $payload['id'] ?? null);
        }
        return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
    }

    /** Extrai do stream SSE a mensagem JSON-RPC com o id esperado. */
    private function parseSse(string $body, ?int $id): array
    {
        $data = [];
        foreach (array_merge(preg_split('/\r?\n/', $body), ['']) as $line) {
            if (str_starts_with($line, 'data:')) {
                $data[] = ltrim(substr($line, 5));
            } elseif ($line === '' && $data) {
                $msg = json_decode(implode("\n", $data), true);
                $data = [];
                if (($msg['id'] ?? null) === $id) {
                    return $msg;
                }
            }
        }
        throw new RuntimeException('Resposta SSE sem a mensagem esperada');
    }
}

// ---- exemplo de uso -------------------------------------------------------
if (PHP_SAPI === 'cli' && realpath($argv[0]) === __FILE__) {
    $mcp = new SupersetMcpClient(
        getenv('SUPERSET_MCP_URL') ?: 'http://localhost:5008/mcp',
        getenv('SUPERSET_MCP_TOKEN') ?: null,
    );
    $info = $mcp->initialize();
    echo 'servidor: ', $info['serverInfo']['name'] ?? '?', PHP_EOL;
    echo 'ferramentas: ', implode(', ', array_slice(array_column($mcp->listTools(), 'name'), 0, 10)), PHP_EOL;
    echo 'health_check -> ', json_encode($mcp->call('health_check')), PHP_EOL;

    // Os parâmetros das ferramentas do Superset vão dentro de "request"
    $dash = $mcp->call('list_dashboards', ['request' => ['page' => 1, 'page_size' => 5]]);
    foreach ($dash['dashboards'] ?? [] as $d) {
        echo "  #{$d['id']} {$d['dashboard_title']}", PHP_EOL;
    }
    $sql = $mcp->call('execute_sql', ['request' => ['database_id' => 1, 'sql' => 'SELECT 1']]);
    echo 'execute_sql -> ', json_encode($sql['rows'] ?? $sql), PHP_EOL;
}
