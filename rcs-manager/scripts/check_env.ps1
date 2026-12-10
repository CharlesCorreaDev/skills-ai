param([switch]$Help)
if ($Help) {
  Write-Host "Uso: powershell -ExecutionPolicy Bypass -File scripts/check_env.ps1"
  exit 0
}
Write-Host "== RCS Manager: Verificacao de Ambiente (Windows) =="
foreach ($t in @("node", "npm")) {
  $cmd = Get-Command $t -ErrorAction SilentlyContinue
  if ($cmd) { Write-Host "OK   $t -> $($cmd.Source)" } else { Write-Host "MISS $t -> OBRIGATORIO" }
}
foreach ($v in @("RBM_AGENT_ID", "RBM_ACCESS_TOKEN", "RBM_REGION")) {
  $val = [Environment]::GetEnvironmentVariable($v)
  $st = if ([string]::IsNullOrWhiteSpace($val)) { "nao definida" } else { "DEFINIDA (oculta)" }
  Write-Host ("  {0,-18} : {1}" -f $v, $st)
}
