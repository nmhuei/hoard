package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public abstract class q {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final BigInteger f2356a;
    public static final BigInteger b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final B.i[] f2357c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final byte[][] f2358d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final B.i[] f2359e;
    public static final byte[][] f;

    static {
        BigInteger bigInteger = a.b;
        BigInteger bigIntegerNegate = bigInteger.negate();
        f2356a = bigIntegerNegate;
        b = a.f2320c.negate();
        BigInteger bigInteger2 = a.f2321d;
        BigInteger bigIntegerNegate2 = bigInteger2.negate();
        BigInteger bigInteger3 = a.f2319a;
        int i2 = 16;
        f2357c = new B.i[]{null, new B.i(bigInteger, i2, bigInteger3), null, new B.i(bigIntegerNegate2, i2, bigIntegerNegate), null, new B.i(bigIntegerNegate, i2, bigIntegerNegate), null, new B.i(bigInteger, i2, bigIntegerNegate), null, new B.i(bigIntegerNegate, i2, bigInteger), null, new B.i(bigInteger, i2, bigInteger), null, new B.i(bigInteger2, i2, bigInteger), null, new B.i(bigIntegerNegate, i2, bigInteger3)};
        f2358d = new byte[][]{null, new byte[]{1}, null, new byte[]{-1, 0, 1}, null, new byte[]{1, 0, 1}, null, new byte[]{-1, 0, 0, 1}};
        int i3 = 16;
        f2359e = new B.i[]{null, new B.i(bigInteger, i3, bigInteger3), null, new B.i(bigIntegerNegate2, i3, bigInteger), null, new B.i(bigIntegerNegate, i3, bigInteger), null, new B.i(bigInteger, i3, bigInteger), null, new B.i(bigIntegerNegate, i3, bigIntegerNegate), null, new B.i(bigInteger, i3, bigIntegerNegate), null, new B.i(bigInteger2, i3, bigIntegerNegate), null, new B.i(bigIntegerNegate, i3, bigInteger3)};
        f = new byte[][]{null, new byte[]{1}, null, new byte[]{-1, 0, 1}, null, new byte[]{1, 0, 1}, null, new byte[]{-1, 0, 0, -1}};
    }

    public static p a(BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3, byte b2, int i2) {
        int i3 = (i2 + 5) / 2;
        BigInteger bigIntegerMultiply = bigInteger2.multiply(bigInteger.shiftRight(((i2 - (i3 + 10)) - 2) + b2));
        BigInteger bigIntegerAdd = bigIntegerMultiply.add(bigInteger3.multiply(bigIntegerMultiply.shiftRight(i2)));
        BigInteger bigIntegerShiftRight = bigIntegerAdd.shiftRight(i3);
        if (bigIntegerAdd.testBit(i3 - 1)) {
            bigIntegerShiftRight = bigIntegerShiftRight.add(a.b);
        }
        return new p(10, bigIntegerShiftRight);
    }

    public static BigInteger[] b(byte b2, int i2, boolean z2) {
        BigInteger bigInteger;
        BigInteger bigIntegerSubtract;
        if (b2 != 1 && b2 != -1) {
            throw new IllegalArgumentException("mu must be 1 or -1");
        }
        if (z2) {
            bigInteger = a.f2320c;
            bigIntegerSubtract = BigInteger.valueOf(b2);
        } else {
            bigInteger = a.f2319a;
            bigIntegerSubtract = a.b;
        }
        int i3 = 1;
        while (i3 < i2) {
            i3++;
            BigInteger bigInteger2 = bigIntegerSubtract;
            bigIntegerSubtract = (b2 < 0 ? bigIntegerSubtract.negate() : bigIntegerSubtract).subtract(bigInteger.shiftLeft(1));
            bigInteger = bigInteger2;
        }
        return new BigInteger[]{bigInteger, bigIntegerSubtract};
    }

    public static BigInteger[] c(c cVar) {
        int i2;
        if (!cVar.o()) {
            throw new IllegalArgumentException("si is defined for Koblitz curves only");
        }
        int iIntValue = cVar.b.w().intValue();
        BigInteger bigInteger = cVar.f2336e;
        byte b2 = (byte) (iIntValue == 0 ? -1 : 1);
        if (bigInteger != null) {
            if (bigInteger.equals(a.f2320c)) {
                i2 = 1;
            } else if (bigInteger.equals(a.f2322e)) {
                i2 = 2;
            }
            BigInteger[] bigIntegerArrB = b(b2, (cVar.f2324j + 3) - iIntValue, false);
            if (b2 == 1) {
                bigIntegerArrB[0] = bigIntegerArrB[0].negate();
                bigIntegerArrB[1] = bigIntegerArrB[1].negate();
            }
            BigInteger bigInteger2 = a.b;
            return new BigInteger[]{bigInteger2.add(bigIntegerArrB[1]).shiftRight(i2), bigInteger2.add(bigIntegerArrB[0]).shiftRight(i2).negate()};
        }
        throw new IllegalArgumentException("h (Cofactor) must be 2 or 4");
    }
}
