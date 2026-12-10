// Pre-script: turn off the expensive analyzers so a 23 MB .text section fits in memory.
import ghidra.app.script.GhidraScript;
public class LightAnalysis extends GhidraScript {
  public void run() throws Exception {
    String[] off = {"Decompiler Parameter ID","Aggressive Instruction Finder","Stack","Windows x86 PE RTTI Analyzer",
      "Windows x86 PE Exception Handling","Function ID","Demangler Microsoft","Non-Returning Functions - Discovered",
      "Call Convention ID","Variadic Function Signature Override","Embedded Media","Create Address Tables","Decompiler Switch Analysis"};
    for (String a : off) { try { setAnalysisOption(currentProgram, a, "false"); println("off: "+a); } catch (Exception e) { println("skip: "+a); } }
  }
}
