package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class l extends v {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final e f2351k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final B.i f2352l;

    public l(e eVar, B.i iVar) {
        super(1);
        if (eVar == null || eVar.f2335d == null) {
            throw new IllegalArgumentException("Need curve with known group order");
        }
        this.f2351k = eVar;
        this.f2352l = iVar;
    }

    @Override // f1.v
    public final k o(k kVar, BigInteger bigInteger) {
        k kVarA;
        if (!this.f2351k.g(kVar.f2347a)) {
            throw new IllegalStateException();
        }
        BigInteger bigIntegerMod = bigInteger.mod(kVar.f2347a.f2335d);
        B.i iVar = this.f2352l;
        g1.b bVar = (g1.b) ((B.i) iVar.b).f24c;
        BigInteger bigInteger2 = bVar.f2377e;
        int i2 = bVar.g;
        BigInteger bigIntegerF = P.e.f(bigIntegerMod, bigInteger2, i2);
        BigInteger bigIntegerF2 = P.e.f(bigIntegerMod, bVar.f, i2);
        BigInteger[] bigIntegerArr = {bigIntegerMod.subtract(bigIntegerF.multiply(bVar.f2374a).add(bigIntegerF2.multiply(bVar.f2375c))), bigIntegerF.multiply(bVar.b).add(bigIntegerF2.multiply(bVar.f2376d)).negate()};
        BigInteger bigInteger3 = bigIntegerArr[0];
        BigInteger bigInteger4 = bigIntegerArr[1];
        boolean z2 = bigInteger3.signum() < 0;
        boolean z3 = bigInteger4.signum() < 0;
        BigInteger bigIntegerAbs = bigInteger3.abs();
        BigInteger bigIntegerAbs2 = bigInteger4.abs();
        int iH = v.h(Math.max(bigIntegerAbs.bitLength(), bigIntegerAbs2.bitLength()), 8, v.g);
        e eVar = kVar.f2347a;
        t tVar = (t) eVar.m(kVar, "bc_wnaf", new B.d(iH, kVar, eVar));
        k kVar2 = ((g1.a) kVar.f2347a.m(kVar, "bc_endo", new B.i(iVar, 17, kVar))).b;
        t tVar2 = (t) kVar2.f2347a.m(kVar2, "bc_wnaf", new B.i(tVar, 15, (C.g) iVar.f24c));
        int iMin = Math.min(8, tVar.f);
        int iMin2 = Math.min(8, tVar2.f);
        k[] kVarArr = z2 ? tVar.f2365d : tVar.f2364c;
        k[] kVarArr2 = z3 ? tVar2.f2365d : tVar2.f2364c;
        k[] kVarArr3 = z2 ? tVar.f2364c : tVar.f2365d;
        k[] kVarArr4 = z3 ? tVar2.f2364c : tVar2.f2365d;
        byte[] bArrE = v.e(iMin, bigIntegerAbs);
        byte[] bArrE2 = v.e(iMin2, bigIntegerAbs2);
        int iMax = Math.max(bArrE.length, bArrE2.length);
        k kVarJ = kVarArr[0].f2347a.j();
        int i3 = iMax - 1;
        int i4 = 0;
        k kVarU = kVarJ;
        while (i3 >= 0) {
            byte b = i3 < bArrE.length ? bArrE[i3] : (byte) 0;
            byte b2 = i3 < bArrE2.length ? bArrE2[i3] : (byte) 0;
            if ((b | b2) == 0) {
                i4++;
            } else {
                if (b != 0) {
                    kVarA = kVarJ.a((b < 0 ? kVarArr3 : kVarArr)[Math.abs((int) b) >>> 1]);
                } else {
                    kVarA = kVarJ;
                }
                if (b2 != 0) {
                    kVarA = kVarA.a((b2 < 0 ? kVarArr4 : kVarArr2)[Math.abs((int) b2) >>> 1]);
                }
                if (i4 > 0) {
                    kVarU = kVarU.s(i4);
                    i4 = 0;
                }
                kVarU = kVarU.u(kVarA);
            }
            i3--;
        }
        return i4 > 0 ? kVarU.s(i4) : kVarU;
    }
}
