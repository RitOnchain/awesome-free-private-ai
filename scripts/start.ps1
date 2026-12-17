# Start your private AI (chat page + OpenAI-compatible API).
#   .\scripts\start.ps1            only this computer can use it   -> http://127.0.0.1:8080
#   .\scripts\start.ps1 -Phone     phones on the same Wi-Fi can use it too
# Options: -Ctx (chat memory in tokens, default 16384, max 262144), -Port (default 8080),
#          -GpuLayers (default 99; use 0 to force CPU), -ApiKey (optional password for -Phone)
param([switch]$Phone, [int]$Ctx = 16384, [int]$Port = 8080, [int]$GpuLayers = 99, [string]$ApiKey = "",
      [Parameter(ValueFromRemainingArguments = $true)][string[]]$Extra)
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

$Model = "models\private-ai-6gb.gguf"
$Bin   = "engine\llama.cpp\build\bin\Release\llama-server.exe"
if (-not (Test-Path $Model)) { throw "Model not found. Run: .\scripts\install.ps1" }
if (-not (Test-Path $Bin))   { throw "Engine not found. Run: .\scripts\install.ps1" }

$bind = if ($Phone) { "0.0.0.0" } else { "127.0.0.1" }
Write-Host ""
Write-Host "  On this computer:  http://127.0.0.1:$Port"
if ($Phone) {
  $ip = (Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
         Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" -and $_.PrefixOrigin -ne "WellKnown" } |
         Select-Object -First 1).IPAddress
  if (-not $ip) { $ip = "<this computer's Wi-Fi address>" }
  Write-Host "  On your phone:     http://${ip}:$Port   (same Wi-Fi only)"
  Write-Host "  If Windows asks about the firewall, allow it on Private networks only."
  if (-not $ApiKey) { Write-Host "  Tip: set a password with  .\scripts\start.ps1 -Phone -ApiKey something" }
}
Write-Host "  Stop it with Ctrl+C."
Write-Host ""

$a = @("--model", $Model, "--alias", "private-ai", "--ctx-size", $Ctx, "--gpu-layers", $GpuLayers,
       "--flash-attn", "on", "--jinja", "--reasoning-format", "deepseek",
       "--temp", "1.0", "--top-p", "0.95", "--top-k", "20", "--min-p", "0", "--presence-penalty", "1.5",
       "--host", $bind, "--port", $Port)
if ($ApiKey) { $a += @("--api-key", $ApiKey) }
if ($Extra)  { $a += $Extra }
& $Bin @a
