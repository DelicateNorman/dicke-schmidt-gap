set -eu
python3 -B verify.py bounds.json
python3 -B independent.py
python3 -B constants.py
