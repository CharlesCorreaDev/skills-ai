param([switch]$Help)
if ($Help) {
  Write-Host "Uso: powershell -ExecutionPolicy Bypass -File scripts/check_env.ps1"
  exit 0
}
Write-Host "== SSH Master: Verificacao de Ambiente (Windows) =="
foreach ($t in @("ssh", "scp", "sftp", "ssh-keygen", "ssh-agent", "ssh-keyscan", "cloudflared", "node", "npm")) {
  $cmd = Get-Command $t -ErrorAction SilentlyContinue
  if ($cmd) { Write-Host ("OK   {0,-12} -> {1}" -f $t, $cmd.Source) } else { Write-Host ("MISS {0,-12} -> nao encontrado" -f $t) }
}
