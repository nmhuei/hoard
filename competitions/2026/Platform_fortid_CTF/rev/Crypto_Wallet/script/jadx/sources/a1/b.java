package a1;

import B.i;
import f1.e;
import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class b extends b1.c {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ int f890c;

    public /* synthetic */ b(int i2) {
        this.f890c = i2;
    }

    @Override // b1.c
    public final e a() {
        switch (this.f890c) {
            case 0:
                return new f1.d(c.a("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC73"), c.a("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFAC70"), c.a("B4E134D3FB59EB8BAB57274904664D5AF50388BA"), c.a("0100000000000000000000351EE786A818F3A1A16B"), BigInteger.valueOf(1L));
            case 1:
                BigInteger bigIntegerA = c.a("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFEE37");
                BigInteger bigInteger = f1.a.f2319a;
                BigInteger bigIntegerValueOf = BigInteger.valueOf(3L);
                BigInteger bigIntegerA2 = c.a("FFFFFFFFFFFFFFFFFFFFFFFE26F2FC170F69466A74DEFD8D");
                BigInteger bigIntegerValueOf2 = BigInteger.valueOf(1L);
                BigInteger bigInteger2 = new BigInteger("bb85691939b869c1d087f601554b96b80cb4f55b35f433c2", 16);
                new BigInteger("3d84f26c12238d7b4f3d516613c1759033b1a5800175d0b1", 16);
                return c.c(new f1.d(bigIntegerA, bigInteger, bigIntegerValueOf, bigIntegerA2, bigIntegerValueOf2), new i(bigInteger2, 19, new g1.b(new BigInteger[]{new BigInteger("71169be7330b3038edb025f1", 16), new BigInteger("-b3fb3400dec5c4adceb8655c", 16)}, new BigInteger[]{new BigInteger("12511cfe811d0f4e6bc688b4d", 16), new BigInteger("71169be7330b3038edb025f1", 16)}, new BigInteger("71169be7330b3038edb025f1d0f9", 16), new BigInteger("b3fb3400dec5c4adceb8655d4c94", 16), 208)));
            default:
                return new f1.d(c.a("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFFFFFFFFFFFF"), c.a("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFFFFFFFFFFFC"), c.a("64210519E59C80E70FA7E9AB72243049FEB8DEECC146B9B1"), c.a("FFFFFFFFFFFFFFFFFFFFFFFF99DEF836146BC9B1B4D22831"), BigInteger.valueOf(1L));
        }
    }

    @Override // b1.c
    public final b1.b b() {
        switch (this.f890c) {
            case 0:
                byte[] bArrA = k1.b.a("B99B99B099B323E02709A4D696E6768756151751");
                e eVarC = c();
                return new b1.b(eVarC, c.b(eVarC, "0452DCB034293A117E1F4FF11B30F7199D3144CE6DFEAFFEF2E331F296E071FA0DF9982CFEA7D43F2E"), eVarC.f2335d, eVarC.f2336e, bArrA);
            case 1:
                e eVarC2 = c();
                return new b1.b(eVarC2, c.b(eVarC2, "04DB4FF10EC057E9AE26B07D0280B7F4341DA5D1B1EAE06C7D9B2F2F6D9C5628A7844163D015BE86344082AA88D95E2F9D"), eVarC2.f2335d, eVarC2.f2336e, null);
            default:
                byte[] bArrA2 = k1.b.a("3045AE6FC8422F64ED579528D38120EAE12196D5");
                e eVarC3 = c();
                return new b1.b(eVarC3, c.b(eVarC3, "04188DA80EB03090F67CBF20EB43A18800F4FF0AFD82FF101207192B95FFC8DA78631011ED6B24CDD573F977A11E794811"), eVarC3.f2335d, eVarC3.f2336e, bArrA2);
        }
    }
}
