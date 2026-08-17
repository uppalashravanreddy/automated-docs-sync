from __future__ import annotations

import json
from pathlib import Path

from docs_sync.fsutil import read_text
from docs_sync.models import NOT_FOUND

LICENSE_FILES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")


def extract_license(root: Path) -> str:
    package_raw = read_text(root / "package.json")
    if package_raw:
        try:
            data = json.loads(package_raw)
            license_name = data.get("license")
            if isinstance(license_name, str) and license_name.strip():
                return license_name.strip()
        except json.JSONDecodeError:
            pass

    for filename in LICENSE_FILES:
        text = read_text(root / filename)
        if not text.strip():
            continue
        first_line = text.strip().splitlines()[0].strip()
        return first_line or NOT_FOUND

    return NOT_FOUND
