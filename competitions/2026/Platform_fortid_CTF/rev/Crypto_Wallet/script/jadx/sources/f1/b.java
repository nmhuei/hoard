package f1;

import java.math.BigInteger;
import java.security.SecureRandom;

/* JADX INFO: loaded from: classes.dex */
public abstract class b extends e {
    /* JADX WARN: Code duplicated, block: B:18:0x0033  */
    /* JADX WARN: Illegal instructions before constructor call */
    public b(BigInteger bigInteger) {
        h1.e eVar;
        h1.e eVar2 = h1.b.f2433a;
        int iBitLength = bigInteger.bitLength();
        if (bigInteger.signum() <= 0 || iBitLength < 2) {
            throw new IllegalArgumentException("'characteristic' must be >= 2");
        }
        if (iBitLength < 3) {
            int i2 = j1.a.f2828a;
            if (bigInteger.bitLength() > 31) {
                throw new ArithmeticException("BigInteger out of int range");
            }
            int iIntValue = bigInteger.intValue();
            if (iIntValue == 2) {
                eVar = h1.b.f2433a;
            } else if (iIntValue != 3) {
                eVar = new h1.e(bigInteger);
            } else {
                eVar = h1.b.b;
            }
        } else {
            eVar = new h1.e(bigInteger);
        }
        super(eVar);
    }

    @Override // f1.e
    public final k f(int i2, BigInteger bigInteger) {
        v vVarH = h(bigInteger);
        v vVarQ = vVarH.r().a(this.b).l(vVarH).a(this.f2334c).q();
        if (vVarQ == null) {
            throw new IllegalArgumentException("Invalid point compression");
        }
        if (vVarQ.v() != (i2 == 1)) {
            vVarQ = vVarQ.p();
        }
        return new j((d) this, vVarH, vVarQ);
    }

    @Override // f1.e
    public final v n(SecureRandom secureRandom) {
        BigInteger bigIntegerA;
        BigInteger bigIntegerB = this.f2333a.b();
        while (true) {
            bigIntegerA = j1.a.a(bigIntegerB.bitLength(), secureRandom);
            if (bigIntegerA.signum() > 0 && bigIntegerA.compareTo(bigIntegerB) < 0) {
                break;
            }
        }
        v vVarH = h(bigIntegerA);
        while (true) {
            BigInteger bigIntegerA2 = j1.a.a(bigIntegerB.bitLength(), secureRandom);
            if (bigIntegerA2.signum() > 0 && bigIntegerA2.compareTo(bigIntegerB) < 0) {
                return vVarH.l(h(bigIntegerA2));
            }
        }
    }
}
