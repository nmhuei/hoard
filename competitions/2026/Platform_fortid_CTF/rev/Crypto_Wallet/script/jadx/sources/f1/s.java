package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class s extends v {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final /* synthetic */ int f2362k;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ s(int i2) {
        super(1);
        this.f2362k = i2;
    }

    /* JADX WARN: Code duplicated, block: B:66:0x0156  */
    /* JADX WARN: Code duplicated, block: B:72:0x0167  */
    @Override // f1.v
    public final k o(k kVar, BigInteger bigInteger) {
        k kVarA;
        BigInteger[] bigIntegerArr;
        BigInteger bigIntegerSubtract;
        p pVar;
        p pVarA;
        p pVar2;
        int i2;
        byte b;
        BigInteger bigIntegerAdd;
        BigInteger bigIntegerShiftRight = bigInteger;
        switch (this.f2362k) {
            case 0:
                int iH = v.h(bigInteger.bitLength(), 16, v.g);
                e eVar = kVar.f2347a;
                t tVar = (t) eVar.m(kVar, "bc_wnaf", new B.d(iH, kVar, eVar));
                k[] kVarArr = tVar.f2364c;
                k[] kVarArr2 = tVar.f2365d;
                int i3 = tVar.f;
                int[] iArr = v.f2369i;
                if (i3 == 2) {
                    if ((bigInteger.bitLength() >>> 16) != 0) {
                        throw new IllegalArgumentException("'k' must have bitlength < 2^16");
                    }
                    if (bigInteger.signum() != 0) {
                        BigInteger bigIntegerAdd2 = bigIntegerShiftRight.shiftLeft(1).add(bigIntegerShiftRight);
                        int iBitLength = bigIntegerAdd2.bitLength();
                        int i4 = iBitLength >> 1;
                        int[] iArr2 = new int[i4];
                        BigInteger bigIntegerXor = bigIntegerAdd2.xor(bigIntegerShiftRight);
                        int i5 = iBitLength - 1;
                        int i6 = 1;
                        int i7 = 0;
                        int i8 = 0;
                        while (i6 < i5) {
                            if (bigIntegerXor.testBit(i6)) {
                                iArr2[i7] = ((bigIntegerShiftRight.testBit(i6) ? -1 : 1) << 16) | i8;
                                i6++;
                                i8 = 1;
                                i7++;
                            } else {
                                i8++;
                            }
                            i6++;
                        }
                        int i9 = i7 + 1;
                        iArr2[i7] = 65536 | i8;
                        if (i4 > i9) {
                            iArr = new int[i9];
                            System.arraycopy(iArr2, 0, iArr, 0, i9);
                        } else {
                            iArr = iArr2;
                        }
                    }
                } else {
                    if (i3 < 2 || i3 > 16) {
                        throw new IllegalArgumentException("'width' must be in the range [2, 16]");
                    }
                    if ((bigInteger.bitLength() >>> 16) != 0) {
                        throw new IllegalArgumentException("'k' must have bitlength < 2^16");
                    }
                    if (bigInteger.signum() != 0) {
                        int i10 = 1;
                        int iBitLength2 = (bigInteger.bitLength() / i3) + 1;
                        int[] iArr3 = new int[iBitLength2];
                        int i11 = 1 << i3;
                        int i12 = i11 - 1;
                        int i13 = i11 >>> 1;
                        boolean z2 = false;
                        int i14 = 0;
                        int i15 = 0;
                        while (i14 <= bigIntegerShiftRight.bitLength()) {
                            if (bigIntegerShiftRight.testBit(i14) == z2) {
                                i14 += i10;
                            } else {
                                bigIntegerShiftRight = bigIntegerShiftRight.shiftRight(i14);
                                int iIntValue = bigIntegerShiftRight.intValue() & i12;
                                if (z2) {
                                    iIntValue += i10;
                                }
                                z2 = (iIntValue & i13) != 0;
                                if (z2) {
                                    iIntValue -= i11;
                                }
                                if (i15 > 0) {
                                    i14--;
                                }
                                iArr3[i15] = (iIntValue << 16) | i14;
                                i14 = i3;
                                i15++;
                                i10 = 1;
                            }
                        }
                        if (iBitLength2 > i15) {
                            int[] iArr4 = new int[i15];
                            System.arraycopy(iArr3, 0, iArr4, 0, i15);
                            iArr = iArr4;
                        } else {
                            iArr = iArr3;
                        }
                    }
                }
                k kVarJ = kVar.f2347a.j();
                int length = iArr.length;
                if (length > 1) {
                    length--;
                    int i16 = iArr[length];
                    int i17 = i16 >> 16;
                    int i18 = i16 & 65535;
                    int iAbs = Math.abs(i17);
                    k[] kVarArr3 = i17 < 0 ? kVarArr2 : kVarArr;
                    if ((iAbs << 2) < (1 << i3)) {
                        int iNumberOfLeadingZeros = Integer.numberOfLeadingZeros(iAbs);
                        int i19 = i3 - (32 - iNumberOfLeadingZeros);
                        kVarA = kVarArr3[((1 << (i3 - 1)) - 1) >>> 1].a(kVarArr3[(((iAbs ^ (1 << (31 - iNumberOfLeadingZeros))) << i19) + 1) >>> 1]);
                        i18 -= i19;
                    } else {
                        kVarA = kVarArr3[iAbs >>> 1];
                    }
                    kVarJ = kVarA.s(i18);
                }
                while (length > 0) {
                    length--;
                    int i20 = iArr[length];
                    int i21 = i20 >> 16;
                    kVarJ = kVarJ.u((i21 < 0 ? kVarArr2 : kVarArr)[Math.abs(i21) >>> 1]).s(i20 & 65535);
                }
                return kVarJ;
            default:
                if (!(kVar instanceof i)) {
                    throw new IllegalArgumentException("Only ECPoint.AbstractF2m can be used in WTauNafMultiplier");
                }
                i iVar = (i) kVar;
                c cVar = (c) iVar.f2347a;
                byte bByteValue = cVar.b.w().byteValue();
                BigInteger bigInteger2 = q.f2356a;
                byte b2 = (byte) (bByteValue == 0 ? -1 : 1);
                int i22 = cVar.f2324j;
                synchronized (cVar) {
                    try {
                        if (cVar.f2323i == null) {
                            cVar.f2323i = q.c(cVar);
                        }
                        bigIntegerArr = cVar.f2323i;
                    } catch (Throwable th) {
                        throw th;
                    }
                }
                BigInteger bigIntegerAdd3 = b2 == 1 ? bigIntegerArr[0].add(bigIntegerArr[1]) : bigIntegerArr[0].subtract(bigIntegerArr[1]);
                if (cVar.o()) {
                    BigInteger bigInteger3 = a.b;
                    bigIntegerSubtract = bigInteger3.shiftLeft(i22).add(bigInteger3).subtract(cVar.f2335d.multiply(cVar.f2336e));
                } else {
                    bigIntegerSubtract = q.b(b2, i22, true)[1];
                }
                p pVarA2 = q.a(bigIntegerShiftRight, bigIntegerArr[0], bigIntegerSubtract, bByteValue, i22);
                p pVarA3 = q.a(bigIntegerShiftRight, bigIntegerArr[1], bigIntegerSubtract, bByteValue, i22);
                if (pVarA3.b != pVarA2.b) {
                    throw new IllegalArgumentException("lambda0 and lambda1 do not have same scale");
                }
                if (b2 != 1 && b2 != -1) {
                    throw new IllegalArgumentException("mu must be 1 or -1");
                }
                BigInteger bigIntegerC = pVarA2.c();
                BigInteger bigIntegerC2 = pVarA3.c();
                int i23 = pVarA2.b;
                p pVar3 = new p(i23, pVarA2.f2355a.subtract(bigIntegerC.shiftLeft(i23)));
                int i24 = pVarA3.b;
                BigInteger bigIntegerSubtract2 = pVarA3.f2355a.subtract(bigIntegerC2.shiftLeft(i24));
                p pVar4 = new p(i24, bigIntegerSubtract2);
                p pVarA4 = pVar3.a(pVar3);
                if (b2 == 1) {
                    pVar = pVarA4.a(pVar4);
                } else {
                    BigInteger bigIntegerNegate = bigIntegerSubtract2.negate();
                    if (i24 < 0) {
                        throw new IllegalArgumentException("scale may not be negative");
                    }
                    int i25 = pVarA4.b;
                    if (i25 != i24) {
                        throw new IllegalArgumentException("Only SimpleBigDecimal of same scale allowed in arithmetic operations");
                    }
                    pVar = new p(i25, pVarA4.f2355a.add(bigIntegerNegate));
                }
                p pVarA5 = pVar4.a(pVar4).a(pVar4);
                p pVarA6 = pVarA5.a(pVar4);
                if (b2 == 1) {
                    BigInteger bigIntegerNegate2 = pVarA5.f2355a.negate();
                    int i26 = pVarA5.b;
                    if (i26 < 0) {
                        throw new IllegalArgumentException("scale may not be negative");
                    }
                    int i27 = pVar3.b;
                    if (i27 != i26) {
                        throw new IllegalArgumentException("Only SimpleBigDecimal of same scale allowed in arithmetic operations");
                    }
                    pVarA = new p(i27, pVar3.f2355a.add(bigIntegerNegate2));
                    pVar2 = pVar3.a(pVarA6);
                } else {
                    pVarA = pVar3.a(pVarA5);
                    BigInteger bigIntegerNegate3 = pVarA6.f2355a.negate();
                    int i28 = pVarA6.b;
                    if (i28 < 0) {
                        throw new IllegalArgumentException("scale may not be negative");
                    }
                    int i29 = pVar3.b;
                    if (i29 != i28) {
                        throw new IllegalArgumentException("Only SimpleBigDecimal of same scale allowed in arithmetic operations");
                    }
                    pVar2 = new p(i29, pVar3.f2355a.add(bigIntegerNegate3));
                }
                BigInteger bigInteger4 = a.b;
                int iB = pVar.b(bigInteger4);
                BigInteger bigInteger5 = q.f2356a;
                if (iB >= 0) {
                    if (pVarA.b(bigInteger5) < 0) {
                        b = b2;
                        i2 = 0;
                    } else {
                        i2 = 1;
                        b = 0;
                    }
                } else if (pVar2.b(a.f2320c) >= 0) {
                    b = b2;
                    i2 = 0;
                } else {
                    i2 = 0;
                    b = 0;
                }
                if (pVar.b(bigInteger5) < 0) {
                    if (pVarA.b(bigInteger4) >= 0) {
                        b = (byte) (-b2);
                    } else {
                        i2 = -1;
                    }
                } else if (pVar2.b(q.b) < 0) {
                    b = (byte) (-b2);
                }
                BigInteger bigIntegerAdd4 = bigIntegerC.add(BigInteger.valueOf(i2));
                BigInteger bigIntegerAdd5 = bigIntegerC2.add(BigInteger.valueOf(b));
                BigInteger bigIntegerSubtract3 = bigIntegerShiftRight.subtract(bigIntegerAdd3.multiply(bigIntegerAdd4)).subtract(bigIntegerArr[1].multiply(bigIntegerAdd5).shiftLeft(1));
                BigInteger bigIntegerSubtract4 = bigIntegerArr[1].multiply(bigIntegerAdd4).subtract(bigIntegerArr[0].multiply(bigIntegerAdd5));
                B.i[] iVarArr = bByteValue == 0 ? q.f2357c : q.f2359e;
                int iIntValue2 = BigInteger.valueOf(b2 == 1 ? 6L : 10L).intValue();
                if (b2 != 1 && b2 != -1) {
                    throw new IllegalArgumentException("mu must be 1 or -1");
                }
                BigInteger bigIntegerMultiply = bigIntegerSubtract3.multiply(bigIntegerSubtract3);
                if (b2 == 1) {
                    bigIntegerAdd = bigIntegerSubtract4.shiftLeft(1).add(bigIntegerSubtract3).multiply(bigIntegerSubtract4).add(bigIntegerMultiply);
                } else {
                    if (b2 != -1) {
                        throw new IllegalArgumentException("mu must be 1 or -1");
                    }
                    bigIntegerAdd = bigIntegerSubtract4.shiftLeft(1).subtract(bigIntegerSubtract3).multiply(bigIntegerSubtract4).add(bigIntegerMultiply);
                }
                int iBitLength3 = bigIntegerAdd.bitLength();
                int i30 = iBitLength3 > 30 ? iBitLength3 + 8 : 38;
                byte[] bArr = new byte[i30];
                int i31 = 0;
                while (true) {
                    if (bigIntegerSubtract3.bitLength() <= 62 && bigIntegerSubtract4.bitLength() <= 62) {
                        int i32 = j1.a.f2828a;
                        if (bigIntegerSubtract3.bitLength() > 63) {
                            throw new ArithmeticException("BigInteger out of long range");
                        }
                        long jLongValue = bigIntegerSubtract3.longValue();
                        if (bigIntegerSubtract4.bitLength() > 63) {
                            throw new ArithmeticException("BigInteger out of long range");
                        }
                        long jLongValue2 = bigIntegerSubtract4.longValue();
                        while ((jLongValue | jLongValue2) != 0) {
                            if ((1 & jLongValue) != 0) {
                                int i33 = (((int) jLongValue2) * iIntValue2) + ((int) jLongValue);
                                int i34 = i33 & 15;
                                bArr[i31] = (byte) ((i33 << 28) >> 28);
                                jLongValue -= (long) ((BigInteger) iVarArr[i34].b).intValue();
                                jLongValue2 -= (long) ((BigInteger) iVarArr[i34].f24c).intValue();
                            }
                            i31++;
                            long j2 = jLongValue >> 1;
                            jLongValue = b2 == 1 ? jLongValue2 + j2 : jLongValue2 - j2;
                            jLongValue2 = -j2;
                        }
                        c cVar2 = (c) iVar.f2347a;
                        i[] iVarArr2 = ((x) cVar2.m(iVar, "bc_wtnaf", new w(iVar, cVar2.b.w().byteValue()))).f2372a;
                        i[] iVarArr3 = new i[iVarArr2.length];
                        for (int i35 = 0; i35 < iVarArr2.length; i35++) {
                            iVarArr3[i35] = (i) iVarArr2[i35].k();
                        }
                        int i36 = 1;
                        i iVar2 = (i) iVar.f2347a.j();
                        int i37 = i30 - 1;
                        int i38 = 0;
                        while (i37 >= 0) {
                            i38 += i36;
                            byte b3 = bArr[i37];
                            if (b3 != 0) {
                                iVar2 = (i) iVar2.v(i38).a(b3 > 0 ? iVarArr2[b3 >>> 1] : iVarArr3[(-b3) >>> i36]);
                                i38 = 0;
                            }
                            i37--;
                            i36 = 1;
                        }
                        return i38 > 0 ? iVar2.v(i38) : iVar2;
                    }
                    if (bigIntegerSubtract3.testBit(0)) {
                        int iIntValue3 = (bigIntegerSubtract4.intValue() * iIntValue2) + bigIntegerSubtract3.intValue();
                        int i39 = iIntValue3 & 15;
                        bArr[i31] = (byte) ((iIntValue3 << 28) >> 28);
                        bigIntegerSubtract3 = bigIntegerSubtract3.subtract((BigInteger) iVarArr[i39].b);
                        bigIntegerSubtract4 = bigIntegerSubtract4.subtract((BigInteger) iVarArr[i39].f24c);
                    }
                    i31++;
                    BigInteger bigIntegerShiftRight2 = bigIntegerSubtract3.shiftRight(1);
                    BigInteger bigIntegerAdd6 = b2 == 1 ? bigIntegerSubtract4.add(bigIntegerShiftRight2) : bigIntegerSubtract4.subtract(bigIntegerShiftRight2);
                    bigIntegerSubtract4 = bigIntegerShiftRight2.negate();
                    bigIntegerSubtract3 = bigIntegerAdd6;
                }
                break;
        }
    }
}
