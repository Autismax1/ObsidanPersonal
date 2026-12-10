#!/bin/bash
# dec.sh <function name>... : REA decompile each into decomp/<name>.c (evidence JSON kept in decomp/json/)
S=/tmp/claude-1000/s/434248791818/scratchpad; mkdir -p $S/decomp/json
for n in "$@"; do
  $S/tools/rea.sh decompile $S/oakenTower.exe --procedure="$n" --provider ghidra --detail complete --json > $S/decomp/json/$n.json 2>/dev/null
  python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d.get('normalized_result') or d.get('message'))" $S/decomp/json/$n.json > $S/decomp/$n.c
  echo "$n $(wc -l < $S/decomp/$n.c)"
done
