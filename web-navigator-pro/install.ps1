#!/usr/bin/env pwsh
$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$Installer = Join-Path $ScriptDir "scripts\install.py"
$DryRun = $args -contains "--dry-run"

function Test-RealPython {
    param([string]$Exe, [string[]]$PrefixArgs = @())
    if (-not $Exe) { return $false }
    try {
        $ver = & $Exe @PrefixArgs -c "import sys; print(sys.version_info[0])" 2>$null
        return ($LASTEXITCODE -eq 0 -and "$ver".Trim() -eq "3")
    } catch {
        return $false
    }
}

function Find-Python {
    foreach ($cmdName in @("python", "python3")) {
        $cmd = Get-Command $cmdName -ErrorAction SilentlyContinue
        if ($cmd -and ($cmd.Source -notlike "*\Microsoft\WindowsApps\*") -and (Test-RealPython $cmd.Source)) {
            return @{ Exe = $cmd.Source; Args = @() }
        }
    }
    $pyLauncher = Get-Command py -ErrorAction SilentlyContinue
    if ($pyLauncher -and (Test-RealPython $pyLauncher.Source @("-3"))) {
        return @{ Exe = $pyLauncher.Source; Args = @("-3") }
    }
    $localDirs = Get-ChildItem -Path "$env:LocalAppData\Programs\Python\Python3*" -Directory -ErrorAction SilentlyContinue | Sort-Object Name -Descending
    foreach ($d in $localDirs) {
        $candidate = Join-Path $d.FullName "python.exe"
        if ((Test-Path $candidate) -and (Test-RealPython $candidate)) {
            return @{ Exe = $candidate; Args = @() }
        }
    }
    return $null
}

function Refresh-EnvPath {
    $machine = [System.Environment]::GetEnvironmentVariable("Path", "Machine")
    $user = [System.Environment]::GetEnvironmentVariable("Path", "User")
    $env:Path = "$user;$machine"
}

$pyInfo = Find-Python
if (-not $pyInfo) {
    if ($DryRun) {
        Write-Host "[dry-run] Python 3 nao encontrado; seria instalado automaticamente (winget/choco/scoop/python.org)."
        exit 0
    }
    Write-Host "Python 3 nao encontrado. Iniciando instalacao automatica..."
    $installed = $false

    $winget = Get-Command winget -ErrorAction SilentlyContinue
    if ($winget -and -not $installed) {
        Write-Host "Tentando instalar Python 3.12 via winget..."
        & $winget.Source install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements --silent
        if ($LASTEXITCODE -eq 0) { $installed = $true }
    }

    if (-not $installed) {
        $choco = Get-Command choco -ErrorAction SilentlyContinue
        if ($choco) {
            Write-Host "Tentando instalar Python 3.12 via Chocolatey..."
            & $choco.Source install python312 -y
            if ($LASTEXITCODE -eq 0) { $installed = $true }
        }
    }

    if (-not $installed) {
        $scoop = Get-Command scoop -ErrorAction SilentlyContinue
        if ($scoop) {
            Write-Host "Tentando instalar Python via Scoop..."
            & $scoop.Source install python
            if ($LASTEXITCODE -eq 0) { $installed = $true }
        }
    }

    if (-not $installed) {
        $tmpSetup = Join-Path $env:TEMP "python-3.12.8-amd64.exe"
        Write-Host "Baixando instalador oficial do Python 3.12.8..."
        Invoke-WebRequest -Uri "https://www.python.org/ftp/python/3.12.8/python-3.12.8-amd64.exe" -OutFile $tmpSetup
        Start-Process -FilePath $tmpSetup -ArgumentList "/quiet InstallAllUsers=0 PrependPath=1 Include_pip=1" -Wait -NoNewWindow
        Remove-Item $tmpSetup -Force -ErrorAction SilentlyContinue
    }

    Refresh-EnvPath
    $pyInfo = Find-Python
    if (-not $pyInfo) {
        Write-Error "Falha ao localizar Python 3 apos instalacao automatica. Reinicie o terminal ou instale manualmente em https://www.python.org/downloads/."
        exit 1
    }
}

$pyArgs = @() + $pyInfo.Args + @($Installer) + $args
& $pyInfo.Exe @pyArgs
exit $LASTEXITCODE
