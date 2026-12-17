# One-command install for Windows (PowerShell).
#   .\scripts\install.ps1
# What it does:
#   1. downloads the 6.16 GB model file into .\models (resumes if interrupted) and checks it
#   2. downloads the small engine patch the model needs
#   3. builds the engine (llama.cpp at the exact version the patch was written for) into .\engine
# Options: -Build cuda|cpu|auto (default auto), -SkipModel to build only
param([string]$Build = "auto", [switch]$SkipModel)
$ErrorActionPreference = "Stop"
Set-Location (Join-Path $PSScriptRoot "..")

$HF     = "https://huggingface.co/LoyalAI/loyal-6gb/resolve/main"
$Model  = "models\private-ai-6gb.gguf"
$Engine = "engine\llama.cpp"

function Say($t)  { Write-Host "`n==> $t" -ForegroundColor DarkYellow }
function Need($cmd, $fix) { if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "'$cmd' is not installed. Run: $fix  Then close and reopen PowerShell." } }
function Run { & $args[0] $args[1..($args.Length - 1)]; if ($LASTEXITCODE -ne 0) { throw "Command failed: $($args -join ' ')" } }

Need git   "winget install --id Git.Git -e"
Need cmake "winget install --id Kitware.CMake -e"
Need curl.exe "(curl.exe ships with Windows 10 and 11; update Windows)"
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
$hasCpp = (Test-Path $vswhere) -and (& $vswhere -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath)
if (-not $hasCpp) {
  throw "The C++ build tools are not installed. Run: winget install --id Microsoft.VisualStudio.2022.BuildTools -e --override `"--add Microsoft.VisualStudio.Workload.VCTools --includeRecommended --passive`"  Then close and reopen PowerShell."
}

New-Item -ItemType Directory -Force -Path models, engine\patch | Out-Null

if (-not $SkipModel) {
  Say "1/3 Downloading the model (6.16 GB). You can stop and re-run; it resumes."
  Run curl.exe -fL --retry 5 -C - -o $Model "$HF/loyal-6gb.gguf"
  Run curl.exe -fsSL -o models\SHA256SUMS "$HF/SHA256SUMS"
  Say "Checking the download"
  $want = ((Get-Content models\SHA256SUMS -Raw).Trim() -split "\s+")[0].ToLower()
  $got  = (Get-FileHash $Model -Algorithm SHA256).Hash.ToLower()
  if ($want -ne $got) { throw "The model file is damaged (checksum mismatch). Delete $Model and run this again." }
  Write-Host "OK, the file is complete."
} else { Say "1/3 Skipping the model download (-SkipModel)" }

Say "2/3 Downloading the engine patch"
Run curl.exe -fsSL -o engine\patch\base-commit.txt "$HF/runtime/llama-cpp-base-commit.txt"
Run curl.exe -fsSL -o engine\patch\model.patch "$HF/runtime/llama-cpp-explicit-post.patch"
$commit = (Get-Content engine\patch\base-commit.txt -Raw).Trim()
Write-Host "Engine version: $commit"

Say "3/3 Building the engine (10 to 40 minutes, depending on your computer)"
if (-not (Test-Path "$Engine\.git")) {
  Run git init -q $Engine
  Run git -C $Engine remote add origin https://github.com/ggml-org/llama.cpp
}
Run git -C $Engine fetch -q --depth 1 origin $commit
Run git -C $Engine checkout -q -f FETCH_HEAD
Run git -C $Engine apply (Resolve-Path engine\patch\model.patch).Path

if ($Build -eq "auto") {
  $Build = if ((Get-Command nvidia-smi -ErrorAction SilentlyContinue) -and (Get-Command nvcc -ErrorAction SilentlyContinue)) { "cuda" } else { "cpu" }
}
$flags = @("-DLLAMA_CURL=OFF")
if ($Build -eq "cuda") { $flags += "-DGGML_CUDA=ON"; Write-Host "Building for your NVIDIA GPU." }
else { Write-Host "Building for CPU. (NVIDIA GPU? Install the CUDA toolkit, then re-run with -Build cuda.)" }

Run cmake -S $Engine -B "$Engine\build" @flags
Run cmake --build "$Engine\build" --config Release --target llama-server -j

if (-not (Test-Path "$Engine\build\bin\Release\llama-server.exe")) { throw "The build finished but the engine is missing. Open an issue with the lines above." }
Say "Done. Start it with:  .\scripts\start.ps1"
