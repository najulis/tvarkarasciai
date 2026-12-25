#!/bin/sh
# Surenka index.html ir img/ nuotraukas iš src/ duomenų
set -e
cd "$(dirname "$0")"
python3 build.py
python3 scans.py
python3 geo.py
python3 mapgeo.py
python3 asm.py
