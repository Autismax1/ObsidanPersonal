#!/bin/bash
# Run the REA CLI on the pre-analysed Ghidra project of oakenTower.exe (JDK 25 + Ghidra 12.2 in ~/tools).
export JAVA_HOME=$HOME/tools/jdk-25.0.5.1+2 GHIDRA_INSTALL_DIR=$HOME/tools/ghidra_12.2_PUBLIC
export PATH="$JAVA_HOME/bin:$PATH" REA_GHIDRA_STARTUP_TIMEOUT_MS=3600000 GHIDRA_HEADLESS_MAXMEM=24G
export REA_GHIDRA_PROJECT_PATH=$HOME/tools/ghidra-projects/oaken.gpr
export REA_GHIDRA_PROGRAM_NAME=${REA_GHIDRA_PROGRAM_NAME:-oakenTower.exe}
cd "${OAKEN_WORK:-$HOME/tools/oaken-work}"
exec rea "$@"
