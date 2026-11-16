import sys
sys.path.append('script')
from dumper import leak_str
import capstone

def dump_range(start, end):
    data = bytearray(end - start)
    cur = start
    while cur < end:
        chunk = leak_str(cur)
        if chunk:
            for i, b in enumerate(chunk):
                if cur + i < end:
                    data[cur + i - start] = b
            cur += len(chunk)
        # null byte was at cur
        if cur < end:
            data[cur - start] = 0
            cur += 1
    return bytes(data)

if __name__ == '__main__':
    start_addr = 0x401240
    end_addr = 0x401600
    print(f"Dumping {hex(start_addr)} to {hex(end_addr)}...")
    code = dump_range(start_addr, end_addr)
    
    with open('script/binary_dump.bin', 'wb') as f:
        f.write(code)
    
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    with open('script/disasm.txt', 'w') as f:
        for ins in md.disasm(code, start_addr):
            line = f"0x{ins.address:x}:\t{ins.mnemonic}\t{ins.op_str}\n"
            f.write(line)
    print("Disassembly saved to script/disasm.txt!")
