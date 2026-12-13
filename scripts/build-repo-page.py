#!/usr/bin/env python3
"""Generate the browsable index for the signed Kawori pacman repository.

Reads the package metadata out of the published *.pkg.tar.zst files and
fills ``repo-index-template.html`` to rewrite ``site/repo/index.html`` with the
normal Kawori page chrome.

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

MAINTAINER = "Kiyra"
TEMPLATE = Path(__file__).with_name("repo-index-template.html")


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

    template = TEMPLATE.read_text(encoding="utf-8")
    values = {
        "COUNT": str(count),
        "TOTAL": human_size(total),
        "LATEST": latest_text,
        "PACKAGES": items,
    }
    for key, value in values.items():
        template = template.replace("{{" + key + "}}", value)
    return template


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
