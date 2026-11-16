package f1;

import java.math.BigInteger;
import java.util.Random;

/* JADX INFO: loaded from: classes.dex */
public final class g extends v {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final BigInteger f2342k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final BigInteger f2343l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final BigInteger f2344m;

    public g(BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3) {
        super(2);
        this.f2342k = bigInteger;
        this.f2343l = bigInteger2;
        this.f2344m = bigInteger3;
    }

    @Override // f1.v
    public final v a(v vVar) {
        BigInteger bigIntegerAdd = this.f2344m.add(vVar.w());
        BigInteger bigInteger = this.f2342k;
        if (bigIntegerAdd.compareTo(bigInteger) >= 0) {
            bigIntegerAdd = bigIntegerAdd.subtract(bigInteger);
        }
        return new g(bigInteger, this.f2343l, bigIntegerAdd);
    }

    @Override // f1.v
    public final v b() {
        BigInteger bigIntegerAdd = this.f2344m.add(a.b);
        BigInteger bigInteger = this.f2342k;
        if (bigIntegerAdd.compareTo(bigInteger) == 0) {
            bigIntegerAdd = a.f2319a;
        }
        return new g(bigInteger, this.f2343l, bigIntegerAdd);
    }

    @Override // f1.v
    public final v d(v vVar) {
        return new g(this.f2342k, this.f2343l, y(this.f2344m, x(vVar.w())));
    }

    public final boolean equals(Object obj) {
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof g)) {
            return false;
        }
        g gVar = (g) obj;
        return this.f2342k.equals(gVar.f2342k) && this.f2344m.equals(gVar.f2344m);
    }

    @Override // f1.v
    public final int g() {
        return this.f2342k.bitLength();
    }

    public final int hashCode() {
        return this.f2342k.hashCode() ^ this.f2344m.hashCode();
    }

    @Override // f1.v
    public final v i() {
        return new g(this.f2342k, this.f2343l, x(this.f2344m));
    }

    @Override // f1.v
    public final v l(v vVar) {
        return new g(this.f2342k, this.f2343l, y(this.f2344m, vVar.w()));
    }

    @Override // f1.v
    public final v m(v vVar, v vVar2, v vVar3) {
        return new g(this.f2342k, this.f2343l, z(this.f2344m.multiply(vVar.w()).subtract(vVar2.w().multiply(vVar3.w()))));
    }

    @Override // f1.v
    public final v n(v vVar, v vVar2, v vVar3) {
        return new g(this.f2342k, this.f2343l, z(this.f2344m.multiply(vVar.w()).add(vVar2.w().multiply(vVar3.w()))));
    }

    @Override // f1.v
    public final v p() {
        BigInteger bigInteger = this.f2344m;
        if (bigInteger.signum() == 0) {
            return this;
        }
        BigInteger bigInteger2 = this.f2343l;
        BigInteger bigInteger3 = this.f2342k;
        return new g(bigInteger3, bigInteger2, bigInteger3.subtract(bigInteger));
    }

    @Override // f1.v
    public final v q() {
        BigInteger bigInteger;
        if (k() || j()) {
            return this;
        }
        BigInteger bigInteger2 = this.f2342k;
        if (!bigInteger2.testBit(0)) {
            throw new RuntimeException("not done yet");
        }
        int i2 = 1;
        boolean zTestBit = bigInteger2.testBit(1);
        BigInteger bigInteger3 = this.f2343l;
        BigInteger bigInteger4 = this.f2344m;
        Object obj = null;
        BigInteger bigInteger5 = a.b;
        if (zTestBit) {
            g gVar = new g(bigInteger2, bigInteger3, bigInteger4.modPow(bigInteger2.shiftRight(2).add(bigInteger5), bigInteger2));
            if (gVar.r().equals(this)) {
                return gVar;
            }
            return null;
        }
        boolean zTestBit2 = bigInteger2.testBit(2);
        BigInteger bigIntegerZ = a.f2320c;
        if (zTestBit2) {
            BigInteger bigIntegerModPow = bigInteger4.modPow(bigInteger2.shiftRight(3), bigInteger2);
            BigInteger bigIntegerY = y(bigIntegerModPow, bigInteger4);
            if (y(bigIntegerY, bigIntegerModPow).equals(bigInteger5)) {
                g gVar2 = new g(bigInteger2, bigInteger3, bigIntegerY);
                if (gVar2.r().equals(this)) {
                    return gVar2;
                }
                return null;
            }
            g gVar3 = new g(bigInteger2, bigInteger3, z(bigIntegerY.multiply(bigIntegerZ.modPow(bigInteger2.shiftRight(2), bigInteger2))));
            if (gVar3.r().equals(this)) {
                return gVar3;
            }
            return null;
        }
        BigInteger bigIntegerShiftRight = bigInteger2.shiftRight(1);
        if (!bigInteger4.modPow(bigIntegerShiftRight, bigInteger2).equals(bigInteger5)) {
            return null;
        }
        BigInteger bigIntegerShiftLeft = bigInteger4.shiftLeft(1);
        BigInteger bigInteger6 = this.f2342k;
        if (bigIntegerShiftLeft.compareTo(bigInteger6) >= 0) {
            bigIntegerShiftLeft = bigIntegerShiftLeft.subtract(bigInteger6);
        }
        BigInteger bigIntegerShiftLeft2 = bigIntegerShiftLeft.shiftLeft(1);
        BigInteger bigInteger7 = this.f2342k;
        if (bigIntegerShiftLeft2.compareTo(bigInteger7) >= 0) {
            bigIntegerShiftLeft2 = bigIntegerShiftLeft2.subtract(bigInteger7);
        }
        BigInteger bigIntegerAdd = bigIntegerShiftRight.add(bigInteger5);
        BigInteger bigIntegerSubtract = bigInteger2.subtract(bigInteger5);
        Random random = new Random();
        while (true) {
            BigInteger bigInteger8 = new BigInteger(bigInteger2.bitLength(), random);
            if (bigInteger8.compareTo(bigInteger2) >= 0 || !z(bigInteger8.multiply(bigInteger8).subtract(bigIntegerShiftLeft2)).modPow(bigIntegerShiftRight, bigInteger2).equals(bigIntegerSubtract)) {
                obj = obj;
                bigIntegerShiftRight = bigIntegerShiftRight;
            } else {
                int iBitLength = bigIntegerAdd.bitLength();
                int lowestSetBit = bigIntegerAdd.getLowestSetBit();
                int i3 = iBitLength - i2;
                bigIntegerShiftRight = bigIntegerShiftRight;
                BigInteger bigIntegerY2 = bigInteger5;
                BigInteger bigIntegerY3 = bigIntegerY2;
                BigInteger bigInteger9 = bigIntegerY3;
                bigIntegerZ = bigIntegerZ;
                random = random;
                BigInteger bigIntegerZ2 = bigInteger8;
                while (true) {
                    bigInteger = bigIntegerSubtract;
                    int i4 = lowestSetBit + 1;
                    bigIntegerY2 = y(bigIntegerY2, bigIntegerY3);
                    if (i3 < i4) {
                        break;
                    }
                    if (bigIntegerAdd.testBit(i3)) {
                        bigIntegerY3 = y(bigIntegerY2, bigInteger4);
                        BigInteger bigIntegerY4 = y(bigInteger9, bigIntegerZ2);
                        bigIntegerZ = z(bigIntegerZ2.multiply(bigIntegerZ).subtract(bigInteger8.multiply(bigIntegerY2)));
                        bigIntegerZ2 = z(bigIntegerZ2.multiply(bigIntegerZ2).subtract(bigIntegerY3.shiftLeft(1)));
                        bigInteger9 = bigIntegerY4;
                    } else {
                        BigInteger bigIntegerZ3 = z(bigInteger9.multiply(bigIntegerZ).subtract(bigIntegerY2));
                        BigInteger bigIntegerZ4 = z(bigIntegerZ2.multiply(bigIntegerZ).subtract(bigInteger8.multiply(bigIntegerY2)));
                        bigIntegerZ = z(bigIntegerZ.multiply(bigIntegerZ).subtract(bigIntegerY2.shiftLeft(1)));
                        bigIntegerZ2 = bigIntegerZ4;
                        bigInteger9 = bigIntegerZ3;
                        bigIntegerY3 = bigIntegerY2;
                    }
                    i3--;
                    bigIntegerSubtract = bigInteger;
                }
                BigInteger bigIntegerY5 = y(bigIntegerY2, bigInteger4);
                BigInteger bigIntegerZ5 = z(bigInteger9.multiply(bigIntegerZ).subtract(bigIntegerY2));
                BigInteger bigIntegerZ6 = z(bigIntegerZ2.multiply(bigIntegerZ).subtract(bigInteger8.multiply(bigIntegerY2)));
                BigInteger bigIntegerZ7 = z(bigIntegerY2.multiply(bigIntegerY5));
                for (int i5 = 1; i5 <= lowestSetBit; i5++) {
                    bigIntegerZ5 = y(bigIntegerZ5, bigIntegerZ6);
                    bigIntegerZ6 = z(bigIntegerZ6.multiply(bigIntegerZ6).subtract(bigIntegerZ7.shiftLeft(1)));
                    bigIntegerZ7 = z(bigIntegerZ7.multiply(bigIntegerZ7));
                }
                BigInteger[] bigIntegerArr = {bigIntegerZ5, bigIntegerZ6};
                BigInteger bigInteger10 = bigIntegerArr[0];
                i2 = 1;
                BigInteger bigIntegerSubtract2 = bigIntegerArr[1];
                if (y(bigIntegerSubtract2, bigIntegerSubtract2).equals(bigIntegerShiftLeft2)) {
                    if (bigIntegerSubtract2.testBit(0)) {
                        bigIntegerSubtract2 = bigInteger2.subtract(bigIntegerSubtract2);
                    }
                    return new g(bigInteger2, bigInteger3, bigIntegerSubtract2.shiftRight(1));
                }
                if (!bigInteger10.equals(bigInteger5) && !bigInteger10.equals(bigInteger)) {
                    return null;
                }
                bigIntegerSubtract = bigInteger;
                obj = null;
            }
        }
    }

    @Override // f1.v
    public final v r() {
        BigInteger bigInteger = this.f2344m;
        return new g(this.f2342k, this.f2343l, y(bigInteger, bigInteger));
    }

    @Override // f1.v
    public final v s(v vVar, v vVar2) {
        BigInteger bigIntegerW = vVar.w();
        BigInteger bigIntegerW2 = vVar2.w();
        BigInteger bigInteger = this.f2344m;
        return new g(this.f2342k, this.f2343l, z(bigInteger.multiply(bigInteger).add(bigIntegerW.multiply(bigIntegerW2))));
    }

    @Override // f1.v
    public final v u(v vVar) {
        BigInteger bigIntegerSubtract = this.f2344m.subtract(vVar.w());
        int iSignum = bigIntegerSubtract.signum();
        BigInteger bigInteger = this.f2342k;
        if (iSignum < 0) {
            bigIntegerSubtract = bigIntegerSubtract.add(bigInteger);
        }
        return new g(bigInteger, this.f2343l, bigIntegerSubtract);
    }

    @Override // f1.v
    public final BigInteger w() {
        return this.f2344m;
    }

    public final BigInteger x(BigInteger bigInteger) {
        boolean z2 = true;
        int i2 = j1.a.f2828a;
        BigInteger bigInteger2 = this.f2342k;
        int i3 = 0;
        if (!bigInteger2.testBit(0)) {
            throw new IllegalArgumentException("'M' must be odd");
        }
        if (bigInteger2.signum() != 1) {
            throw new ArithmeticException("BigInteger: modulus not positive");
        }
        BigInteger bigIntegerMod = (bigInteger.signum() < 0 || bigInteger.bitLength() > bigInteger2.bitLength()) ? bigInteger.mod(bigInteger2) : bigInteger;
        int iBitLength = bigInteger2.bitLength();
        int[] iArrR = P.e.r(iBitLength, bigInteger2);
        int[] iArrR2 = P.e.r(iBitLength, bigIntegerMod);
        int length = iArrR.length;
        int[] iArr = new int[length];
        int length2 = iArrR.length;
        int iNumberOfLeadingZeros = (length2 << 5) - Integer.numberOfLeadingZeros(iArrR[length2 - 1]);
        int i4 = (iNumberOfLeadingZeros + 29) / 30;
        int[] iArr2 = new int[i4];
        int[] iArr3 = new int[i4];
        int[] iArr4 = new int[i4];
        int[] iArr5 = new int[i4];
        int[] iArr6 = new int[i4];
        iArr3[0] = 1;
        P.e.o(iNumberOfLeadingZeros, iArrR2, iArr5);
        P.e.o(iNumberOfLeadingZeros, iArrR, iArr6);
        System.arraycopy(iArr6, 0, iArr4, 0, i4);
        int i5 = iArr6[0];
        int i6 = (2 - (i5 * i5)) * i5;
        int i7 = (2 - (i5 * i6)) * i6;
        int i8 = (2 - (i5 * i7)) * i7;
        int i9 = (2 - (i5 * i8)) * i8;
        int i10 = (int) (((((long) iNumberOfLeadingZeros) * 150964) + 99243) >>> 16);
        int i11 = 0;
        int i12 = 0;
        while (i11 < i10) {
            int i13 = iArr4[i3];
            int i14 = iArr5[i3];
            int i15 = i3;
            int i16 = i15;
            int i17 = 1073741824;
            int i18 = 1073741824;
            while (i3 < 30) {
                int i19 = i12 >> 31;
                int i20 = i10;
                int i21 = -(i14 & 1);
                int i22 = i15;
                int i23 = i14 - ((i13 ^ i19) & i21);
                int i24 = i16 - ((i18 ^ i19) & i21);
                int i25 = i17 - ((i22 ^ i19) & i21);
                int i26 = i21 & (~i19);
                i12 = (i12 ^ i26) + 1;
                i13 += i23 & i26;
                i18 += i24 & i26;
                int i27 = (i26 & i25) + i22;
                i14 = i23 >> 1;
                i16 = i24 >> 1;
                i17 = i25 >> 1;
                i3++;
                i15 = i27;
                i10 = i20;
                iNumberOfLeadingZeros = iNumberOfLeadingZeros;
            }
            int i28 = i10;
            int i29 = iNumberOfLeadingZeros;
            int[] iArr7 = {i18, i15, i16, i17};
            int i30 = iArr7[0];
            int i31 = iArr7[1];
            int i32 = iArr7[2];
            int i33 = iArr7[3];
            int i34 = i4 - 1;
            int i35 = iArr2[i34] >> 31;
            int i36 = iArr3[i34] >> 31;
            int i37 = (i30 & i35) + (i31 & i36);
            int i38 = (i32 & i35) + (i33 & i36);
            int i39 = iArr6[0];
            int i40 = length;
            int[] iArr8 = iArr;
            int i41 = i11;
            long j2 = i30;
            int[] iArr9 = iArr4;
            int[] iArr10 = iArr5;
            long j3 = iArr2[0];
            long j4 = i31;
            long j5 = iArr3[0];
            long j6 = (j4 * j5) + (j2 * j3);
            long j7 = i32;
            long j8 = j3 * j7;
            long j9 = i33;
            long j10 = (j5 * j9) + j8;
            int i42 = i38 - (((((int) j10) * i9) + i38) & 1073741823);
            long j11 = i39;
            int i43 = i9;
            long j12 = i37 - (((((int) j6) * i9) + i37) & 1073741823);
            long j13 = (j11 * j12) + j6;
            long j14 = i42;
            long j15 = j13 >> 30;
            long j16 = ((j11 * j14) + j10) >> 30;
            int i44 = 1;
            while (i44 < i4) {
                int i45 = iArr6[i44];
                int i46 = i4;
                int[] iArr11 = iArr2;
                int[] iArr12 = iArr3;
                long j17 = iArr2[i44];
                long j18 = iArr3[i44];
                long j19 = j16;
                long j20 = i45;
                long j21 = (j20 * j12) + (j4 * j18) + (j2 * j17) + j15;
                long j22 = (j20 * j14) + (j18 * j9) + (j17 * j7) + j19;
                int i47 = i44 - 1;
                iArr11[i47] = ((int) j21) & 1073741823;
                j15 = j21 >> 30;
                iArr12[i47] = ((int) j22) & 1073741823;
                j16 = j22 >> 30;
                i44++;
                i4 = i46;
                i34 = i34;
                iArr2 = iArr11;
                iArr3 = iArr12;
            }
            int i48 = i4;
            int i49 = i34;
            int[] iArr13 = iArr2;
            int[] iArr14 = iArr3;
            iArr13[i49] = (int) j15;
            iArr14[i49] = (int) j16;
            int i50 = iArr7[0];
            int i51 = iArr7[1];
            int i52 = iArr7[2];
            int i53 = iArr7[3];
            long j23 = i50;
            long j24 = iArr9[0];
            long j25 = i51;
            long j26 = iArr10[0];
            long j27 = (j25 * j26) + (j23 * j24);
            long j28 = i52;
            long j29 = i53;
            long j30 = (j26 * j29) + (j24 * j28);
            long j31 = j27 >> 30;
            long j32 = j30 >> 30;
            int i54 = i48;
            int i55 = 1;
            while (i55 < i54) {
                int i56 = i54;
                long j33 = iArr9[i55];
                long j34 = j23 * j33;
                long j35 = j23;
                long j36 = iArr10[i55];
                long j37 = (j25 * j36) + j34 + j31;
                long j38 = (j36 * j29) + (j33 * j28) + j32;
                int i57 = i55 - 1;
                iArr9[i57] = ((int) j37) & 1073741823;
                j31 = j37 >> 30;
                iArr10[i57] = ((int) j38) & 1073741823;
                j32 = j38 >> 30;
                i55++;
                i54 = i56;
                j23 = j35;
            }
            iArr9[i49] = (int) j31;
            iArr10[i49] = (int) j32;
            i11 = i41 + 30;
            z2 = true;
            i9 = i43;
            i4 = i54;
            length = i40;
            i10 = i28;
            iArr = iArr8;
            iNumberOfLeadingZeros = i29;
            iArr4 = iArr9;
            iArr5 = iArr10;
            iArr2 = iArr13;
            iArr3 = iArr14;
            i3 = 0;
        }
        int i58 = length;
        int[] iArr15 = iArr;
        int i59 = i4;
        int i60 = iNumberOfLeadingZeros;
        int[] iArr16 = iArr2;
        int[] iArr17 = iArr4;
        int[] iArr18 = iArr5;
        int i61 = i59 - 1;
        int i62 = iArr17[i61] >> 31;
        int i63 = 0;
        int i64 = 0;
        while (i63 < i61) {
            int i65 = ((iArr17[i63] ^ i62) - i62) + i64;
            iArr17[i63] = i65 & 1073741823;
            i63++;
            i64 = i65 >> 30;
        }
        iArr17[i61] = ((iArr17[i61] ^ i62) - i62) + i64;
        int i66 = iArr16[i61] >> 31;
        int i67 = 0;
        int i68 = 0;
        while (i67 < i61) {
            int i69 = (((iArr16[i67] + (iArr6[i67] & i66)) ^ i62) - i62) + i68;
            iArr16[i67] = i69 & 1073741823;
            i67++;
            i68 = i69 >> 30;
        }
        int i70 = (((iArr16[i61] + (i66 & iArr6[i61])) ^ i62) - i62) + i68;
        iArr16[i61] = i70;
        int i71 = i70 >> 31;
        int i72 = 0;
        int i73 = 0;
        while (i72 < i61) {
            int i74 = iArr16[i72] + (iArr6[i72] & i71) + i73;
            iArr16[i72] = i74 & 1073741823;
            i72++;
            i73 = i74 >> 30;
        }
        iArr16[i61] = iArr16[i61] + (i71 & iArr6[i61]) + i73;
        long j39 = 0;
        int i75 = i60;
        int i76 = 0;
        int i77 = 0;
        int i78 = 0;
        while (i75 > 0) {
            while (i76 < Math.min(32, i75)) {
                j39 |= ((long) iArr16[i77]) << i76;
                i76 += 30;
                i77++;
            }
            iArr15[i78] = (int) j39;
            j39 >>>= 32;
            i76 -= 32;
            i75 -= 32;
            i78++;
        }
        int i79 = 1;
        int i80 = 0;
        if ((P.e.p(i59, 1, iArr17) & P.e.p(i59, 0, iArr18)) == 0) {
            throw new ArithmeticException("BigInteger not invertible.");
        }
        byte[] bArr = new byte[i58 << 2];
        while (i80 < i58) {
            int i81 = iArr15[i80];
            if (i81 != 0) {
                int i82 = ((i58 - 1) - i80) << 2;
                bArr[i82] = (byte) (i81 >>> 24);
                bArr[i82 + 1] = (byte) (i81 >>> 16);
                bArr[i82 + 2] = (byte) (i81 >>> 8);
                bArr[i82 + 3] = (byte) i81;
            }
            i80++;
            i79 = 1;
        }
        return new BigInteger(i79, bArr);
    }

    public final BigInteger y(BigInteger bigInteger, BigInteger bigInteger2) {
        return z(bigInteger.multiply(bigInteger2));
    }

    public final BigInteger z(BigInteger bigInteger) {
        BigInteger bigInteger2 = this.f2342k;
        BigInteger bigInteger3 = this.f2343l;
        if (bigInteger3 == null) {
            return bigInteger.mod(bigInteger2);
        }
        boolean z2 = bigInteger.signum() < 0;
        if (z2) {
            bigInteger = bigInteger.abs();
        }
        int iBitLength = bigInteger2.bitLength();
        boolean zEquals = bigInteger3.equals(a.b);
        while (bigInteger.bitLength() > iBitLength + 1) {
            BigInteger bigIntegerShiftRight = bigInteger.shiftRight(iBitLength);
            BigInteger bigIntegerSubtract = bigInteger.subtract(bigIntegerShiftRight.shiftLeft(iBitLength));
            if (!zEquals) {
                bigIntegerShiftRight = bigIntegerShiftRight.multiply(bigInteger3);
            }
            bigInteger = bigIntegerShiftRight.add(bigIntegerSubtract);
        }
        while (bigInteger.compareTo(bigInteger2) >= 0) {
            bigInteger = bigInteger.subtract(bigInteger2);
        }
        return (!z2 || bigInteger.signum() == 0) ? bigInteger : bigInteger2.subtract(bigInteger);
    }
}
