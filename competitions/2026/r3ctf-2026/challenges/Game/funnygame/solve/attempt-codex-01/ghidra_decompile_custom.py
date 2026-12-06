# Ghidra Jython post-script. Run only inside analyzeHeadless.
from ghidra.app.decompiler import DecompInterface
from ghidra.util.task import ConsoleTaskMonitor
from ghidra.program.model.address import Address
from java.io import File

OUT = "/Users/jeromequeck/CTF/competitions/r3ctf-2026/challenges/Game/funnygame/solve/attempt-codex-01/logs/ghidra_decompile_custom.txt"

FUNCS = [
    ("ChartLaneMath_Signature", 0x18095fc60),
    ("ChartLaneMath_Decode_or_Init", 0x180960210),
    ("ChartLongHashGate_TryOpen_entry", 0x1807fc5c0),
    ("ChartLongHashGate_TryOpen_core", 0x1807fc7d0),
    ("ChartLongHashGate_constructorish", 0x1807fcc00),
    ("ChartRuntimeBootstrap_static_ctor", 0x180960db0),
    ("ChartRuntimeBootstrap_callback", 0x180766620),
]

monitor = ConsoleTaskMonitor()
ifc = DecompInterface()
ifc.openProgram(currentProgram)

fm = currentProgram.getFunctionManager()
listing = currentProgram.getListing()

with open(OUT, "w") as f:
    for name, va in FUNCS:
        addr = currentProgram.getAddressFactory().getDefaultAddressSpace().getAddress(hex(va))
        fn = fm.getFunctionAt(addr)
        if fn is None:
            dis = listing.getInstructionAt(addr)
            if dis is not None:
                fn = fm.getFunctionContaining(addr)
        f.write("\n== %s @ 0x%x ==\n" % (name, va))
        if fn is None:
            f.write("no function at/containing address\n")
            continue
        try:
            fn.setName(name, ghidra.program.model.symbol.SourceType.USER_DEFINED)
        except Exception:
            pass
        res = ifc.decompileFunction(fn, 90, monitor)
        f.write("function=%s entry=%s success=%s\n" % (fn.getName(), fn.getEntryPoint(), res.decompileCompleted()))
        if res.decompileCompleted():
            f.write(str(res.getDecompiledFunction().getC()))
            f.write("\n")
        else:
            f.write(str(res.getErrorMessage()) + "\n")

ifc.dispose()
