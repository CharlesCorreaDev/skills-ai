param(
  [switch]$Help
)

if ($Help) {
  Write-Host "Uso: powershell -ExecutionPolicy Bypass -File scripts/check_env.ps1"
  Write-Host "Verifica Node.js, npm e os CLIs oficiais do Bitwarden (bw e bws)."
  exit 0
}

Write-Host "== Bitwarden Manager: Verificacao de Ambiente (Windows) =="
$tools = @("node", "npm", "bw", "bws")
foreach ($t in $tools) {
  $cmd = Get-Command $t -ErrorAction SilentlyContinue
  if ($cmd) {
    $ver = (& $t --version 2>$null | Select-Object -First 1)
    Write-Host ("OK   {0,-6} -> {1} ({2})" -f $t, $cmd.Source, $ver)
  } else {
    $req = if ($t -in @("node", "npm")) { "OBRIGATORIO" } else { "OPCIONAL" }
    Write-Host ("MISS {0,-6} -> nao encontrado ({1})" -f $t, $req)
  }
}

Write-Host ""
Write-Host "== Variaveis de Sessao (apenas presenca, sem exibir valores) =="
foreach ($v in @("BW_SESSION", "BWS_ACCESS_TOKEN", "BW_CLIENTID", "BW_CLIENTSECRET", "BITWARDEN_ALLOW_WRITE")) {
  $val = [Environment]::GetEnvironmentVariable($v)
  $status = if ([string]::IsNullOrWhiteSpace($val)) { "nao definida" } else { "DEFINIDA (oculta)" }
  Write-Host ("  {0,-22} : {1}" -f $v, $status)
}
