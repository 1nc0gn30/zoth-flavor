#!/usr/bin/env bash
# One-command Day-1 installer for Kali Linux & Parrot OS
set -euo pipefail
VERSION="${ZOTH_FLAVOR_VERSION:-1.0.0-1}"
DEB_URL="${ZOTH_FLAVOR_DEB_URL:-https://github.com/1nc0gn30/zoth-flavor/releases/download/v1.0.0/zoth-flavor_${VERSION}_all.deb}"
TMP_DEB="$(mktemp --suffix=.deb)"
trap 'rm -f "$TMP_DEB"' EXIT
echo "[*] Downloading zoth-flavor (${VERSION})..."
curl -fL "$DEB_URL" -o "$TMP_DEB"
sudo apt-get update -y
sudo apt-get install -y "$TMP_DEB"
echo "[+] Installed! Run 'zoth-flavor enable' to Zoth out your desktop, or 'zoth-studio --open' for Zoth Studio."
