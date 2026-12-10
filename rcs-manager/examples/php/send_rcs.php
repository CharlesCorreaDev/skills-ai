<?php
declare(strict_types=1);

/**
 * Exemplo funcional de envio RCS (Google RBM API v1) em PHP 8.2+
 * Requer: RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.
 */

$agentId = getenv('RBM_AGENT_ID') ?: '';
$accessToken = getenv('RBM_ACCESS_TOKEN') ?: '';
$phone = $argv[1] ?? '+5551999999999';

if ($agentId === '' || $accessToken === '') {
    fwrite(STDERR, "Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.\n");
    exit(1);
}

function rbmRequest(string $method, string $url, string $token, ?array $body = null): array
{
    $ch = curl_init($url);
    if ($ch === false) {
        throw new RuntimeException('Falha ao inicializar cURL.');
    }
    $headers = [
        'Authorization: Bearer ' . $token,
        'Content-Type: application/json',
        'Accept: application/json',
    ];
    curl_setopt_array($ch, [
        CURLOPT_CUSTOMREQUEST => $method,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_HTTPHEADER => $headers,
        CURLOPT_CONNECTTIMEOUT => 10,
        CURLOPT_TIMEOUT => 20,
    ]);
    if ($body !== null) {
        $encoded = json_encode($body, JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR);
        curl_setopt($ch, CURLOPT_POSTFIELDS, $encoded);
    }
    $raw = curl_exec($ch);
    $status = curl_getinfo($ch, CURLINFO_HTTP_CODE);
    $err = curl_error($ch);
    curl_close($ch);

    if ($raw === false) {
        throw new RuntimeException("Erro cURL: {$err}");
    }
    $decoded = json_decode($raw, true);
    return ['status' => $status, 'body' => is_array($decoded) ? $decoded : ['raw' => $raw]];
}

function uuidv4(): string
{
    $data = random_bytes(16);
    $data[6] = chr((ord($data[6]) & 0x0f) | 0x40);
    $data[8] = chr((ord($data[8]) & 0x3f) | 0x80);
    return vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex($data), 4));
}

$encodedPhone = rawurlencode($phone);
$capUrl = "https://rcsbusinessmessaging.googleapis.com/v1/phones/{$encodedPhone}/capabilities?requestId=" . uuidv4() . "&agentId=" . rawurlencode($agentId);
$cap = rbmRequest('GET', $capUrl, $accessToken);

if ($cap['status'] !== 200 || empty($cap['body']['rbmEnabled'])) {
    echo "Aparelho {$phone} sem suporte RCS (HTTP {$cap['status']}). Acionar fallback SMS.\n";
    exit(0);
}

$msgUrl = "https://rcsbusinessmessaging.googleapis.com/v1/phones/{$encodedPhone}/agentMessages?messageId=" . uuidv4() . "&agentId=" . rawurlencode($agentId);
$payload = [
    'contentMessage' => [
        'richCard' => [
            'standaloneCard' => [
                'cardOrientation' => 'VERTICAL',
                'cardContent' => [
                    'title' => 'Pedido #4821 enviado',
                    'description' => 'Seu pedido saiu para entrega. Acompanhe pelo link abaixo.',
                    'media' => [
                        'height' => 'MEDIUM',
                        'contentInfo' => [
                            'fileUrl' => 'https://cdn.exemplo.com/entrega.png',
                            'forceRefresh' => false,
                        ],
                    ],
                    'suggestions' => [
                        [
                            'action' => [
                                'text' => 'Rastrear pedido',
                                'postbackData' => 'TRACK_4821',
                                'openUrlAction' => ['url' => 'https://loja.exemplo.com/rastreio/4821'],
                            ],
                        ],
                    ],
                ],
            ],
        ],
    ],
];

$res = rbmRequest('POST', $msgUrl, $accessToken, $payload);
echo "HTTP {$res['status']}\n" . json_encode($res['body'], JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) . "\n";
exit($res['status'] >= 200 && $res['status'] < 300 ? 0 : 1);
