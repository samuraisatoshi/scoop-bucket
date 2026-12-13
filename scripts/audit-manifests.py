#!/usr/bin/env python3
# Audits bucket/*.json before a manifest can reach main.
import json
import pathlib
import re
import sys

TRUSTED = "https://github.com/samuraisatoshi/"
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
FORBIDDEN = ("installer", "uninstaller", "pre_install", "post_install", "pre_uninstall", "post_uninstall")


def walk(node, path=""):
    if isinstance(node, dict):
        for key, value in node.items():
            yield from walk(value, f"{path}/{key}")
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from walk(value, f"{path}[{index}]")
    else:
        yield path, node


def keys(node, path=""):
    if isinstance(node, dict):
        for key, value in node.items():
            yield f"{path}/{key}", key
            yield from keys(value, f"{path}/{key}")


def audit(manifest: pathlib.Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(manifest.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [f"{manifest}: invalid JSON: {exc}"]
    if not isinstance(data, dict):
        return [f"{manifest}: top level must be an object"]
    if "version" not in data:
        errors.append(f"{manifest}: missing version")
    for path, key in keys(data):
        if key in FORBIDDEN:
            errors.append(f"{manifest}: forbidden script field {path}")
    hashes = 0
    for path, value in walk(data):
        leaf = path.rsplit("/", 1)[-1]
        if leaf == "url" and not str(value).startswith(TRUSTED):
            errors.append(f"{manifest}: untrusted download URL at {path}: {value}")
        if leaf == "hash" and not path.startswith("/autoupdate"):
            hashes += 1
            if not SHA_RE.match(str(value)):
                errors.append(f"{manifest}: invalid sha256 digest at {path}: {value}")
    if hashes == 0:
        errors.append(f"{manifest}: no sha256 digest found")
    return errors


def main(root: pathlib.Path) -> int:
    errors: list[str] = []
    for path in root.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_symlink():
            errors.append(f"{path}: symlinks are prohibited")
    manifests = sorted((root / "bucket").glob("*.json"))
    for manifest in manifests:
        errors.extend(audit(manifest))
    for error in errors:
        sys.stderr.write(f"Error: {error}\n")
    if errors:
        return 1
    print(f"All manifest checks passed ({len(manifests)} manifest(s) audited).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
