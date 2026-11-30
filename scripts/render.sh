#!/usr/bin/env bash
set -euo pipefail

profile="${1:-minnesota}"
profile_file="profiles/${profile}.yml"

if [[ ! -f "${profile_file}" ]]; then
  echo "Unknown institution profile: ${profile}" >&2
  echo "Available profiles:" >&2
  find profiles -maxdepth 1 -name '*.yml' ! -name '_schema.yml' -printf '  %f\n' 2>/dev/null | sort >&2
  exit 2
fi

if [[ ! -f dissertation.yml ]]; then
  echo "Missing dissertation.yml" >&2
  exit 2
fi

mkdir -p build/pdf

quarto render --profile pdf --metadata-file dissertation.yml --metadata-file "${profile_file}" --output-dir build/pdf
