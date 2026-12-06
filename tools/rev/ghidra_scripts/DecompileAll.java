// Ghidra headless postScript: print decompiled C for every function to stdout.
// Java (not Python) because Ghidra 12 headless has no Jython and PyGhidra isn't enabled.
// Usage (via the container wrapper):
//   sandbox/ghidra /work/_gh p -import <binary> -postScript DecompileAll.java -scriptPath /work/toolkit/ghidra_scripts
// @category CTF
import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileResults;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionManager;
import ghidra.util.task.ConsoleTaskMonitor;

public class DecompileAll extends GhidraScript {
    @Override
    public void run() throws Exception {
        DecompInterface di = new DecompInterface();
        di.openProgram(currentProgram);
        ConsoleTaskMonitor mon = new ConsoleTaskMonitor();
        FunctionManager fm = currentProgram.getFunctionManager();
        for (Function f : fm.getFunctions(true)) {
            if (f.isThunk()) continue;
            DecompileResults res = di.decompileFunction(f, 60, mon);
            println("// ==== " + f.getName() + " @ " + f.getEntryPoint() + " ====");
            if (res != null && res.decompileCompleted()) {
                println(res.getDecompiledFunction().getC());
            } else {
                println("// (decompile failed)");
            }
        }
    }
}
