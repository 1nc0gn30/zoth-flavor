# Kali Linux Upstream Submission Packet — `zoth-flavor`

> **Target Trackers**:
> 1. Kali Bug Tracker (New Tool Request): `https://bugs.kali.org` (Category: **New Tool Requests**)
> 2. Kali GitLab Packaging Group: `https://gitlab.com/kalilinux/packages`

---

## 1. Kali Bug Tracker — New Tool Request Questionnaire (Ready to Paste)

- **Package / Tool Name**: `zoth-flavor`
- **Upstream Version / Release Tag**: `v1.0.0` (must be tagged on GitHub before filing — never point to raw `HEAD`)
- **Homepage**: `https://github.com/1nc0gn30/zoth-flavor`
- **Source Tarball URL**: `https://github.com/1nc0gn30/zoth-flavor/archive/refs/tags/v1.0.0.tar.gz`
- **Author / Maintainer**: Neal Frazier Tech (`@1nc0gn30`) <neal@nullai.tech>
- **License**: MIT (`debian/copyright` verified DEP-5 format)
- **Category / Purpose**: Optional reversible desktop flavor, accessibility overlay, and local operator workstation (`zoth-studio` on `127.0.0.1:3840`) — modeled on the opt-in/reversible UX of `kali-undercover`.
- **Does it alter Kali Linux defaults on install?** **No.** Installing `zoth-flavor` never touches user themes, panels, wallpapers, or shells. Users explicitly opt in via `zoth-flavor enable` and cleanly restore stock Kali XFCE/KDE/GNOME defaults via `zoth-flavor disable`.
- **Does `postinst` access the network?** **No.** 100% offline/policy-compliant `postinst` (only refreshes icon/desktop caches). Optional full Zoth Studio v2 clone happens only on explicit user command `zoth-flavor sync-studio`.
- **Runtime Dependencies**: `python3 (>= 3.10)`, `curl` (Recommends: `xdg-utils`, `libnotify-bin`; Suggests: `git`, `nodejs`, `npm`). Pure Python 3 stdlib — zero pip/npm packages required at install time.
- **Kali 2026.4 Integration**: `zoth-flavor arsenal` and `zoth-sec check` natively audit all 5 Kali Linux 2026.4 additions (`python3-cryptolyzer`, `koi`, `rekono`, `scrappy`, `zeditor`) alongside core Kali security tools.
- **Basic Usage Commands**:
  ```bash
  zoth-flavor doctor
  zoth-flavor enable --reality gold --cursor-size 32
  zoth-flavor accessibility --scale 1.25 --high-contrast on
  zoth-studio --open
  zoth-flavor disable
  ```

---

## 2. Kali GitLab Packaging & CI Checklist (`gitlab.com/kalilinux/packages`)

1. Publish `1nc0gn30/zoth-flavor` on GitHub and push signed/annotated tag `v1.0.0`.
2. Open the New Tool Request on `https://bugs.kali.org` pasting Section 1 above and referencing the pre-built Debian `3.0 (quilt)` packaging (`debian/`).
3. Once a Kali maintainer creates `kalilinux/packages/zoth-flavor`, import with `gbp import-orig --uscan` (or `gbp import-dsc zoth-flavor_1.0.0-1.dsc`) onto `kali/master` in your fork.
4. Verify all Salsa/Kali GitLab CI gates turn green before marking Merge Request ready:
   - `build` (`amd64`, `arm64`, `all`)
   - `lintian` (0 errors — verified locally on `zoth-flavor_1.0.0-1_all.deb`)
   - `piuparts` (install -> upgrade -> remove -> purge clean)
   - `autopkgtest` (runs `zoth-flavor doctor --json`, `zoth-flavor enable --json`, `zoth-flavor disable --json`)
