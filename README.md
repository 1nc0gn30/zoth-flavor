# Zoth Flavor — Reversible ZothOS & Zoth Studio Plugin for Kali Linux and Parrot OS

`zoth-flavor` is a Debian-policy-compliant, 100% open-access (`$0`), and cleanly reversible desktop flavor + Zoth Studio toolkit plugin for **Kali Linux** (XFCE, KDE Plasma, GNOME) and **Parrot OS** (MATE, KDE Plasma, XFCE).

## What It Does

- **Obsidian-Gold Desktop Identity**: Bundles `Zoth-Azoth-Gold`, `Zoth-Hermetic-Matrix`, and `Zoth-Ghost-NullAI` GTK3/GTK4/XFWM4 themes, `ZothObsidianGold` KDE color scheme, `Zoth-Hermetic` 3D glass icons, `Zoth-Gold-Cursors` Xcursor suite, and 4 ZothOS wallpapers.
- **Accessibility First**: Configurable cursor size (`24`/`32`/`48px`), UI DPI scaling (`1.0x`–`1.5x`), high-contrast gold keyboard focus rings, reduced-motion toggle, and AT-SPI screen-reader environment variables.
- **Zoth Studio Workstation (`127.0.0.1:3840`)**: Pure-Python stdlib local web hub with live flavor controls, Kali Linux 2026.4 5-tool readiness audit (`cryptolyzer`, `koi`, `rekono`, `scrappy`, `zeditor`), and 100% client-side security/developer utilities (Base64/Hex/URL/JWT, WebCrypto SHA-256/512, CIDR subnet calculator, command forge).
- **Atomic Backup & Clean Rollback**: `zoth-flavor enable` snapshots pre-existing XFCE/MATE/KDE/GNOME settings before modifying anything; `zoth-flavor disable` restores stock Kali/Parrot defaults cleanly.
- **Zero Network Downloads in Maintainer Scripts**: Built strictly for Debian Policy, `lintian`, `piuparts`, Kali GitLab CI, and Parrot `sbuild`. Full `zoth-studio-v2` sync happens only when the user explicitly runs `zoth-flavor sync-studio`.

## Quick Start (Kali Linux & Parrot OS)

```bash
# Install from .deb
sudo apt install ./zoth-flavor_1.0.0-1_all.deb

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

## Support & Attribution

100% free and unlocked with zero paywalls. Optional community support:
- ☕ [Buy Us a Coffee (Stripe)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- Solana Tip: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`

Engineered by **Neal Frazier Tech** ([@1nc0gn30](https://github.com/1nc0gn30/zoth-flavor)) • [NullAI Platform](https://nullai.tech)
