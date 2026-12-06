
// Export all decompiled functions from the current program.
// @category WhCMS
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.File;
import java.io.PrintWriter;

public class ExportWhwsDecompile extends GhidraScript {
  @Override
  public void run() throws Exception {
    String[] args = getScriptArgs();
    if (args.length < 1) {
      println("missing output path");
      return;
    }
    File out = new File(args[0]);
    DecompInterface ifc = new DecompInterface();
    ifc.openProgram(currentProgram);
    try (PrintWriter pw = new PrintWriter(out)) {
      FunctionIterator funcs = currentProgram.getListing().getFunctions(true);
      while (funcs.hasNext() && !monitor.isCancelled()) {
        Function f = funcs.next();
        pw.println("===== FUNCTION " + f.getName() + " " + f.getEntryPoint() + " =====");
        DecompileResults res = ifc.decompileFunction(f, 45, monitor);
        if (res != null && res.decompileCompleted() && res.getDecompiledFunction() != null) {
          pw.println(res.getDecompiledFunction().getC());
        } else {
          pw.println("/* DECOMPILE_FAILED " + (res == null ? "null" : res.getErrorMessage()) + " */");
        }
      }
    }
    ifc.dispose();
  }
}
