# Kawori website

This repository is the official website and documentation hub for
**Kawori Linux**. The previous kiyra.lol portfolio and its tooling were
archived and removed.

## Status

- **The static Kawori site lives in `site/`** and is published by GitHub Pages
  at `kaworilinux.org`. It uses an editorial, field-manual layout: Hanami
  branding and palette, self-hosted Space Grotesk/Noto Sans fonts, grouped
  navigation, a system-aware light/dark theme and no analytics. The design
  contract is in [`DESIGN.md`](DESIGN.md). The donate page loads the Ko-fi
  widget; nothing else pulls in third-party scripts.
- **The signed Kawori package repository is public** at
  <https://kaworilinux.org/repo/>. It is pre-alpha and uses a development
  signing key.
- **Testing-only Kawori ISOs are public** at <https://dl.kaworilinux.org/>:
  the current offline and online 2026-12-24 images. They are unsigned
  pre-alpha snapshots, not releases. The site lists the current filenames,
  sizes, build date and SHA-256 checksums; do not describe them as a stable
  release.
- Do not restore the old portfolio, its visual identity or its project data
  unless the maintainer explicitly asks for it.
- A local archive of the old site was created before the reset at
  `~/Projects/etokiyra.github.io-pre-kawori-2026-12-08.tar.gz` (outside this
  repository). The Git history is also still available.

## Brand assets

The final Hanami logo is in the repository:

```text
site/assets/logo/
site/assets/favicon.svg
site/assets/wallpapers/
```

Use `kawori-lockup.svg` for the header/hero, `kawori-logo.svg` for compact
marks, and the dark variants when the page background is dark. The palette and
usage notes are in `site/assets/logo/README.md`.

## What this site covers

1. **Home / Kawori** — what Kawori is, its current status, and links to the
   installation guide, wiki, package repository and ISO status.
2. **Why Kawori** — why the project is more than a rice and an overlay, what
   it maintains, and the Artix sharp edges it works around.
3. **Kawori wiki** — architecture, native OpenRC, pacman and `rei`, desktop
   profiles and the rice, services, the package repository, building, testing,
   commands and the roadmap.
4. **Installation guide** — ISO variants, live boot, `kawori-install`, manual
   partition layout, storage limits and first boot.
5. **Manual installation** — the full hand-built path: cfdisk/fdisk, mkfs,
   LUKS2, basestrap, chroot, pacman, mkinitcpio, GRUB, OpenRC services,
   NetworkManager and Bluetooth.
6. **FAQ** — the Artix base, package management, desktops, storage, licensing,
   and the project's opinions about all four.
7. **Troubleshooting** — live boot, installer, pacman, GRUB, LUKS, OpenRC,
   D-Bus, audio, Bluetooth and VM problems.
8. **ISO download** — the current testing images, build dates, sizes and
   SHA-256 checksums, plus what a signed release still needs.
9. **Packages** — the public signed pacman repository, key import and current
   package versions.
10. **Support Kawori** — optional donations, the Ko-fi button, and why testing
    is more useful than money.
11. **Contact** — email, GitHub, bug-report expectations and personal work at
    <https://kiyra.dev>.

## Design

The site's design system is documented in [`DESIGN.md`](DESIGN.md). It records
the existing palette and typefaces, the navigation and page structure, the
component rules, the motion budget and the accessibility checks. Read it before
changing a layout, a token or the shared chrome.

## Source of truth

- Distribution source: <https://github.com/etokiyra/kawori-linux>
- Architecture and build docs: `docs/` in the distribution repository
- Current status: **pre-alpha**. Testing ISOs and the signed package
  repository are published, but there is no signed, supported release. The
  2026-12-24 QEMU matrix covers the installer, UEFI/BIOS, ext4/XFS/Btrfs,
  manual UEFI layout, LUKS2 root, alternate kernels and all desktop profiles
  (including experimental COSMIC). Real hardware, remaining failure injection,
  a boot pass from the release-named ISOs and release signing remain open.

Core facts the site may state:

- Kawori is a glibc, x86_64 GNU/Linux distribution built on Artix Linux.
- It uses pacman, Artix's `system`/`world`/`galaxy`/`lib32` repositories and
  optional Arch `extra`/`multilib` through `artix-archlinux-support`.
- It uses Artix's native OpenRC packages, with no systemd and no Kawori fork of
  OpenRC.
- It does not implement telemetry, account walls, age-verification hooks or AI
  features in the base system.
- It offers a prompt-driven `kawori-install` pacman bootstrap, seven installer
  profiles (XFCE, Plasma, Cinnamon, MATE, LXQt, Hyprland and experimental
  COSMIC), a no-desktop profile and a Hanami rice.
- It ships a signed Kawori overlay for branding, session helpers, the rice,
  desktop metapackages, the installer and `rei`.
- It is not affiliated with Artix Linux, Arch Linux or Void Linux.
- `rei` is a libalpm-backed package manager, not a wrapper around pacman.

## Content rules

- Read `../kawori-linux/docs/voice.md` before writing or editing a page. If the
  distribution checkout is not next to this one, the rules below still apply.
- Write like a maintainer, not a product page. Specific beats polished. Cut
  slogans, stacked triads, "not X but Y" constructions and filler words like
  "honestly", "actually", "simply" and "just".
- Give the FAQ room to have opinions. Sharp is good. Mean, dishonest or
  factually sloppy is not. State what Kawori endorses and rejects; do not make
  readers infer the project's position from hints.
- Donations are optional and should sound optional. No nag screens, no
  countdowns, no "supporters only" features. One donate tab and one FAQ mention
  is enough.
- Keep `https://kiyra.dev` in maintainer metadata, on the contact page and in
  the maintainer FAQ answer. Do not put it on the homepage, in primary
  navigation or use it as a personal-brand billboard.
- Accuracy over hype. Label the project **pre-alpha** and the images
  **testing-only** until the maintainer says otherwise. Say it once, where it
  matters, instead of pasting the same warning on every page.
- Link only the current files under <https://dl.kaworilinux.org/>. Never invent
  ISO download links, checksums, signatures or release dates, and never present
  a testing image as a signed release.
- The public package repository may be linked; it is pre-alpha and signed with
  a development key. Do not describe it as a stable release repository.
- LUKS2 root, XFS, Btrfs and manual partition layouts have QEMU coverage in
  the 2026-12-24 matrix. They remain pre-alpha; do not claim real-hardware
  validation or a stable release.
- Do not claim support for LVM, RAID, encrypted `/boot`, TPM/keyfile unlock,
  Secure Boot, musl, aarch64, GNOME or a stable release.
- Window managers: Hyprland is an online-only installer profile with Caelestia
  or end-4. niri, sway, dwm and dwl are not installer profiles. Do not present
  them as supported Kawori sessions.
- Prefer static, fast, accessible pages. No analytics or tracking by default.
- Keep the Kawori project's licensing intact: distribution code is GPL-2.0,
  documentation is CC-BY-SA-4.0 and branding is CC0-1.0 unless stated otherwise.
- If a page is unfinished, say so plainly rather than filling it with
  placeholder claims.

## Structure

The site is a set of static pages under `site/`:

```text
DESIGN.md                  design system and review rules
scripts/
├── build-repo-page.py     repository index generator
└── repo-index-template.html
site/
├── index.html
├── why/
│   └── index.html
├── donate/
│   └── index.html
├── contact/
│   └── index.html
├── install/
│   ├── index.html
│   ├── manual.html
│   ├── kawori-install.html
│   └── partitioning.html
├── wiki/
│   ├── index.html
│   ├── architecture.html
│   ├── openrc.html
│   ├── packages.html
│   ├── rei.html
│   ├── desktops.html
│   ├── services.html
│   ├── repository.html
│   ├── building.html
│   ├── testing.html
│   ├── commands.html
│   └── roadmap.html
├── faq/index.html
├── troubleshooting/index.html
├── download/index.html
├── packages/index.html
├── repo/                 # signed pacman repository, published by make publish
│   └── index.html        # generated by scripts/build-repo-page.py
├── assets/
│   ├── css/style.css
│   ├── js/site.js
│   ├── fonts/
│   ├── favicon.svg
│   ├── logo/
│   └── wallpapers/
├── .nojekyll
└── 404.html
```

`scripts/build-repo-page.py` reads the `.PKGINFO` metadata out of every
`site/repo/*.pkg.tar.zst` and fills `scripts/repo-index-template.html` to write
the browsable repository index with the normal site chrome. `make publish` in
the distribution repository calls it when the website checkout is present, so
new packages update the page. The template is the place to change the repository
page's chrome or copy. You can also run the generator by hand:

```sh
python3 scripts/build-repo-page.py site/repo
```

The fonts in `site/assets/fonts/` are Space Grotesk and Noto Sans under the SIL
Open Font License 1.1; the license texts are included.

The current site is plain HTML, CSS and JavaScript with no build step. Preview
it locally with:

```sh
cd site
python3 -m http.server 8000
```

Then open <http://localhost:8000>. The site follows the system light/dark
preference by default and remembers an explicit choice from the theme button.
Grouped navigation, the documentation table of contents, code copy buttons and
the wiki index filter are progressive enhancements; the content remains
readable without JavaScript.

## Deployment

The site is published by GitHub Pages through
[`.github/workflows/pages.yml`](.github/workflows/pages.yml) on every push to
`main` that changes `site/`. The workflow uploads `site/` as the Pages artifact
and can also be run manually from the Actions tab.

The Pages custom domain is set to `kaworilinux.org` in the repository's
**Settings → Pages** panel. Because the site is published with a custom Actions
workflow, a `CNAME` file is ignored; the custom domain must stay configured in
Pages settings.

### DNS at Porkbun

Create these records for `kaworilinux.org`, replacing any Porkbun parking
records for the apex or `www`:

| Type | Host | Value |
| --- | --- | --- |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `etokiyra.github.io` |

Once DNS resolves, GitHub issues the HTTPS certificate. Enable **Enforce
HTTPS** in Pages settings when it becomes available. `www.kaworilinux.org` and
`etokiyra.github.io` redirect to `kaworilinux.org`.

`kiyra.lol` is no longer the canonical domain. If it should keep working, set
up a 301 redirect at its registrar or DNS provider.

## Open questions

1. When will the first signed release exist, and what release key and notes
   will accompany it?

## Trademarks

Linux® is the registered trademark of Linus Torvalds in the U.S. and other
countries. Kawori is an independent project and is not affiliated with the
Linux Foundation, Artix Linux, Arch Linux or the Void Linux project.
