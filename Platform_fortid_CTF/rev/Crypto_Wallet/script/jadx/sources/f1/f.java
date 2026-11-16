package f1;

import java.math.BigInteger;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class f extends v {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f2338k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final int f2339l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int[] f2340m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final m f2341n;

    public f(int i2, int[] iArr, m mVar) {
        super(2);
        this.f2339l = i2;
        this.f2338k = iArr.length == 1 ? 2 : 3;
        this.f2340m = iArr;
        this.f2341n = mVar;
    }

    @Override // f1.v
    public final v a(v vVar) {
        m mVar = (m) this.f2341n.clone();
        mVar.c(((f) vVar).f2341n);
        return new f(this.f2339l, this.f2340m, mVar);
    }

    @Override // f1.v
    public final v b() {
        m mVar;
        m mVar2 = this.f2341n;
        if (mVar2.f2354a.length == 0) {
            mVar = new m(new long[]{1});
        } else {
            int iMax = Math.max(1, mVar2.k());
            long[] jArr = new long[iMax];
            long[] jArr2 = mVar2.f2354a;
            System.arraycopy(jArr2, 0, jArr, 0, Math.min(jArr2.length, iMax));
            jArr[0] = 1 ^ jArr[0];
            mVar = new m(jArr);
        }
        return new f(this.f2339l, this.f2340m, mVar);
    }

    @Override // f1.v
    public final int c() {
        return this.f2341n.f();
    }

    @Override // f1.v
    public final v d(v vVar) {
        return l(vVar.i());
    }

    public final boolean equals(Object obj) {
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof f)) {
            return false;
        }
        f fVar = (f) obj;
        return this.f2339l == fVar.f2339l && this.f2338k == fVar.f2338k && Arrays.equals(this.f2340m, fVar.f2340m) && this.f2341n.equals(fVar.f2341n);
    }

    @Override // f1.v
    public final int g() {
        return this.f2339l;
    }

    public final int hashCode() {
        int iHashCode = this.f2341n.hashCode() ^ this.f2339l;
        int[] iArr = this.f2340m;
        int length = iArr.length;
        int i2 = length + 1;
        while (true) {
            length--;
            if (length < 0) {
                return iHashCode ^ i2;
            }
            i2 = (i2 * 257) ^ iArr[length];
        }
    }

    @Override // f1.v
    public final v i() {
        int i2;
        m mVar = this.f2341n;
        int iF = mVar.f();
        if (iF == 0) {
            throw new IllegalStateException();
        }
        int i3 = this.f2339l;
        int[] iArr = this.f2340m;
        int i4 = 1;
        if (iF != 1) {
            m mVar2 = (m) mVar.clone();
            int i5 = (i3 + 63) >>> 6;
            m mVar3 = new m(i5);
            long[] jArr = mVar3.f2354a;
            m.h(jArr, i3);
            int length = iArr.length;
            while (true) {
                length--;
                if (length < 0) {
                    break;
                }
                m.h(jArr, iArr[length]);
            }
            int iG = 0;
            m.h(jArr, 0);
            m mVar4 = new m(i5);
            mVar4.f2354a[0] = 1;
            m mVar5 = new m(i5);
            int[] iArr2 = new int[2];
            iArr2[0] = iF;
            iArr2[1] = i3 + 1;
            m[] mVarArr = {mVar2, mVar3};
            int[] iArr3 = new int[2];
            iArr3[0] = 1;
            iArr3[1] = 0;
            m[] mVarArr2 = {mVar4, mVar5};
            int i6 = iArr2[1];
            int i7 = i6 - iArr2[0];
            while (true) {
                if (i7 < 0) {
                    i7 = -i7;
                    iArr2[i4] = i6;
                    iArr3[i4] = iG;
                    i4 = 1 - i4;
                    i6 = iArr2[i4];
                    iG = iArr3[i4];
                }
                i2 = 1 - i4;
                mVarArr[i4].b(mVarArr[i2], iArr2[i2], i7);
                int iG2 = mVarArr[i4].g(i6);
                if (iG2 == 0) {
                    break;
                }
                int i8 = iArr3[i2];
                mVarArr2[i4].b(mVarArr2[i2], i8, i7);
                int i9 = i8 + i7;
                if (i9 > iG) {
                    iG = i9;
                } else if (i9 == iG) {
                    iG = mVarArr2[i4].g(iG);
                }
                i7 += iG2 - i6;
                i6 = iG2;
            }
            mVar = mVarArr2[i2];
        }
        return new f(i3, iArr, mVar);
    }

    @Override // f1.v
    public final boolean j() {
        return this.f2341n.m();
    }

    @Override // f1.v
    public final boolean k() {
        return this.f2341n.n();
    }

    @Override // f1.v
    public final v l(v vVar) {
        int i2;
        int i3;
        long[] jArr;
        m mVar = ((f) vVar).f2341n;
        m mVar2 = this.f2341n;
        int iF = mVar2.f();
        int i4 = this.f2339l;
        int[] iArr = this.f2340m;
        if (iF != 0) {
            int iF2 = mVar.f();
            if (iF2 != 0) {
                if (iF > iF2) {
                    mVar2 = mVar;
                    mVar = mVar2;
                    iF2 = iF;
                    iF = iF2;
                }
                int i5 = (iF + 63) >>> 6;
                int i6 = (iF2 + 63) >>> 6;
                int i7 = ((iF + iF2) + 62) >>> 6;
                if (i5 == 1) {
                    long j2 = mVar2.f2354a[0];
                    if (j2 != 1) {
                        long[] jArr2 = new long[i7];
                        m.p(j2, mVar.f2354a, i6, jArr2);
                        mVar = new m(jArr2, m.q(jArr2, i7, i4, iArr));
                    }
                } else {
                    int i8 = (iF2 + 70) >>> 6;
                    int i9 = 16;
                    int[] iArr2 = new int[16];
                    int i10 = i8 << 4;
                    long[] jArr3 = new long[i10];
                    iArr2[1] = i8;
                    System.arraycopy(mVar.f2354a, 0, jArr3, i8, i6);
                    int i11 = 2;
                    int i12 = i8;
                    while (i11 < i9) {
                        i12 += i8;
                        iArr2[i11] = i12;
                        if ((i11 & 1) == 0) {
                            jArr = jArr3;
                            m.r(jArr3, i12 >>> 1, jArr, i12, i8, 1);
                        } else {
                            jArr = jArr3;
                            int i13 = i12 - i8;
                            for (int i14 = 0; i14 < i8; i14++) {
                                jArr[i12 + i14] = jArr[i8 + i14] ^ jArr[i13 + i14];
                            }
                        }
                        i11++;
                        i10 = i10;
                        iArr2 = iArr2;
                        i9 = i9;
                        jArr3 = jArr;
                    }
                    long[] jArr4 = jArr3;
                    int i15 = i10;
                    int[] iArr3 = iArr2;
                    long[] jArr5 = new long[i15];
                    m.r(jArr4, 0, jArr5, 0, i15, 4);
                    long[] jArr6 = mVar2.f2354a;
                    int i16 = i7 << 3;
                    long[] jArr7 = new long[i16];
                    int i17 = 0;
                    while (i17 < i5) {
                        long j3 = jArr6[i17];
                        int i18 = i17;
                        while (true) {
                            i2 = i5;
                            i3 = i16;
                            int i19 = iArr3[((int) j3) & 15];
                            int i20 = iArr3[((int) (j3 >>> 4)) & 15];
                            for (int i21 = 0; i21 < i8; i21++) {
                                int i22 = i18 + i21;
                                jArr7[i22] = jArr7[i22] ^ (jArr4[i19 + i21] ^ jArr5[i20 + i21]);
                            }
                            j3 >>>= 8;
                            if (j3 == 0) {
                                break;
                            }
                            i18 += i7;
                            i5 = i2;
                            i16 = i3;
                        }
                        i17++;
                        i5 = i2;
                        i16 = i3;
                    }
                    while (true) {
                        i16 -= i7;
                        if (i16 == 0) {
                            break;
                        }
                        m.d(jArr7, i16 - i7, jArr7, i16, i7, 8);
                        jArr7 = jArr7;
                    }
                    long[] jArr8 = jArr7;
                    mVar2 = new m(jArr8, m.q(jArr8, i7, i4, iArr));
                    mVar = mVar2;
                }
            }
        } else {
            mVar = mVar2;
        }
        return new f(i4, iArr, mVar);
    }

    @Override // f1.v
    public final v m(v vVar, v vVar2, v vVar3) {
        return n(vVar, vVar2, vVar3);
    }

    @Override // f1.v
    public final v n(v vVar, v vVar2, v vVar3) {
        m mVar = ((f) vVar).f2341n;
        m mVar2 = ((f) vVar2).f2341n;
        m mVar3 = ((f) vVar3).f2341n;
        m mVar4 = this.f2341n;
        int i2 = this.f2339l;
        int[] iArr = this.f2340m;
        m mVarO = mVar4.o(mVar);
        m mVarO2 = mVar2.o(mVar3);
        if (mVarO == mVar4 || mVarO == mVar) {
            mVarO = (m) mVarO.clone();
        }
        mVarO.c(mVarO2);
        long[] jArr = mVarO.f2354a;
        int iQ = m.q(jArr, jArr.length, i2, iArr);
        if (iQ < jArr.length) {
            long[] jArr2 = new long[iQ];
            mVarO.f2354a = jArr2;
            System.arraycopy(jArr, 0, jArr2, 0, iQ);
        }
        return new f(i2, iArr, mVarO);
    }

    @Override // f1.v
    public final v p() {
        return this;
    }

    @Override // f1.v
    public final v q() {
        m mVar = this.f2341n;
        return (mVar.n() || mVar.m()) ? this : t(this.f2339l - 1);
    }

    @Override // f1.v
    public final v r() {
        m mVar = this.f2341n;
        int iK = mVar.k();
        int i2 = this.f2339l;
        int[] iArr = this.f2340m;
        if (iK != 0) {
            int i3 = iK << 1;
            long[] jArr = new long[i3];
            int i4 = 0;
            while (i4 < i3) {
                long j2 = mVar.f2354a[i4 >>> 1];
                int i5 = i4 + 1;
                jArr[i4] = m.l((int) j2);
                i4 += 2;
                jArr[i5] = m.l((int) (j2 >>> 32));
            }
            mVar = new m(jArr, m.q(jArr, i3, i2, iArr));
        }
        return new f(i2, iArr, mVar);
    }

    @Override // f1.v
    public final v s(v vVar, v vVar2) {
        m mVar;
        m mVar2 = ((f) vVar).f2341n;
        m mVar3 = ((f) vVar2).f2341n;
        m mVar4 = this.f2341n;
        int iK = mVar4.k();
        if (iK == 0) {
            mVar = mVar4;
        } else {
            int i2 = iK << 1;
            long[] jArr = new long[i2];
            int i3 = 0;
            while (i3 < i2) {
                long j2 = mVar4.f2354a[i3 >>> 1];
                int i4 = i3 + 1;
                jArr[i3] = m.l((int) j2);
                i3 += 2;
                jArr[i4] = m.l((int) (j2 >>> 32));
            }
            mVar = new m(jArr, i2);
        }
        int i5 = this.f2339l;
        int[] iArr = this.f2340m;
        m mVarO = mVar2.o(mVar3);
        if (mVar == mVar4) {
            mVar = (m) mVar.clone();
        }
        mVar.c(mVarO);
        long[] jArr2 = mVar.f2354a;
        int iQ = m.q(jArr2, jArr2.length, i5, iArr);
        if (iQ < jArr2.length) {
            long[] jArr3 = new long[iQ];
            mVar.f2354a = jArr3;
            System.arraycopy(jArr2, 0, jArr3, 0, iQ);
        }
        return new f(i5, iArr, mVar);
    }

    @Override // f1.v
    public final v t(int i2) {
        if (i2 < 1) {
            return this;
        }
        m mVar = this.f2341n;
        int iK = mVar.k();
        int i3 = this.f2339l;
        int[] iArr = this.f2340m;
        if (iK != 0) {
            int i4 = ((i3 + 63) >>> 6) << 1;
            long[] jArr = new long[i4];
            System.arraycopy(mVar.f2354a, 0, jArr, 0, iK);
            while (true) {
                i2--;
                if (i2 < 0) {
                    break;
                }
                int i5 = iK << 1;
                while (true) {
                    iK--;
                    if (iK >= 0) {
                        long j2 = jArr[iK];
                        jArr[i5 - 1] = m.l((int) (j2 >>> 32));
                        i5 -= 2;
                        jArr[i5] = m.l((int) j2);
                    }
                }
                iK = m.q(jArr, i4, i3, iArr);
            }
            mVar = new m(jArr, iK);
        }
        return new f(i3, iArr, mVar);
    }

    @Override // f1.v
    public final v u(v vVar) {
        return a(vVar);
    }

    @Override // f1.v
    public final boolean v() {
        long[] jArr = this.f2341n.f2354a;
        return jArr.length > 0 && (1 & jArr[0]) != 0;
    }

    @Override // f1.v
    public final BigInteger w() {
        m mVar = this.f2341n;
        int iK = mVar.k();
        if (iK == 0) {
            return a.f2319a;
        }
        int i2 = iK - 1;
        long j2 = mVar.f2354a[i2];
        byte[] bArr = new byte[8];
        int i3 = 0;
        boolean z2 = false;
        for (int i4 = 7; i4 >= 0; i4--) {
            byte b = (byte) (j2 >>> (i4 * 8));
            if (z2 || b != 0) {
                bArr[i3] = b;
                i3++;
                z2 = true;
            }
        }
        byte[] bArr2 = new byte[(i2 * 8) + i3];
        for (int i5 = 0; i5 < i3; i5++) {
            bArr2[i5] = bArr[i5];
        }
        for (int i6 = iK - 2; i6 >= 0; i6--) {
            long j3 = mVar.f2354a[i6];
            int i7 = 7;
            while (i7 >= 0) {
                bArr2[i3] = (byte) (j3 >>> (i7 * 8));
                i7--;
                i3++;
            }
        }
        return new BigInteger(1, bArr2);
    }

    public final int x() {
        int i2 = this.f2339l;
        int iNumberOfLeadingZeros = 31 - Integer.numberOfLeadingZeros(i2);
        v vVarA = this;
        int i3 = 1;
        while (iNumberOfLeadingZeros > 0) {
            vVarA = vVarA.t(i3).a(vVarA);
            iNumberOfLeadingZeros--;
            i3 = i2 >>> iNumberOfLeadingZeros;
            if ((i3 & 1) != 0) {
                vVarA = vVarA.r().a(this);
            }
        }
        if (vVarA.k()) {
            return 0;
        }
        if (vVarA.j()) {
            return 1;
        }
        throw new IllegalStateException("Internal error in trace calculation");
    }
}
