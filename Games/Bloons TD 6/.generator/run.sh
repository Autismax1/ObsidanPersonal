#!/bin/sh
# Regenerate the Bloons TD 6 notes from the installed game.
# usage: PY=<python with UnityPy capstone pefile> run.sh <game dir> <work dir> <vault "Bloons TD 6" folder> <game version>
# <work dir>/out/meta_bundle.json must exist first (REA: inspect_il2cpp_metadata + export_evidence_bundle, see About Bloons TD 6).
set -e
PY=${PY:-python3}
G=$(cd "$(dirname "$0")" && pwd)
cd "$2"
$PY -I "$G/prep.py" "$1"
$PY -I "$G/extract.py"
$PY -I "$G/loadops.py"
$PY -I "$G/decode.py"
$PY -I "$G/tojson.py"
$PY -I "$G/generate.py" out/flat.json out/english.txt "$3" "$4"
$PY -I "$G/images.py" "$1" "$3"
$PY -I "$G/generate.py" out/flat.json out/english.txt "$3" "$4"  # again, so cards embed the exported portraits
$PY -I "$G/maps.py" "$1" out/english.txt "$3" "$4"  # map notes, BTD6 Maps index and map pictures
