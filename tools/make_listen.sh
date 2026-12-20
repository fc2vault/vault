#!/bin/bash
# Builds apple-listen next to this script (Apple Silicon, macOS 26+). Needs the Xcode command line tools.
set -e
cd "$(dirname "$0")"
swiftc -O -parse-as-library -target arm64-apple-macos26.0 -gnone -file-prefix-map "$PWD=." \
  apple_listen.swift -o apple-listen
strip -x apple-listen
codesign -f -s - -i vault.apple-listen apple-listen 2>/dev/null
