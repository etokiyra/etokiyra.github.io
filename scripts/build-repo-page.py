#!/usr/bin/env python3
"""Generate the browsable index for the signed Kawori pacman repository.

Reads the package metadata out of the published *.pkg.tar.zst files and
rewrites ``site/repo/index.html`` with the normal Kawori page chrome.

Usage:
    python3 scripts/build-repo-page.py [site/repo]

The script has no third-party dependencies; it shells out to ``tar`` to read
``.PKGINFO`` from each package.
"""

from __future__ import annotations

import html
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

KEY_FINGERPRINT = "EFFF6BFC0257FE8FC2670FC623D9277E6787F606"
MAINTAINER = "Kiyra"
MAINTAINER_URL = "https://github.com/etokiyra"
REPO_URL = "https://kaworilinux.org/repo"


def pkg_info(archive: Path) -> dict[str, str]:
    """Return the .PKGINFO fields for a package archive."""
    out = subprocess.run(
        ["tar", "-xOf", str(archive), ".PKGINFO"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    fields: dict[str, str] = {}
    for line in out.splitlines():
        if " = " not in line:
            continue
        name, value = line.split(" = ", 1)
        fields[name.strip()] = value.strip()
    return fields


def human_size(size: int) -> str:
    value = float(size)
    for unit in ("B", "KiB", "MiB", "GiB"):
        if value < 1024 or unit == "GiB":
            if unit == "B":
                return f"{int(value)} B"
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{size} B"


def build_date(timestamp: str) -> datetime:
    return datetime.fromtimestamp(int(timestamp), tz=timezone.utc)


def collect(repo_dir: Path) -> list[dict[str, object]]:
    packages = []
    for archive in sorted(repo_dir.glob("*.pkg.tar.zst")):
        info = pkg_info(archive)
        name = info.get("pkgname") or archive.name.split("-")[0]
        packager = info.get("packager", "").strip()
        if not packager or packager.lower() == "unknown packager":
            if name.startswith("kawori-") or name in {"rei", "rias"}:
                packager = MAINTAINER
            else:
                packager = "Upstream"
        packages.append(
            {
                "name": name,
                "version": info.get("pkgver", ""),
                "desc": info.get("pkgdesc", ""),
                "arch": info.get("arch", ""),
                # Compressed archive on disk: what a user actually downloads.
                "size": archive.stat().st_size,
                "built": build_date(info.get("builddate", "0")),
                "packager": packager,
                "file": archive.name,
            }
        )
    return packages


def package_item(pkg: dict[str, object]) -> str:
    built = pkg["built"]
    assert isinstance(built, datetime)
    name = html.escape(str(pkg["name"]))
    desc = html.escape(str(pkg["desc"]))
    arch = html.escape(str(pkg["arch"]))
    version = html.escape(str(pkg["version"]))
    file = html.escape(str(pkg["file"]))
    packager = html.escape(str(pkg["packager"]))
    size = human_size(int(pkg["size"]))
    return f"""          <li class="package-item">
            <div class="package-head">
              <h3 class="package-name"><a href="{file}">{name}</a></h3>
              <span class="package-version">{version}</span>
            </div>
            <p class="package-desc">{desc}</p>
            <dl class="package-meta">
              <div><dt>Arch</dt><dd>{arch}</dd></div>
              <div><dt>Download</dt><dd>{size}</dd></div>
              <div><dt>Built</dt><dd><time datetime="{built:%Y-%m-%d}">{built:%Y-%m-%d}</time></dd></div>
              <div><dt>Maintainer</dt><dd>{packager}</dd></div>
            </dl>
          </li>"""


def render(packages: list[dict[str, object]]) -> str:
    count = len(packages)
    total = sum(int(p["size"]) for p in packages)
    latest = max((p["built"] for p in packages), default=None)
    latest_text = f"{latest:%Y-%m-%d}" if latest else "unknown"
    items = "\n".join(package_item(p) for p in packages)

    return f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Package repository — Kawori Linux</title>
  <meta name="description" content="The signed Kawori pacman repository: {count} packages, the current versions, build dates and the public signing key.">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" content="#f7f3ec" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#241a24" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../assets/css/style.css">
  <script>
    (function () {{
      var root = document.documentElement;
      root.classList.remove("no-js");
      root.classList.add("js");
      try {{
        var theme = localStorage.getItem("kawori-theme");
        if (theme === "light" || theme === "dark") root.dataset.theme = theme;
      }} catch (e) {{}}
    }})();
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="container header-inner">
      <a class="header-brand" href="../index.html" aria-label="Kawori Linux home">
        <img class="brand-lockup" src="../assets/logo/kawori-lockup-dark.svg" alt="Kawori Linux" width="1000" height="256">
      </a>

      <nav class="site-nav" id="site-nav" aria-label="Primary">
        <a class="nav-link" href="../index.html">Home</a>
        <a class="nav-link" href="../why/">Why</a>
        <a class="nav-link" href="../install/">Install</a>
        <a class="nav-link" href="../wiki/">Wiki</a>
        <a class="nav-link" href="../faq/">FAQ</a>
        <a class="nav-link" href="../troubleshooting/">Troubleshooting</a>
        <a class="nav-link" href="../download/">Download</a>
        <a class="nav-link" href="../packages/" aria-current="location">Packages</a>
        <a class="nav-link" href="../donate/">Donate</a>
      </nav>

      <div class="header-actions">
        <button class="icon-button theme-toggle" type="button" data-theme-toggle aria-label="Switch theme" title="Switch theme">
          <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.42 1.42M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.42-1.42M17.66 6.34l1.41-1.41"/></svg>
          <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A8.5 8.5 0 1 1 11.2 3 6.6 6.6 0 0 0 21 12.8Z"/></svg>
        </button>
        <a class="icon-button" href="https://github.com/etokiyra/kawori-linux" aria-label="Kawori Linux on GitHub" title="Kawori Linux on GitHub">
          <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.58 2 12.25c0 4.53 2.87 8.37 6.84 9.73.5.1.68-.22.68-.49v-1.7c-2.78.62-3.37-1.37-3.37-1.37-.45-1.18-1.11-1.49-1.11-1.49-.91-.64.07-.62.07-.62 1 .07 1.53 1.06 1.53 1.06.89 1.56 2.34 1.11 2.91.85.09-.66.35-1.11.63-1.37-2.22-.26-4.56-1.14-4.56-5.07 0-1.12.39-2.03 1.03-2.75-.1-.26-.45-1.3.1-2.71 0 0 .84-.28 2.75 1.05a9.4 9.4 0 0 1 5 0c1.91-1.33 2.75-1.05 2.75-1.05.55 1.41.2 2.45.1 2.71.64.72 1.03 1.63 1.03 2.75 0 3.94-2.34 4.81-4.57 5.06.36.32.68.94.68 1.9v2.81c0 .27.18.59.69.49A10.25 10.25 0 0 0 22 12.25C22 6.58 17.52 2 12 2Z"/></svg>
        </a>
      </div>

      <button class="nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="site-nav" aria-label="Open navigation">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
      </button>
    </div>
  </header>

  <main id="main">
    <section class="page-hero">
      <div class="container">
        <p class="eyebrow">Repository</p>
        <h1>Kawori package repository</h1>
        <p class="page-lead">The signed pacman overlay for the Artix OpenRC tree. {count} packages, last built {latest_text}.</p>
      </div>
    </section>

    <div class="container page-layout">
      <aside class="toc" aria-label="On this page">
        <p class="toc-title">On this page</p>
        <ul>
          <li><a href="#repository">Repository</a></li>
          <li><a href="#packages">Packages</a></li>
          <li><a href="#key">Verify the key</a></li>
          <li><a href="#install">Install</a></li>
        </ul>
      </aside>
      <article class="prose">
        <div class="callout info">
          <span class="callout-title">Pre-alpha repository</span>
          <p>
            These packages are development builds for Artix OpenRC systems.
            They are signed with a development key, not a production release
            key, and may change without notice.
          </p>
        </div>

        <h2 id="repository">Repository</h2>
        <p>
          Add this stanza to <code>/etc/pacman.conf</code>. The installer already
          writes it, plus the local snapshot carried by the ISO.
        </p>
        <pre><code>[kawori]
SigLevel = Required DatabaseOptional
Server = {REPO_URL}</code></pre>
        <div class="table-wrap">
          <table>
            <tbody>
              <tr><th scope="row">URL</th><td><a href="{REPO_URL}/">{REPO_URL}/</a></td></tr>
              <tr><th scope="row">Packages</th><td>{count}</td></tr>
              <tr><th scope="row">Total size</th><td>{human_size(total)}</td></tr>
              <tr><th scope="row">Last build</th><td><time datetime="{latest_text}">{latest_text}</time></td></tr>
              <tr><th scope="row">Maintainer</th><td><a href="{MAINTAINER_URL}">{MAINTAINER}</a></td></tr>
              <tr><th scope="row">Signing key</th><td><code>{KEY_FINGERPRINT}</code></td></tr>
            </tbody>
          </table>
        </div>

        <h2 id="packages">Packages</h2>
        <p class="package-summary">{count} packages · {human_size(total)} · built {latest_text}</p>
        <ul class="package-list">
{items}
        </ul>

        <h2 id="key">Verify the key</h2>
        <pre><code>curl -O {REPO_URL}/kawori.asc
sudo pacman-key --add kawori.asc
sudo pacman-key --lsign-key {KEY_FINGERPRINT}</code></pre>
        <p>
          The key fingerprint is <code>{KEY_FINGERPRINT}</code>. Check it against
          an independent source before you trust the repository.
        </p>

        <h2 id="install">Install</h2>
        <pre><code>sudo pacman -Syu
sudo pacman -S kawori-rice</code></pre>
        <p>
          The <a href="../packages/">Packages page</a> covers pacman and
          <code>rei</code>, and the <a href="../wiki/repository.html">repository
          guide</a> explains signing and publishing. Testing ISOs are public;
          there is still no signed release.
        </p>
      </article>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <a class="footer-brand" href="../index.html" aria-label="Kawori Linux home">
        <img src="../assets/logo/kawori-lockup-dark.svg" alt="Kawori Linux" width="1000" height="256">
      </a>
      <nav class="footer-nav" aria-label="Footer">
        <a href="../why/">Why</a>
        <a href="../install/">Install</a>
        <a href="../wiki/">Wiki</a>
        <a href="../faq/">FAQ</a>
        <a href="../download/">Download</a>
        <a href="../packages/">Packages</a>
        <a href="../contact/">Contact</a>
        <a href="https://github.com/etokiyra/kawori-linux">Source</a>
      </nav>
    </div>
    <div class="container footer-bottom">
      <p>© 2026 Kawori contributors. Code GPL-2.0 · docs CC-BY-SA-4.0 · branding CC0-1.0.</p>
      <p>Independent project. Not affiliated with Artix, Arch or Void Linux.</p>
      <p>Linux® is the registered trademark of Linus Torvalds in the U.S. and other countries.</p>
    </div>
  </footer>

  <script src="../assets/js/site.js" defer></script>
</body>
</html>
"""


def main() -> int:
    repo_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "site/repo").resolve()
    if not repo_dir.is_dir():
        print(f"not a directory: {repo_dir}", file=sys.stderr)
        return 1
    packages = collect(repo_dir)
    if not packages:
        print(f"no packages in {repo_dir}", file=sys.stderr)
        return 1
    output = repo_dir / "index.html"
    output.write_text(render(packages), encoding="utf-8")
    print(f"wrote {output} ({len(packages)} packages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
