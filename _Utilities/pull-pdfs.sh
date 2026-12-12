#!/usr/bin/env bash
# Pull lecture + GoodNotes PDFs from Proton Drive into the vault (gitignored, run per device).
# Setup once: install rclone, then `rclone config` -> new remote named "proton", type "protondrive".
# Result: Studium/Semester/SemesterXX/<Modul>/attachments/{Vorlesung,GoodNotes,Praktikum}/...pdf
set -u
REMOTE="${REMOTE:-proton}"
VAULT="$(cd "$(dirname "$0")/.." && pwd)"

for n in 01 02 03 04 05; do
  sem="Studium/Semester/Semester$n"  # remote root already is "My files"
  echo "== Semester$n"
  rclone lsf --dirs-only "$REMOTE:$sem" 2>/dev/null | while IFS= read -r mod; do
    mod="${mod%/}"
    echo "-- $mod"
    # copy, not sync: never deletes anything locally
    rclone copy "$REMOTE:$sem/$mod" "$VAULT/$sem/$mod/attachments" \
      --include "/Vorlesung/**.pdf" \
      --include "/GoodNotes/**.pdf" \
      --include "/Praktikum/**.pdf" \
      --progress || echo "   error, skipped"
  done
done
