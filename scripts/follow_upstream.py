#!/usr/bin/env python3
"""Follow Enclosed releases and maintain the experimental app version.

The shared hass-workflows engine owns validation, image builds and publishing. This
small project-specific adapter follows a GitHub source repository instead of a
container registry, then hands the changed revision to the shared CI workflow.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

UPSTREAM_REPOSITORY = "CorentinTh/enclosed"
UPSTREAM_RELEASES_URL = f"https://api.github.com/repos/{UPSTREAM_REPOSITORY}/releases/latest"
UPSTREAM_TAGS_URL = f"https://api.github.com/repos/{UPSTREAM_REPOSITORY}/tags?per_page=100"
VERSION_RE = re.compile(r"^v?(?P<version>\d+\.\d+\.\d+)$")
SOURCE_RE = re.compile(r"^(ARG ENCLOSED_VERSION=)(?P<version>\S+)$", re.MULTILINE)
BUILD_RE = re.compile(r"^(ARG BUILD_VERSION=)(?P<version>\S+)$", re.MULTILINE)
CONFIG_RE = re.compile(r"^(version:\s*[\"']?)(?P<version>[^\"'\s]+)([\"']?\s*)$", re.MULTILINE)
EXPERIMENTAL_RE = re.compile(r"^(?P<source>\d+\.\d+\.\d+)-dev(?P<build>\d+)$")


def github_json(url: str) -> object:
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "seb5594-enclosed-upstream-follower",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def version_from_tag(tag: str) -> str | None:
    match = VERSION_RE.fullmatch(tag)
    return match.group("version") if match else None


def version_key(version: str) -> tuple[int, int, int]:
    return tuple(int(part) for part in version.split("."))


def latest_upstream() -> tuple[str, str]:
    try:
        release = github_json(UPSTREAM_RELEASES_URL)
    except HTTPError as error:
        if error.code != 404:
            raise
        release = None

    if isinstance(release, dict):
        version = version_from_tag(str(release.get("tag_name", "")))
        if version:
            return version, f"https://github.com/{UPSTREAM_REPOSITORY}/releases/tag/v{version}"

    tags = github_json(UPSTREAM_TAGS_URL)
    candidates = sorted(
        (version_from_tag(str(item.get("name", ""))) for item in tags if isinstance(item, dict)),
        key=lambda value: version_key(value) if value else (0, 0, 0),
        reverse=True,
    )
    version = next((candidate for candidate in candidates if candidate), None)
    if not version:
        raise RuntimeError(f"No semantic Enclosed release tag found at {UPSTREAM_TAGS_URL}")
    return version, f"https://github.com/{UPSTREAM_REPOSITORY}/releases/tag/v{version}"


def read_version(path: Path, pattern: re.Pattern[str], label: str) -> str:
    match = pattern.search(path.read_text(encoding="utf-8"))
    if not match:
        raise RuntimeError(f"Could not read {label} from {path}")
    return match.group("version")


def replace_once(path: Path, pattern: re.Pattern[str], value: str, label: str) -> None:
    content = path.read_text(encoding="utf-8")
    updated, count = pattern.subn(lambda match: f"{match.group(1)}{value}{match.group(3) if match.lastindex and match.lastindex >= 3 else ''}", content, count=1)
    if count != 1:
        raise RuntimeError(f"Could not update {label} in {path}")
    path.write_text(updated, encoding="utf-8")


def write_output(changed: bool, upstream_version: str, app_version: str, reason: str) -> None:
    values = {
        "changed": str(changed).lower(),
        "upstream_version": upstream_version,
        "app_version": app_version,
        "reason": reason,
    }
    for key, value in values.items():
        print(f"{key}={value}")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            for key, value in values.items():
                handle.write(f"{key}={value}\n")


def next_app_version(source_version: str, current_app_version: str, force: bool) -> str | None:
    if current_app_version == source_version:
        return f"{source_version}-dev1"
    match = EXPERIMENTAL_RE.fullmatch(current_app_version)
    if not match or match.group("source") != source_version:
        raise RuntimeError(
            f"Expected app version {source_version}-devN, found {current_app_version}"
        )
    if not force:
        return None
    return f"{source_version}-dev{int(match.group('build')) + 1}"


def update(force: bool, dry_run: bool) -> int:
    dockerfile = Path("enclosed/Dockerfile")
    config = Path("enclosed/config.yaml")
    changelog = Path("enclosed/CHANGELOG.md")
    current_source = read_version(dockerfile, SOURCE_RE, "ENCLOSED_VERSION")
    current_app = read_version(config, CONFIG_RE, "app version")
    latest, release_url = latest_upstream()

    if version_key(latest) < version_key(current_source):
        write_output(False, latest, current_app, f"upstream {latest} is older than pinned {current_source}")
        return 0

    if version_key(latest) > version_key(current_source):
        new_source = latest
        new_app = f"{latest}-dev1"
        reason = f"upstream release {latest}"
    else:
        new_source = current_source
        new_app = next_app_version(current_source, current_app, force)
        if new_app is None:
            write_output(False, latest, current_app, "already current")
            return 0
        reason = f"on-demand rebuild of upstream {current_source}"

    if dry_run:
        write_output(True, latest, new_app, reason)
        return 0

    replace_once(dockerfile, SOURCE_RE, new_source, "ENCLOSED_VERSION")
    replace_once(dockerfile, BUILD_RE, new_app, "BUILD_VERSION")
    replace_once(config, CONFIG_RE, new_app, "app version")

    existing = changelog.read_text(encoding="utf-8")
    if not existing.startswith("# Changelog\n"):
        raise RuntimeError("enclosed/CHANGELOG.md must start with '# Changelog'")
    entry = (
        f"# Changelog\n\n## {new_app}\n\n"
        f"* Followed {reason}; the build keeps the seb5594 Home Assistant packaging and footer.\n"
        f"* Upstream release: [{new_source}]({release_url})\n"
    )
    changelog.write_text(entry + existing[len("# Changelog\n"):], encoding="utf-8")
    write_output(True, latest, new_app, reason)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="create the next dev build for the current upstream")
    parser.add_argument("--dry-run", action="store_true", help="calculate the bump without changing files")
    args = parser.parse_args()
    return update(args.force, args.dry_run)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # noqa: BLE001 - GitHub Actions needs a concise failure.
        print(f"::error::{error}", file=sys.stderr)
        raise
