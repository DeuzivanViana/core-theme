#!/usr/bin/env bash
# Build every theme and make the release files in target/release/:
# the VS Code extension, one zip per editor or terminal, and one zip with everything.
# Needs python3, zip and npx.
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf target
python3 -m core_theme build
version=$(python3 -c 'import json; print(json.load(open("target/vscode/package.json"))["version"])')
release="$PWD/target/release"
mkdir "$release"

(cd target/vscode && npx --yes @vscode/vsce@4.1.1 package --out "$release/core-theme-$version.vsix")

cd target
targets=()
for folder in */; do
  name=${folder%/}
  [[ $name == release ]] && continue
  targets+=("$name")
  cp ../LICENSE "$name/LICENSE"
  [[ $name == vscode ]] || zip -qr "$release/core-theme-$name-$version.zip" "$name"
done
zip -qr "$release/core-theme-all-$version.zip" "${targets[@]}"
ls -l "$release"
