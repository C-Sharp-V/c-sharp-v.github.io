"""Updates the package versions shown in the menu to the latest stable versions on nuget.org.

Usage: python tools/update_versions.py
"""
import json
import re
import urllib.request
from pathlib import Path

WWW = Path(__file__).resolve().parent.parent / "www"
PACKAGES = ["C-Sharp-V.Verification", "C-Sharp-V.Analyzer"]


def latest_version(package):
    url = f"https://api.nuget.org/v3-flatcontainer/{package.lower()}/index.json"
    with urllib.request.urlopen(url, timeout=30) as response:
        versions = json.load(response)["versions"]

    # The list is in ascending order. A hyphen marks a prerelease version.
    version = [v for v in versions if "-" not in v][-1]
    if not re.fullmatch(r"\d+(\.\d+){1,3}", version):
        raise ValueError(f"Unexpected version for {package}: {version!r}")

    return version


def main():
    latest = {package: latest_version(package) for package in PACKAGES}

    for path in sorted(WWW.rglob("*.html")):
        text = original = path.read_bytes().decode("utf-8")
        for package, version in latest.items():
            pattern = rf'(<span data-package="{re.escape(package)}">)[^<]*(</span>)'
            text, count = re.subn(pattern, rf"\g<1>v{version}\g<2>", text)
            if count != 1:
                raise ValueError(f"{path}: expected one version of {package}, found {count}")

        if text != original:
            path.write_bytes(text.encode("utf-8"))

    for package, version in latest.items():
        print(f"{package} {version}")


if __name__ == "__main__":
    main()
