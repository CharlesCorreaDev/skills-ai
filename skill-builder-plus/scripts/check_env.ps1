# Verifica dependências da skill-builder-plus (somente leitura; NÃO instala nada).
# Uso: powershell -File scripts/check_env.ps1 [-Need php,node,python] [-ProjectDir <pasta>]
param([string[]]$Need = @(), [string]$ProjectDir = (Get-Location).Path)

$tools = [ordered]@{
  python = @{ cmds=@('python','python3','py'); args='--version'; fase='scripts de scaffold/validação/manutenção'; req=$true;  win='winget install -e --id Python.Python.3.12'; mac='brew install python'; apt='sudo apt install -y python3' }
  git    = @{ cmds=@('git');                    args='--version'; fase='atualização da skill e clone de repositórios';  req=$false; win='winget install -e --id Git.Git'; mac='brew install git'; apt='sudo apt install -y git' }
  gh     = @{ cmds=@('gh');                     args='--version'; fase='abrir issues de melhoria (depois: gh auth login)'; req=$false; win='winget install -e --id GitHub.cli'; mac='brew install gh'; apt='sudo apt install -y gh' }
  node   = @{ cmds=@('node');                   args='--version'; fase='skills com scripts Node/MCP em TypeScript, Playwright'; req=$false; win='winget install -e --id OpenJS.NodeJS.LTS'; mac='brew install node'; apt='sudo apt install -y nodejs npm' }
  php    = @{ cmds=@('php');                    args='--version'; fase='skills para projetos PHP'; req=$false; win='winget install -e --id PHP.PHP'; mac='brew install php'; apt='sudo apt install -y php-cli' }
  uv     = @{ cmds=@('uv');                     args='--version'; fase='plano B para rodar Python sem instalação global'; req=$false; win='winget install -e --id astral-sh.uv'; mac='brew install uv'; apt='curl -LsSf https://astral.sh/uv/install.sh | sh' }
  docker = @{ cmds=@('docker');                 args='--version'; fase='skills com sandbox/containers'; req=$false; win='winget install -e --id Docker.DockerDesktop'; mac='brew install --cask docker'; apt='sudo apt install -y docker.io' }
  java   = @{ cmds=@('java');                   args='-version';  fase='skills para projetos Java'; req=$false; win='winget install -e --id EclipseAdoptium.Temurin.21.JDK'; mac='brew install openjdk'; apt='sudo apt install -y default-jre' }
  go     = @{ cmds=@('go');                     args='version';   fase='skills para projetos Go'; req=$false; win='winget install -e --id GoLang.Go'; mac='brew install go'; apt='sudo apt install -y golang' }
  rust   = @{ cmds=@('cargo');                  args='--version'; fase='skills para projetos Rust'; req=$false; win='winget install -e --id Rustlang.Rustup'; mac='brew install rustup'; apt='sudo apt install -y cargo' }
}
$core = 'python','git','gh'
$want = @($core) + @($Need | ForEach-Object { $_.ToLower() } | Where-Object { $_ -and $_ -notin $core })

$skills = [ordered]@{
  'grill-me'='Entrevistador'; 'website-for-markdown'='Pesquisador (sites)'; 'docs-for-markdown'='Pesquisador (documentos)'
  'code-mode-builder'='Arquiteto (skills com APIs/ferramentas)'; 'mcp-builder'='Arquiteto (servidor MCP)'
  'not-today-adhd'='Redator (texto acessível)'; 'humanizer-plus'='Redator (revisão de texto)'
  'docker-master'='Arquiteto/Redator (containers/Docker)'
}
# Modo skill gerada: se existir requirements.txt ao lado do script, ele define o que verificar
#   linhas:  tool:php   |   skill:nome-da-skill   |   # comentário
$reqFile = Join-Path $PSScriptRoot 'requirements.txt'
if(Test-Path $reqFile){
  $L = Get-Content $reqFile | Where-Object { $_ -and $_ -notmatch '^\s*#' }
  $want = @($L | Where-Object { $_ -like 'tool:*' } | ForEach-Object { $_.Substring(5).Trim().ToLower() })
  $skills = [ordered]@{}
  $L | Where-Object { $_ -like 'skill:*' } | ForEach-Object { $skills[$_.Substring(6).Trim()] = 'dependência desta skill' }
}
$roots = @("$ProjectDir\.agents\skills","$ProjectDir\.claude\skills","$ProjectDir\.codex\skills","$ProjectDir\.cursor\skills","$ProjectDir\.gemini\skills",
  "$ProjectDir","$HOME\.gemini\config\skills","$HOME\.agents\skills","$HOME\.claude\skills","$HOME\.codex\skills","$HOME\.cursor\skills","$HOME\.gemini\skills")

Write-Output "== Ferramentas ($([System.Environment]::OSVersion.Platform))"
$missing = @()
foreach($k in $want){
  if(-not $tools.Contains($k)){ Write-Output "?  $k (desconhecida: instale conforme a necessidade)"; continue }
  $t=$tools[$k]; $found=$null
  foreach($c in $t.cmds){ $cmd=Get-Command $c -ErrorAction SilentlyContinue | Where-Object { $_.CommandType -eq 'Application' -and $_.Source -notmatch 'WindowsApps' } | Select-Object -First 1; if($cmd){ $found=$cmd; break } }
  if($found){ $v=(& $found.Source $t.args 2>&1 | Select-Object -First 1); Write-Output "OK  $k  ($v)" }
  else { $tag= if($t.req){'FALTA (obrigatório)'}else{'falta (opcional)'}; Write-Output "$tag  $k  -> usado em: $($t.fase)"; $missing += $k }
}
Write-Output "`n== Skills auxiliares"
$missSk=@()
foreach($s in $skills.Keys){
  $hit = $roots | ForEach-Object { Join-Path $_ "$s\SKILL.md" } | Where-Object { Test-Path $_ } | Select-Object -First 1
  if($hit){ Write-Output "OK  $s" } else { Write-Output "falta  $s  -> $($skills[$s])"; $missSk += $s }
}
Write-Output "`n== Como instalar (copie e rode só com autorização do usuário)"
foreach($k in $missing){ $t=$tools[$k]; Write-Output "[$k] Windows: $($t.win) | macOS: $($t.mac) | Linux: $($t.apt)" }
if($missSk){ Write-Output "[skills] copie a pasta de cada skill faltante para <projeto>\.agents\skills\ ou a pasta global do agente. Sem a skill, o agente executa o papel manualmente (degradação aceitável)." }
if(-not $missing -and -not $missSk){ Write-Output "Tudo pronto." }
if($missing -contains 'python'){ exit 1 } else { exit 0 }
