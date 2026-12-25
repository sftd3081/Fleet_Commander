#!/usr/bin/env bash
set -euo pipefail

archive="$RUNNER_TEMP/renpy-8.6.2-sdk.tar.bz2"

curl --fail --location --retry 3 \
  "https://github.com/renpy/renpy/releases/download/8.6.2.26112614/renpy-8.6.2-sdk.tar.bz2" \
  --output "$archive"

echo "7a687929dc1db3672c92f2f2d950629ea0651dd72677d2e2fd1b59bfdbec7406  $archive" \
  | sha256sum --check

sudo mkdir -p /opt/renpy
sudo tar -xjf "$archive" -C /opt/renpy --strip-components=1
echo "/opt/renpy" >> "$GITHUB_PATH"
