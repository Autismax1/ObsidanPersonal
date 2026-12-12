#!/bin/bash
# dec.sh <function name>... : REA decompile each into $OAKEN_WORK/decomp/<name>.c (evidence JSON kept in decomp/json/)
W=${OAKEN_WORK:-$HOME/tools/oaken-work}; G=$(dirname "$(readlink -f "$0")"); mkdir -p $W/decomp/json
for n in "$@"; do
  "$G/rea.sh" decompile $W/oakenTower.exe --procedure="$n" --provider ghidra --detail complete --json > $W/decomp/json/$n.json 2>/dev/null
  python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d.get('normalized_result') or d.get('message'))" $W/decomp/json/$n.json > $W/decomp/$n.c
  echo "$n $(wc -l < $W/decomp/$n.c)"
done
