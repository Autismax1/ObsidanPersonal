#!/usr/bin/env bash
# Pull lecture + GoodNotes PDFs from Proton Drive into the vault (gitignored, run per device).
# Setup once: install rclone, then `rclone config` -> new remote named "proton", type "protondrive".
# Result: Studium/Semester/SemesterXX/attachments/<Modul>/{Vorlesung,GoodNotes}/...pdf
set -u
REMOTE="${REMOTE:-proton}"
VAULT="$(cd "$(dirname "$0")/.." && pwd)"

for n in 01 02 03 04 05; do
  src="$REMOTE:my-files/Studium/Semester/Semester$n"
  dst="$VAULT/Studium/Semester/Semester$n/attachments"
  echo "== Semester$n"
  # copy, not sync: never deletes anything locally
  rclone copy "$src" "$dst" \
    --include "/*/Vorlesung/**.pdf" \
    --include "/*/GoodNotes/**.pdf" \
    --progress || echo "   skipped (missing on Proton or error)"
done
