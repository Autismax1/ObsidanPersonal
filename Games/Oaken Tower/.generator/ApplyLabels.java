// Apply YYC names: "L <hex> name" labels data slots, "F <hex> name" creates/renames functions.
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import ghidra.program.model.symbol.SourceType;
import java.nio.file.*;
public class ApplyLabels extends GhidraScript {
  public void run() throws Exception {
    int nl=0, nf=0;
    for (String line : Files.readAllLines(Paths.get(getScriptArgs()[0]))) {
      String[] p = line.split(" ", 3); if (p.length < 3) continue;
      Address a = toAddr(Long.parseUnsignedLong(p[1], 16));
      String name = p[2].replaceAll("[^A-Za-z0-9_@.]", "_");
      try {
        if (p[0].equals("F")) {
          Function f = getFunctionAt(a);
          if (f == null) { disassemble(a); f = createFunction(a, name); }
          if (f != null) { f.setName(name, SourceType.USER_DEFINED); nf++; }
        } else { createLabel(a, "v_" + name, true, SourceType.USER_DEFINED); nl++; }
      } catch (Exception e) { }
    }
    println("labels " + nl + " functions " + nf);
  }
}
