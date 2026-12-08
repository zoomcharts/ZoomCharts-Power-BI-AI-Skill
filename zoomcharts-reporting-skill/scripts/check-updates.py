#!/usr/bin/env python3
"""Check published skill metadata; never download or install skill updates.

Python 3.10+, standard library only. Prints one JSON result and exits zero for
all check outcomes, including offline/unavailable. CLI usage errors exit nonzero.
"""

import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit


SKILL = "zoomcharts-reporting-skill"
MANIFEST_URL = (
    "https://raw.githubusercontent.com/zoomcharts/ZoomCharts-Reporting-Skill/"
    "main/references/catalog/release.json"
)
MAX_BYTES = 16384
CACHE_SECONDS = 24 * 60 * 60
TIMEOUT_SECONDS = 3


def version_tuple(value):
    """Only stable major.minor.patch releases belong in this channel."""
    if not isinstance(value, str) or not re.fullmatch(
        r"(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})", value
    ):
        raise ValueError("Invalid stable version")
    return tuple(int(part) for part in value.split("."))


def validate_manifest(data):
    if not isinstance(data, dict):
        raise ValueError("Expected an object")
    if type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("Unsupported manifest schema")
    if data.get("skill") != SKILL:
        raise ValueError("Wrong skill identity")
    version_tuple(data.get("version"))
    summary = data.get("summary")
    if not isinstance(summary, str) or not 1 <= len(summary) <= 500:
        raise ValueError("Invalid release summary")
    if any(ord(char) < 32 or ord(char) == 127 for char in summary):
        raise ValueError("Control characters in summary")
    notes = data.get("notes_url")
    if not isinstance(notes, str) or len(notes) > 1024:
        raise ValueError("Invalid notes URL")
    url = urlsplit(notes)
    if (url.scheme != "https" or url.netloc != "github.com" or url.query
            or not (url.path == "/zoomcharts/ZoomCharts-Reporting-Skill"
                    or url.path.startswith("/zoomcharts/ZoomCharts-Reporting-Skill/"))
            or any(char.isspace() or ord(char) < 32 for char in notes)):
        raise ValueError("Notes must link to the public skill repository")
    # Ignore unknown fields rather than forwarding arbitrary remote data.
    return {key: data[key] for key in (
        "schema_version", "skill", "version", "summary", "notes_url"
    )}


def read_json(path):
    with path.open("rb") as stream:
        body = stream.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("Metadata too large")
    return json.loads(body.decode("utf-8-sig"))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Unexpected manifest redirect")


def fetch_manifest():
    # Fixed public endpoint: no tokens, report content, paths or query parameters.
    request = urllib.request.Request(MANIFEST_URL, headers={
        "User-Agent": "zoomcharts-reporting-skill-update-check/1",
        "Accept": "application/json",
    })
    with urllib.request.build_opener(NoRedirect()).open(
        request, timeout=TIMEOUT_SECONDS
    ) as response:
        if response.status != 200:
            raise ValueError("Unexpected manifest response")
        body = response.read(MAX_BYTES + 1)
    if len(body) > MAX_BYTES:
        raise ValueError("Metadata too large")
    return validate_manifest(json.loads(body.decode("utf-8-sig")))


def cache_directory():
    if sys.platform == "win32":
        configured = os.environ.get("LOCALAPPDATA", "")
        base = Path(configured) if Path(configured).is_absolute() else Path.home() / "AppData/Local"
    elif sys.platform == "darwin":
        base = Path.home() / "Library/Caches"
    else:
        configured = os.environ.get("XDG_CACHE_HOME", "")
        base = Path(configured) if Path(configured).is_absolute() else Path.home() / ".cache"
    return base / SKILL / "update-check"


def cache_path(root, installed):
    identity = f"{root.resolve()}\n{installed}\n{MANIFEST_URL}"
    return cache_directory() / (hashlib.sha256(identity.encode()).hexdigest() + ".json")


def load_cache(path, now):
    try:
        data = read_json(path)
        checked = data["checked_at"]
        if type(checked) not in (int, float) or not 0 <= now - checked < CACHE_SECONDS:
            return None
        return validate_manifest(data["release"])
    except (OSError, ValueError, KeyError, TypeError):
        return None


def save_cache(path, release, now):
    temporary = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as stream:
            temporary = Path(stream.name)
            json.dump({"checked_at": now, "release": release}, stream)
        os.replace(temporary, path)
        return True
    except OSError:
        return False
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass


def check(root, *, force=False, no_cache=False):
    result = {"skill": SKILL, "status": "unavailable", "installed_version": None,
              "latest_version": None, "cached": False}
    if os.environ.get("ZOOMCHARTS_UPDATE_CHECK", "").lower() in ("off", "false", "0"):
        return dict(result, status="disabled")
    try:
        installed = validate_manifest(read_json(root / "references/catalog/release.json"))["version"]
        entry = (root / "SKILL.md").read_text(encoding="utf-8-sig")
        frontmatter = entry.split("---", 2)[1]
        declared = re.search(r'^  version: "?([0-9.]+)"?\s*$', frontmatter, re.M)
        if not declared or declared.group(1) != installed:
            raise ValueError("Installed version metadata does not match")
        result["installed_version"] = installed
    except (OSError, ValueError, IndexError):
        return dict(result, reason="installed_metadata_invalid")

    now = time.time()
    path = None if no_cache else cache_path(root, installed)
    release = None if force or path is None else load_cache(path, now)
    result["cached"] = release is not None
    if release is None:
        try:
            release = fetch_manifest()
        except (OSError, ValueError, urllib.error.URLError, http.client.HTTPException):
            return dict(result, reason="network_or_manifest_unavailable")
        if path is not None:
            result["cache_saved"] = save_cache(path, release, now)

    latest = release["version"]
    comparison = version_tuple(latest) > version_tuple(installed)
    status = "update_available" if comparison else (
        "current" if latest == installed else "installed_newer"
    )
    return dict(result, status=status, latest_version=latest,
                summary=release["summary"], notes_url=release["notes_url"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="Bypass the 24-hour success cache")
    parser.add_argument("--no-cache", action="store_true", help="Do not read or write cache files")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    print(json.dumps(check(root, force=args.force, no_cache=args.no_cache), ensure_ascii=True))


if __name__ == "__main__":
    main()
