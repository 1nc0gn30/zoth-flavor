#!/usr/bin/env bash
# Build static self-hosted APT repository (GitHub Pages ready) from built .deb
set -euo pipefail
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEB_FILE="${1:-$REPO_DIR/../zoth-flavor_1.0.0-1_all.deb}"
OUT_DIR="$REPO_DIR/apt-repo"

if [[ ! -f "$DEB_FILE" ]]; then
  echo "[-] Missing .deb: $DEB_FILE" >&2
  exit 1
fi

rm -rf "$OUT_DIR"
mkdir -p "$OUT_DIR/pool/main" "$OUT_DIR/dists/stable/main/binary-all" "$OUT_DIR/dists/stable/main/binary-amd64"
cp -f "$DEB_FILE" "$OUT_DIR/pool/main/"

cd "$OUT_DIR"
dpkg-scanpackages --arch all pool/main > dists/stable/main/binary-all/Packages
gzip -9c dists/stable/main/binary-all/Packages > dists/stable/main/binary-all/Packages.gz
cp dists/stable/main/binary-all/Packages dists/stable/main/binary-amd64/Packages
cp dists/stable/main/binary-all/Packages.gz dists/stable/main/binary-amd64/Packages.gz

cat > dists/stable/Release <<EOF
Origin: Neal Frazier Tech (Zoth Flavor)
Label: Zoth Flavor APT Repository
Suite: stable
Codename: stable
Date: $(date -Ru)
Architectures: amd64 all
Components: main
Description: Official APT repository for zoth-flavor (Kali Linux & Parrot OS)
EOF

cat > "$OUT_DIR/install.sh" <<'EOF'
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
EOF
chmod +x "$OUT_DIR/install.sh"
echo "[+] Built static APT repository at $OUT_DIR"
ls -lh "$OUT_DIR/pool/main/" "$OUT_DIR/dists/stable/"
