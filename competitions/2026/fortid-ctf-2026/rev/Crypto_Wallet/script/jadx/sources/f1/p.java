package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final BigInteger f2355a;
    public final int b;

    public p(int i2, BigInteger bigInteger) {
        if (i2 < 0) {
            throw new IllegalArgumentException("scale may not be negative");
        }
        this.f2355a = bigInteger;
        this.b = i2;
    }

    public final p a(p pVar) {
        int i2 = pVar.b;
        int i3 = this.b;
        if (i3 == i2) {
            return new p(i3, this.f2355a.add(pVar.f2355a));
        }
        throw new IllegalArgumentException("Only SimpleBigDecimal of same scale allowed in arithmetic operations");
    }

    public final int b(BigInteger bigInteger) {
        return this.f2355a.compareTo(bigInteger.shiftLeft(this.b));
    }

    public final BigInteger c() {
        BigInteger bigInteger = a.b;
        p pVar = new p(1, bigInteger);
        int i2 = this.b;
        if (i2 < 0) {
            throw new IllegalArgumentException("scale may not be negative");
        }
        if (i2 != 1) {
            pVar = new p(i2, bigInteger.shiftLeft(i2 - 1));
        }
        p pVarA = a(pVar);
        return pVarA.f2355a.shiftRight(pVarA.b);
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof p)) {
            return false;
        }
        p pVar = (p) obj;
        return this.f2355a.equals(pVar.f2355a) && this.b == pVar.b;
    }

    public final int hashCode() {
        return this.f2355a.hashCode() ^ this.b;
    }

    public final String toString() {
        BigInteger bigInteger = this.f2355a;
        int i2 = this.b;
        if (i2 == 0) {
            return bigInteger.toString();
        }
        BigInteger bigIntegerShiftRight = bigInteger.shiftRight(i2);
        BigInteger bigIntegerSubtract = bigInteger.subtract(bigIntegerShiftRight.shiftLeft(i2));
        if (bigInteger.signum() == -1) {
            bigIntegerSubtract = a.b.shiftLeft(i2).subtract(bigIntegerSubtract);
        }
        if (bigIntegerShiftRight.signum() == -1 && !bigIntegerSubtract.equals(a.f2319a)) {
            bigIntegerShiftRight = bigIntegerShiftRight.add(a.b);
        }
        String string = bigIntegerShiftRight.toString();
        char[] cArr = new char[i2];
        String string2 = bigIntegerSubtract.toString(2);
        int length = string2.length();
        int i3 = i2 - length;
        for (int i4 = 0; i4 < i3; i4++) {
            cArr[i4] = '0';
        }
        for (int i5 = 0; i5 < length; i5++) {
            cArr[i3 + i5] = string2.charAt(i5);
        }
        String str = new String(cArr);
        StringBuffer stringBuffer = new StringBuffer(string);
        stringBuffer.append(".");
        stringBuffer.append(str);
        return stringBuffer.toString();
    }
}
