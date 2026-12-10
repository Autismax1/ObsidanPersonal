# Oaken Tower notes – rules for Claude

These rules apply to every change in `Games/Oaken Tower/`.

## Source of truth
- Notes describe the public Steam build (app `3400960`). The build id the notes were written for is in [[About Oaken Tower]].
- The game is GameMaker **YYC**: logic is native code in `oakenTower.exe`; `data.win` has no bytecode. Texts are in `locales/en.json`.
- Check claims in the decompiled code before writing them; say "checked in the code only" when a claim wasn't tried in a run. Wiki values may only be used to cross-check.

## How the code was read (`.generator/`)
1. Ghidra project with light analysis: `analyzeHeadless <dir> oaken -import oakenTower.exe -preScript LightAnalysis.java` with `GHIDRA_HEADLESS_MAXMEM=7G` (2 GB runs out of memory).
2. Names: `yyctab.py` maps `gml_*` names to function addresses; variable slots are `{char* name, int id}` pairs in `.data`; builtins are found by `lea rcx,"name"; lea rdx,fn` pairs. Write them to a label file (`L <hex> name` / `F <hex> name`) and apply with `ApplyLabels.java` (`-process oakenTower.exe.0 -noanalysis -postScript`).
3. `dec.sh <function>` decompiles through REA (`rea.sh` sets Node 24.24, JDK 25, Ghidra 12.2 and `REA_GHIDRA_PROJECT_PATH`). Then `rvmap.py`, `annot.py` (string and number constants) and `sugar.py` (removes refcount noise).
4. `objt.py <data.win>` lists object indices; `encdays.py` reads the encounter schedule.
- The scripts still contain the scratchpad paths of the first run; change them before reuse.

## Notes
- Note names start with `Oaken` (the vault already has `Shop`, `Rarity Odds`, `Lucky` …). Check the whole vault (never `Ich/`) before adding a name.
- Mechanic notes go to `Mechanics/`: an **At a glance** box, then formulas and tables, then a Source box.
- Layout like `Games/Brotato`: Advanced Multi Column boxes (`%% col-start %%` … `%% col-end %%`); blue = facts, green = good for you, red = bad.
- New notes: add them to [[Oaken Tower]].
