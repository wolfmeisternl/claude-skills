#!/bin/sh
# Maakt dist/wolfmeister-rapport.zip om in claude.ai te uploaden.
set -e
cd "$(dirname "$0")/plugins/wolfmeister/skills"
mkdir -p ../../../dist
rm -f ../../../dist/wolfmeister-rapport.zip
zip -qr ../../../dist/wolfmeister-rapport.zip wolfmeister-rapport -x '*.DS_Store' '*__pycache__*'
echo "dist/wolfmeister-rapport.zip"
