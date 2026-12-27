# Zoth Flavor — Reversible ZothOS & Zoth Studio Plugin for Kali Linux and Parrot OS

`zoth-flavor` is a Debian-policy-compliant (`3.0 (quilt)`, `0` lintian errors), 100% open-access (`$0`), and cleanly reversible desktop flavor, accessibility overlay, and local operator workstation for **Kali Linux** (XFCE, KDE Plasma, GNOME) and **Parrot OS** (MATE, KDE Plasma, XFCE).

## Verified Live on Kali Linux 2026.4 & Parrot OS 7.5

| Parrot OS 7.5 (KDE Plasma 6) — Zoth Obsidian Gold | Kali Linux 2026.4 (XFCE 4.20) — Zoth Obsidian Gold |
| :---: | :---: |
| ![Parrot OS 7.5 Zoth Flavor](docs/screenshots/parrot-7.5-after-zoth.png) | ![Kali Linux 2026.4 Zoth Flavor](docs/screenshots/kali-2026.4-after-zoth.png) |

| Zoth Studio Local Workstation (`127.0.0.1:3840`) | Kali Linux 2026.4 — Clean `zoth-flavor disable` Rollback |
| :---: | :---: |
| ![Zoth Studio Workstation](docs/screenshots/zoth-studio-desktop.jpg) | ![Kali Linux 2026.4 Restored](docs/screenshots/kali-2026.4-restored.png) |

## What It Does

- **Obsidian-Gold Desktop Identity**: Bundles `Zoth-Azoth-Gold`, `Zoth-Hermetic-Matrix`, and `Zoth-Ghost-NullAI` GTK3/GTK4/XFWM4 themes, `ZothObsidianGold` KDE color scheme, `Zoth-Hermetic` 3D glass icons, `Zoth-Gold-Cursors` Xcursor suite, and 4 ZothOS wallpapers.
- **Accessibility First**: Configurable cursor size (`24`/`32`/`48px`), UI DPI scaling (`1.0x`–`1.5x`), high-contrast gold keyboard focus rings, reduced-motion toggle, and AT-SPI screen-reader environment variables.
- **Zoth Studio Workstation (`127.0.0.1:3840`)**: Pure-Python stdlib local web hub with live flavor controls, Kali Linux 2026.4 5-tool readiness audit (`cryptolyzer`, `koi`, `rekono`, `scrappy`, `zeditor`), and 100% client-side security/developer utilities (Base64/Hex/URL/JWT, WebCrypto SHA-256/512, CIDR subnet calculator, command forge).
- **Atomic Backup & Clean Rollback**: `zoth-flavor enable` snapshots pre-existing XFCE/MATE/KDE/GNOME settings before modifying anything; `zoth-flavor disable` restores stock Kali/Parrot defaults cleanly.
- **Debian Policy Clean**: Zero network downloads in `postinst`/`postrm`, manpages for all `/usr/bin/*` commands, `0` lintian errors. Optional full `zoth-studio-v2` sync happens only when explicitly invoked via `zoth-flavor sync-studio`.

## Quick Install (Kali Linux & Parrot OS)

### Option A — One-Line `.deb` Install (GitHub Release)
```bash
curl -fsSL https://1nc0gn30.github.io/zoth-flavor/install.sh | bash
```

### Option B — Direct `.deb` Download
```bash
curl -fLO https://github.com/1nc0gn30/zoth-flavor/releases/download/v1.0.0/zoth-flavor_1.0.0-1_all.deb
sudo apt-get update && sudo apt-get install -y ./zoth-flavor_1.0.0-1_all.deb
```

### Usage
```bash
# Apply ZothOS Obsidian-Gold flavor + accessible 32px gold cursor
zoth-flavor enable --reality gold --cursor-size 32

# Switch reality live (gold | alchemical | matrix | ghost)
zoth-flavor mode matrix

# Accessibility tuning
zoth-flavor accessibility --cursor-size 48 --scale 1.25 --high-contrast on

# Launch local Zoth Studio Workstation
zoth-studio --open

# Audit Kali 2026.4 new tools + core security arsenal
zoth-flavor arsenal
zoth-sec check

# Cleanly revert to stock Kali Linux or Parrot OS defaults
zoth-flavor disable
```

## Build Debian Package Locally

```bash
dpkg-buildpackage -us -uc -b
lintian ../zoth-flavor_1.0.0-1_all.deb
```

## Upstream Submission Packets

- [Kali Linux New Tool Request & GitLab MR Checklist](upstream/KALI_NEW_TOOL_REQUEST.md)
- [Parrot OS Proposal & GitLab `gbp`/`sbuild` Checklist](upstream/PARROT_SUBMISSION_PACKET.md)

## Support & Attribution

100% free and unlocked with zero paywalls. Optional community support:
- ☕ [Buy Us a Coffee (Stripe)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- Solana Tip: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

Engineered by **Neal Frazier Tech** ([@1nc0gn30](https://github.com/1nc0gn30/zoth-flavor)) • [NullAI Platform](https://nullai.tech)
