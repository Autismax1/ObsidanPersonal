#!/bin/bash
# Run REA CLI (Node 24.24, JDK 25, Ghidra 12.2) on the pre-analysed Ghidra project of oakenTower.exe.
source ~/.nvm/nvm.sh >/dev/null; nvm use 24.24.0 >/dev/null
export JAVA_HOME=$HOME/tools/jdk-25.0.5.1+2 GHIDRA_INSTALL_DIR=$HOME/tools/ghidra_12.2_PUBLIC
export PATH="$JAVA_HOME/bin:$PATH" REA_GHIDRA_STARTUP_TIMEOUT_MS=3600000 GHIDRA_HEADLESS_MAXMEM=6G
export REA_GHIDRA_PROJECT_PATH=$HOME/tools/ghidra-projects/oaken.gpr
export REA_GHIDRA_PROGRAM_NAME=oakenTower.exe.0
cd /tmp/claude-1000/s/434248791818/scratchpad/reawork
exec npx -y rea-agents@latest "$@"
