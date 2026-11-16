package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public abstract class v implements a {
    public static final int[] g = {13, 41, 121, 337, 897, 2305};

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final byte[] f2368h = new byte[0];

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final int[] f2369i = new int[0];

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final k[] f2370j = new k[0];
    public final /* synthetic */ int f;

    public static byte[] e(int i2, BigInteger bigInteger) {
        byte[] bArr = f2368h;
        if (i2 == 2) {
            if (bigInteger.signum() == 0) {
                return bArr;
            }
            BigInteger bigIntegerAdd = bigInteger.shiftLeft(1).add(bigInteger);
            int iBitLength = bigIntegerAdd.bitLength();
            int i3 = iBitLength - 1;
            byte[] bArr2 = new byte[i3];
            BigInteger bigIntegerXor = bigIntegerAdd.xor(bigInteger);
            int i4 = 1;
            while (i4 < i3) {
                if (bigIntegerXor.testBit(i4)) {
                    bArr2[i4 - 1] = (byte) (bigInteger.testBit(i4) ? -1 : 1);
                    i4++;
                }
                i4++;
            }
            bArr2[iBitLength - 2] = 1;
            return bArr2;
        }
        if (i2 < 2 || i2 > 8) {
            throw new IllegalArgumentException("'width' must be in the range [2, 8]");
        }
        if (bigInteger.signum() == 0) {
            return bArr;
        }
        int iBitLength2 = bigInteger.bitLength() + 1;
        byte[] bArr3 = new byte[iBitLength2];
        int i5 = 1 << i2;
        int i6 = i5 - 1;
        int i7 = i5 >>> 1;
        int i8 = 0;
        int i9 = 0;
        boolean z2 = false;
        while (i8 <= bigInteger.bitLength()) {
            if (bigInteger.testBit(i8) == z2) {
                i8++;
            } else {
                bigInteger = bigInteger.shiftRight(i8);
                int iIntValue = bigInteger.intValue() & i6;
                if (z2) {
                    iIntValue++;
                }
                z2 = (iIntValue & i7) != 0;
                if (z2) {
                    iIntValue -= i5;
                }
                if (i9 > 0) {
                    i8--;
                }
                int i10 = i9 + i8;
                bArr3[i10] = (byte) iIntValue;
                i9 = i10 + 1;
                i8 = i2;
            }
        }
        if (iBitLength2 <= i9) {
            return bArr3;
        }
        byte[] bArr4 = new byte[i9];
        System.arraycopy(bArr3, 0, bArr4, 0, i9);
        return bArr4;
    }

    public static int h(int i2, int i3, int[] iArr) {
        int i4 = 0;
        while (i4 < iArr.length && i2 >= iArr[i4]) {
            i4++;
        }
        return Math.max(2, Math.min(i3, i4 + 2));
    }

    public abstract v a(v vVar);

    public abstract v b();

    public int c() {
        return w().bitLength();
    }

    public abstract v d(v vVar);

    public byte[] f() {
        int iG = (g() + 7) / 8;
        BigInteger bigIntegerW = w();
        int i2 = j1.a.f2828a;
        byte[] byteArray = bigIntegerW.toByteArray();
        if (byteArray.length == iG) {
            return byteArray;
        }
        int i3 = 0;
        if (byteArray[0] == 0 && byteArray.length != 1) {
            i3 = 1;
        }
        int length = byteArray.length - i3;
        if (length > iG) {
            throw new IllegalArgumentException("standard length exceeded for value");
        }
        byte[] bArr = new byte[iG];
        System.arraycopy(byteArray, i3, bArr, iG - length, length);
        return bArr;
    }

    public abstract int g();

    public abstract v i();

    public boolean j() {
        return c() == 1;
    }

    public boolean k() {
        return w().signum() == 0;
    }

    public abstract v l(v vVar);

    public abstract v m(v vVar, v vVar2, v vVar3);

    public abstract v n(v vVar, v vVar2, v vVar3);

    public abstract k o(k kVar, BigInteger bigInteger);

    public abstract v p();

    public abstract v q();

    public abstract v r();

    public abstract v s(v vVar, v vVar2);

    public v t(int i2) {
        v vVarR = this;
        for (int i3 = 0; i3 < i2; i3++) {
            vVarR = vVarR.r();
        }
        return vVarR;
    }

    public String toString() {
        switch (this.f) {
            case 2:
                return w().toString(16);
            default:
                return super.toString();
        }
    }

    public abstract v u(v vVar);

    public boolean v() {
        return w().testBit(0);
    }

    public abstract BigInteger w();
}
