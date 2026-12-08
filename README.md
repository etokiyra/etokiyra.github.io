# Kawori website

This repository is the official website and documentation hub for
**Kawori Linux**. The previous kiyra.lol portfolio and its tooling were
archived and removed.

## Status

- **The static Kawori site now lives in `site/`** and is published by GitHub
  Pages at `kaworilinux.org`. It uses a flat, block-based layout, the Hanami
  logo and palette, self-hosted Space Grotesk/Noto Sans fonts, a system-aware
  light/dark theme, and no analytics or third-party scripts.
- **No public Kawori ISO has been released.** The site says "coming soon"
  until the maintainer provides an actual download URL, checksum and signature.
- Do not restore the old portfolio, its visual identity or its project data
  unless the maintainer explicitly asks for it.
- A local archive of the old site was created before this reset at
  `~/Projects/etokiyra.github.io-pre-kawori-2026-12-08.tar.gz` (outside this
  repository). The Git history is also still available.

## Brand assets

The final Hanami logo is already in the repository:

```text
site/assets/logo/
site/assets/favicon.svg
```

Use `kawori-lockup.svg` for the header/hero, `kawori-logo.svg` for compact
marks, and the dark variants when the page background is dark. The palette and
usage notes are in `site/assets/logo/README.md`.

## What this site should cover

1. **Home / Kawori** — what Kawori is, its current status, and clear links to
   the installation guide and ISO download page.
2. **Kawori wiki** — long-form documentation and reference material. The exact
   scope and structure are still to be decided by the maintainer.
3. **Installation guide** — supported hardware, download verification, USB
   writing, booting the live image, installer choices and first boot.
4. **FAQ** — common questions about the base system, package management,
   desktops, licensing and project status.
5. **Troubleshooting** — boot failures, graphics, networking, audio, Bluetooth,
   display-manager and installer problems.
6. **ISO download** — a clear "coming soon" page until a release exists. When
   it does, include the version, SHA-256 checksum and signing key.
7. **Repository** — only if and when a public Kawori package repository is
   available. Do not advertise one before it exists.

## Source of truth

- Distribution source: <https://github.com/etokiyra/kawori-linux>
- Architecture and build docs: `docs/` in the distribution repository
- Current status: **pre-alpha**. The live ISO boots with OpenRC, but the
  installed-system flow is still being validated and there is no public release.

Core facts the site may state once confirmed by the maintainer:

- Kawori is a glibc, x86_64 GNU/Linux distribution built on Void Linux.
- It uses XBPS and Void's binary package repositories.
- It uses OpenRC as PID 1 instead of runit.
- It uses NetworkManager, PipeWire/WirePlumber, BlueZ, elogind, polkit and udev.
- It offers preconfigured desktop and window-manager profiles.
- It is not affiliated with the Void Linux project.

Do not claim support for things that are not implemented and documented:
encryption, LVM, Btrfs, Secure Boot, musl, aarch64, GNOME, or a stable release.

## Content rules

- Accuracy over hype. Label the project **pre-alpha** and the ISO **coming
  soon** until the maintainer says otherwise.
- Never invent download links, checksums, screenshots or release dates.
- Label experimental desktops (Hyprland and dwl) as experimental.
- Prefer static, fast, accessible pages. No analytics or tracking by default.
- Keep the Kawori project's licensing intact: distribution code is GPL-2.0 and
  documentation is CC-BY-SA-4.0 unless stated otherwise.
- If a page is unfinished, say so plainly rather than filling it with
  placeholder claims.

## Structure

The site is a set of static pages under `site/`:

```text
site/
├── index.html
├── install/index.html
├── wiki/
│   ├── index.html
│   ├── openrc.html
│   ├── packages.html
│   └── services.html
├── faq/index.html
├── troubleshooting/index.html
├── download/index.html
├── assets/
│   ├── css/style.css
│   ├── js/site.js
│   ├── fonts/
│   ├── favicon.svg
│   └── logo/
├── .nojekyll
└── 404.html
```

If a static-site generator is introduced, keep the publishable output in a
dedicated directory and do not commit generated build artifacts. The previous
site used `site/` as the Pages artifact; that convention is optional.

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

1. When will the first public ISO exist, and what are its URL, checksum and
   signature?
2. Should the site link to a public package repository once one exists?

## Trademarks

Linux® is the registered trademark of Linus Torvalds in the U.S. and other
countries. Kawori is an independent project and is not affiliated with the
Linux Foundation or the Void Linux project.
