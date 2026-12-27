# Parrot OS Upstream Submission Packet — `zoth-flavor`

> **Target Channels**:
> 1. Parrot Security Team Email: `team@parrotsec.org`
> 2. ParrotSec GitLab Organization: `https://gitlab.com/parrotsec`

---

## 1. Introductory Email to `team@parrotsec.org` (Ready to Send)

**Subject**: New Optional Community Package Proposal: `zoth-flavor` (Reversible ZothOS Desktop Overlay, Accessibility & Local Operator Studio)

Hello Parrot OS Team,

I would like to propose submitting an optional, Debian-policy-compliant community package named **`zoth-flavor`** (`v1.0.0`, MIT licensed) for Parrot OS (`gitlab.com/parrotsec`).

**What `zoth-flavor` provides for Parrot OS users:**
- **Opt-in & 100% Reversible MATE / KDE / XFCE Desktop Flavor**: Applies ZothOS Obsidian-Gold GTK3/GTK4/Marco themes, `Zoth-Hermetic` icons, `Zoth-Gold-Cursors` Xcursor suite, wallpapers, and terminal colors only when a user runs `zoth-flavor enable`, snapshotting original `gsettings` / `xfconf` values and cleanly reverting them via `zoth-flavor disable`.
- **Accessibility Controls**: Built-in CLI and GUI toggles for 24/32/48px high-visibility cursors, DPI scaling (`1.0x`–`1.5x`), high-contrast keyboard focus outlines, reduced motion, and AT-SPI screen-reader environment variables.
- **Zero-Dependency Local Workstation (`zoth-studio`)**: Pure Python 3 stdlib web hub bound strictly to `127.0.0.1:3840` with live flavor toggles, security arsenal audit (`zoth-sec`), and client-side utilities (Base64/Hex/URL/JWT, WebCrypto SHA-256/512, CIDR calculator). Zero telemetry, zero paywalls, and zero network calls during package installation.

**Packaging readiness:**
- Upstream repo & release tag: `https://github.com/1nc0gn30/zoth-flavor` (`v1.0.0`)
- Standard Debian `3.0 (quilt)` packaging (`debian/control`, `debian/rules`, DEP-5 `debian/copyright`, manpages for all `/usr/bin/*` commands)
- `lintian` clean (0 errors) and verified live on Parrot OS 7.5 (MATE)

Could you advise which `gitlab.com/parrotsec/packages/` namespace is most appropriate so I can open a Merge Request tested with `gbp` and `sbuild`?

Best regards,
Neal Frazier (`@1nc0gn30`)
Neal Frazier Tech • https://nullai.tech

---

## 2. ParrotSec GitLab `gbp` / `sbuild` Merge Request Checklist

1. Ensure GitHub tag `v1.0.0` is published at `https://github.com/1nc0gn30/zoth-flavor`.
2. Build in a clean Parrot `sbuild` chroot (`git-sbuildpkg` / `sbuild -d parrot`).
3. Verify `lintian --profile debian` reports 0 errors.
4. Fork target repository under `https://gitlab.com/parrotsec`, push packaging branch (`parrot/master` or `debian/main`), and open Merge Request with Parrot OS 7.5 MATE live verification screenshots and test logs.
