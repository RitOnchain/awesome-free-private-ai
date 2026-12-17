#!/usr/bin/env bash
# One-command install for Mac and Linux.
#   bash scripts/install.sh
# What it does:
#   1. downloads the 6.16 GB model file into ./models (resumes if interrupted) and checks it
#   2. downloads the small engine patch the model needs
#   3. builds the engine (llama.cpp at the exact version the patch was written for) into ./engine
# Env: BUILD=cuda|cpu|auto (default auto), JOBS (default: all cores), SKIP_MODEL=1 to build only
set -euo pipefail
cd "$(dirname "$0")/.."

HF="https://huggingface.co/LoyalAI/loyal-6gb/resolve/main"
MODEL="models/private-ai-6gb.gguf"
ENGINE="engine/llama.cpp"

say() { printf '\n\033[1;38;5;209m==> %s\033[0m\n' "$*"; }
die() { printf '\n\033[1;31mStopped:\033[0m %s\n' "$*" >&2; exit 1; }
need() { command -v "$1" >/dev/null 2>&1 || die "'$1' is not installed. $2"; }

if [ "$(uname)" = "Darwin" ]; then
  HINT="Run: xcode-select --install   then: brew install cmake"
else
  HINT="Run: sudo apt install -y git cmake build-essential curl   (or your distro's equivalent)"
fi
need git "$HINT"; need cmake "$HINT"; need curl "$HINT"
command -v c++ >/dev/null 2>&1 || command -v g++ >/dev/null 2>&1 || command -v clang++ >/dev/null 2>&1 || die "No C++ compiler found. $HINT"

sha256_of() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }

mkdir -p models engine/patch

if [ "${SKIP_MODEL:-0}" != "1" ]; then
  say "1/3 Downloading the model (6.16 GB). You can stop and re-run; it resumes."
  curl -fL --retry 5 -C - -o "$MODEL" "$HF/loyal-6gb.gguf"
  curl -fsSL -o models/SHA256SUMS "$HF/SHA256SUMS"
  say "Checking the download"
  WANT="$(cut -d' ' -f1 models/SHA256SUMS)"; GOT="$(sha256_of "$MODEL")"
  [ "$WANT" = "$GOT" ] || die "The model file is damaged (checksum mismatch). Delete $MODEL and run this again."
  echo "OK, the file is complete."
else
  say "1/3 Skipping the model download (SKIP_MODEL=1)"
fi

say "2/3 Downloading the engine patch"
curl -fsSL -o engine/patch/base-commit.txt "$HF/runtime/llama-cpp-base-commit.txt"
curl -fsSL -o engine/patch/model.patch "$HF/runtime/llama-cpp-explicit-post.patch"
COMMIT="$(tr -d '[:space:]' < engine/patch/base-commit.txt)"
echo "Engine version: $COMMIT"

say "3/3 Building the engine (5 to 30 minutes, depending on your computer)"
if [ ! -d "$ENGINE/.git" ]; then
  git init -q "$ENGINE"
  git -C "$ENGINE" remote add origin https://github.com/ggml-org/llama.cpp
fi
git -C "$ENGINE" fetch -q --depth 1 origin "$COMMIT"
git -C "$ENGINE" checkout -q -f FETCH_HEAD
git -C "$ENGINE" apply "$PWD/engine/patch/model.patch"

BUILD="${BUILD:-auto}"
if [ "$BUILD" = "auto" ]; then
  if command -v nvidia-smi >/dev/null 2>&1 && command -v nvcc >/dev/null 2>&1; then BUILD=cuda; else BUILD=cpu; fi
fi
FLAGS="-DCMAKE_BUILD_TYPE=Release -DLLAMA_CURL=OFF"
if [ "$BUILD" = "cuda" ]; then
  FLAGS="$FLAGS -DGGML_CUDA=ON"; echo "Building for your NVIDIA GPU."
elif [ "$(uname)" = "Darwin" ]; then
  echo "Building for Mac."
else
  echo "Building for CPU. (NVIDIA GPU? Install the CUDA toolkit, then re-run with BUILD=cuda.)"
fi
JOBS="${JOBS:-$( (command -v nproc >/dev/null 2>&1 && nproc) || sysctl -n hw.ncpu 2>/dev/null || echo 4)}"
# shellcheck disable=SC2086
cmake -S "$ENGINE" -B "$ENGINE/build" $FLAGS >/dev/null
cmake --build "$ENGINE/build" -j "$JOBS" --target llama-server

[ -x "$ENGINE/build/bin/llama-server" ] || die "The build finished but the engine is missing. Open an issue with the lines above."
say "Done. Start it with:  bash scripts/start.sh"
