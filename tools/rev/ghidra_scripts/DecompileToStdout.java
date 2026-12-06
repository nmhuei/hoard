// DecompileToStdout — write Ghidra's decompiled C to a FILE (for analyzeHeadless -postScript).
// Ghidra wraps every script println with "INFO <script>> ... (GhidraScript)" log noise, so we
// write to a clean file instead and the MCP tool reads it.
//   analyzeHeadless <proj> tmp -import <bin> -scriptPath toolkit/ghidra_scripts \
//       -postScript DecompileToStdout.java <funcName-or-_> <outFile> -deleteProject
// Arg 0 = function name to decompile ("_" or empty = all, up to 50). Arg 1 = output file path.
import java.io.PrintWriter;
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionManager;

public class DecompileToStdout extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        String target = (args.length > 0 && args[0] != null && !args[0].isEmpty() && !args[0].equals("_")) ? args[0] : null;
        String outPath = (args.length > 1) ? args[1] : "/tmp/ghidra_decomp.c";
        DecompInterface di = new DecompInterface();
        di.openProgram(currentProgram);
        FunctionManager fm = currentProgram.getFunctionManager();
        try (PrintWriter w = new PrintWriter(outPath)) {
            int n = 0;
            for (Function f : fm.getFunctions(true)) {
                if (target != null && !f.getName().equals(target)) continue;
                DecompileResults r = di.decompileFunction(f, 60, monitor);
                if (r != null && r.decompileCompleted()) {
                    w.println("// === " + f.getName() + " @ " + f.getEntryPoint() + " ===");
                    w.println(r.getDecompiledFunction().getC());
                }
                if (target == null && ++n >= 50) break;
            }
        }
        di.dispose();
    }
}
