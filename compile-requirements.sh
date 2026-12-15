#!/usr/bin/env bash
set -euo pipefail

python -m pip install --quiet pip-tools
pip-compile requirements.in
python -m pip install -r requirements.txt   