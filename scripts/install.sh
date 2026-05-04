#!/usr/bin/env bash
set -euo pipefail

SOURCE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_ROOT="${HOME}/.codex/pets/accelerate-your-mind"

mkdir -p "${TARGET_ROOT}"
cp "${SOURCE_ROOT}/pet.json" "${TARGET_ROOT}/pet.json"
cp "${SOURCE_ROOT}/spritesheet.webp" "${TARGET_ROOT}/spritesheet.webp"

echo "Installed Accelerate Your Mind Codex pet to ${TARGET_ROOT}"
