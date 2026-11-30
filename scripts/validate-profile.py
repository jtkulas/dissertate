#!/usr/bin/env python3
"""Basic validation for institutional dissertation profiles."""

from pathlib import Path
import sys

try:
    import yaml
except ImportError:
    print("PyYAML is required: python -m pip install pyyaml", file=sys.stderr)
    sys.exit(2)

required_profile_keys = ("institution", "layout", "page_numbers", "front_matter")

profiles = sorted(Path("profiles").glob("*.yml"))
profiles = [path for path in profiles if path.name != "_schema.yml"]
if not profiles:
    print("No institutional profiles found", file=sys.stderr)
    sys.exit(1)

failed = False
for path in profiles:
    with path.open("r", encoding="utf-8") as handle:
        profile = yaml.safe_load(handle) or {}

    missing = [key for key in required_profile_keys if key not in profile]
    if missing:
        print(f"{path}: missing keys: {', '.join(missing)}", file=sys.stderr)
        failed = True
        continue

    institution = profile["institution"]
    if not institution.get("id") or not institution.get("name"):
        print(f"{path}: institution id and name are required", file=sys.stderr)
        failed = True

    source = institution.get("source") or {}
    if not source.get("url") or not source.get("reviewed"):
        print(f"{path}: institution source url and reviewed date are required", file=sys.stderr)
        failed = True

if failed:
    sys.exit(1)

print(f"Validated {len(profiles)} institutional profile(s)")
