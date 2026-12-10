param([switch]$Help)
if ($Help) {
  Write-Host "Uso: powershell -ExecutionPolicy Bypass -File scripts/check_env.ps1"
  exit 0
}
Write-Host "== Dexter Architect: Verificacao de Ambiente (Windows) =="
foreach ($t in @("python", "node", "npm", "npx", "git", "gh")) {
  $cmd = Get-Command $t -ErrorAction SilentlyContinue
  if ($cmd) { Write-Host ("OK   {0,-8} -> {1}" -f $t, $cmd.Source) } else { Write-Host ("MISS {0,-8} -> nao encontrado" -f $t) }
}
$cpus = (Get-CimInstance Win32_Processor -ErrorAction SilentlyContinue | Measure-Object -Property NumberOfLogicalProcessors -Sum).Sum
if (-not $cpus -or $cpus -lt 1) { $cpus = [Environment]::ProcessorCount }
$osMem = (Get-CimInstance Win32_OperatingSystem -ErrorAction SilentlyContinue).TotalVisibleMemorySize
$ramMb = if ($osMem) { [math]::Floor($osMem / 1024) } else { 4096 }
$maxW = [math]::Max(1, [math]::Floor($cpus * 0.35))
$maxR = [math]::Max(512, [math]::Floor($ramMb * 0.35))
Write-Host "Hardware Cap (35%): logical_cpus=$cpus -> max_workers=$maxW | total_ram_mb=$ramMb -> max_ram_mb=$maxR"
