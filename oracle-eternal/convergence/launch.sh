#!/bin/sh
set -eu
dir="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
home="${XDG_DATA_HOME:-$HOME/.local/share}/oracle-convergence"
mkdir -p "$home"
python3 "$dir/oracle.py" --db "$home/state.db" init
python3 "$dir/oracle.py" --db "$home/state.db" seed
python3 "$dir/oracle.py" --db "$home/state.db" tasks
