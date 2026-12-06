package f1;

import java.math.BigInteger;
import java.security.SecureRandom;
import java.util.Random;

/* JADX INFO: loaded from: classes.dex */
public final class c extends e {

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public BigInteger[] f2323i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f2324j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f2325k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final int f2326l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int f2327m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final i f2328n;

    /* JADX WARN: Illegal instructions before constructor call */
    public c(int i2, int i3, int i4, int i5, BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3, BigInteger bigInteger4) {
        String strA = j1.c.a("org.bouncycastle.ec.max_f2m_field_size");
        if (i2 > (strA != null ? Integer.parseInt(strA) : 1142)) {
            throw new IllegalArgumentException(X.d.d("field size out of range: ", i2));
        }
        int[] iArr = (i4 | i5) == 0 ? new int[]{0, i3, i2} : new int[]{0, i3, i4, i5, i2};
        h1.e eVar = h1.b.f2433a;
        if (iArr[0] != 0) {
            throw new IllegalArgumentException("Irreducible polynomials in GF(2) must have constant term");
        }
        for (int i6 = 1; i6 < iArr.length; i6++) {
            if (iArr[i6] <= iArr[i6 - 1]) {
                throw new IllegalArgumentException("Polynomial exponents must be monotonically increasing");
            }
        }
        super(new h1.d(h1.b.f2433a, new h1.c(iArr)));
        this.f2323i = null;
        if (j1.c.b("org.bouncycastle.ec.disable")) {
            throw new UnsupportedOperationException("F2M disabled by \"org.bouncycastle.ec.disable\"");
        }
        if (j1.c.b("org.bouncycastle.ec.disable_f2m")) {
            throw new UnsupportedOperationException("F2M disabled by \"org.bouncycastle.ec.disable_f2m\"");
        }
        this.f2324j = i2;
        this.f2325k = i3;
        this.f2326l = i4;
        this.f2327m = i5;
        this.f2335d = bigInteger3;
        this.f2336e = bigInteger4;
        this.f2328n = new i(this, null, null);
        this.b = h(bigInteger);
        this.f2334c = h(bigInteger2);
        this.f = 6;
    }

    @Override // f1.e
    public final v a() {
        return o() ? new s(1) : super.a();
    }

    @Override // f1.e
    public final k b(BigInteger bigInteger, BigInteger bigInteger2) {
        v vVarH = h(bigInteger);
        v vVarH2 = h(bigInteger2);
        int i2 = this.f;
        if (i2 == 5 || i2 == 6) {
            if (!((f) vVarH).f2341n.n()) {
                vVarH2 = ((f) vVarH2).l(vVarH.i()).a(vVarH);
            } else if (!vVarH2.r().equals(this.f2334c)) {
                throw new IllegalArgumentException();
            }
        }
        return new i(this, vVarH, vVarH2);
    }

    @Override // f1.e
    public final k c(v vVar, v vVar2) {
        return new i(this, vVar, vVar2);
    }

    @Override // f1.e
    public final k d(v vVar, v vVar2, v[] vVarArr) {
        return new i(this, vVar, vVar2, vVarArr);
    }

    @Override // f1.e
    public final k f(int i2, BigInteger bigInteger) {
        v vVarA;
        v vVarH = h(bigInteger);
        if (((f) vVarH).f2341n.n()) {
            vVarA = this.f2334c.q();
        } else {
            v vVarP = p(vVarH.r().i().l(this.f2334c).a(this.b).a(vVarH));
            if (vVarP != null) {
                if (vVarP.v() != (i2 == 1)) {
                    vVarP = vVarP.b();
                }
                int i3 = this.f;
                vVarA = (i3 == 5 || i3 == 6) ? vVarP.a(vVarH) : vVarP.l(vVarH);
            } else {
                vVarA = null;
            }
        }
        if (vVarA != null) {
            return new i(this, vVarH, vVarA);
        }
        throw new IllegalArgumentException("Invalid point compression");
    }

    @Override // f1.e
    public final v h(BigInteger bigInteger) {
        int i2;
        if (bigInteger != null && bigInteger.signum() >= 0) {
            int iBitLength = bigInteger.bitLength();
            int i3 = this.f2324j;
            if (iBitLength <= i3) {
                int i4 = this.f2326l;
                int i5 = this.f2327m;
                int i6 = i4 | i5;
                int i7 = this.f2325k;
                int[] iArr = i6 == 0 ? new int[]{i7} : new int[]{i7, i4, i5};
                m mVar = new m();
                if (bigInteger.signum() < 0) {
                    throw new IllegalArgumentException("invalid F2m field value");
                }
                if (bigInteger.signum() == 0) {
                    mVar.f2354a = new long[]{0};
                } else {
                    byte[] byteArray = bigInteger.toByteArray();
                    int length = byteArray.length;
                    if (byteArray[0] == 0) {
                        length--;
                        i2 = 1;
                    } else {
                        i2 = 0;
                    }
                    int i8 = (length + 7) / 8;
                    mVar.f2354a = new long[i8];
                    int i9 = i8 - 1;
                    int i10 = (length % 8) + i2;
                    if (i2 < i10) {
                        long j2 = 0;
                        while (i2 < i10) {
                            j2 = (j2 << 8) | ((long) (byteArray[i2] & 255));
                            i2++;
                        }
                        mVar.f2354a[i9] = j2;
                        i9 = i8 - 2;
                    }
                    while (i9 >= 0) {
                        int i11 = 0;
                        long j3 = 0;
                        while (i11 < 8) {
                            j3 = (j3 << 8) | ((long) (byteArray[i2] & 255));
                            i11++;
                            i2++;
                        }
                        mVar.f2354a[i9] = j3;
                        i9--;
                    }
                }
                return new f(i3, iArr, mVar);
            }
        }
        throw new IllegalArgumentException("x value invalid in F2m field element");
    }

    @Override // f1.e
    public final int i() {
        return this.f2324j;
    }

    @Override // f1.e
    public final k j() {
        return this.f2328n;
    }

    @Override // f1.e
    public final v n(SecureRandom secureRandom) {
        BigInteger bigIntegerA;
        BigInteger bigIntegerA2;
        int i2 = this.f2324j;
        do {
            bigIntegerA = j1.a.a(i2, secureRandom);
        } while (bigIntegerA.signum() <= 0);
        v vVarH = h(bigIntegerA);
        do {
            bigIntegerA2 = j1.a.a(i2, secureRandom);
        } while (bigIntegerA2.signum() <= 0);
        return vVarH.l(h(bigIntegerA2));
    }

    public final boolean o() {
        return this.f2335d != null && this.f2336e != null && this.f2334c.j() && (this.b.k() || this.b.j());
    }

    public final v p(v vVar) {
        v vVarA;
        f fVar = (f) vVar;
        fVar.getClass();
        int i2 = this.f2324j;
        if ((i2 & 1) != 0) {
            int i3 = fVar.f2339l;
            if ((i3 & 1) == 0) {
                throw new IllegalStateException("Half-trace only defined for odd m");
            }
            int i4 = (i3 + 1) >>> 1;
            int iNumberOfLeadingZeros = 31 - Integer.numberOfLeadingZeros(i4);
            v vVarA2 = fVar;
            int i5 = 1;
            while (iNumberOfLeadingZeros > 0) {
                vVarA2 = vVarA2.t(i5 << 1).a(vVarA2);
                iNumberOfLeadingZeros--;
                i5 = i4 >>> iNumberOfLeadingZeros;
                if ((i5 & 1) != 0) {
                    vVarA2 = vVarA2.t(2).a(fVar);
                }
            }
            if (vVarA2.r().a(vVarA2).a(vVar).k()) {
                return vVarA2;
            }
            return null;
        }
        if (vVar.k()) {
            return vVar;
        }
        v vVarH = h(a.f2319a);
        Random random = new Random();
        do {
            v vVarH2 = h(new BigInteger(i2, random));
            v vVarA3 = vVar;
            vVarA = vVarH;
            for (int i6 = 1; i6 < i2; i6++) {
                v vVarR = vVarA3.r();
                vVarA = vVarA.r().a(vVarR.l(vVarH2));
                vVarA3 = vVarR.a(vVar);
            }
            if (!vVarA3.k()) {
                return null;
            }
        } while (vVarA.r().a(vVarA).k());
        return vVarA;
    }

    public c(int i2, int i3, BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3, BigInteger bigInteger4) {
        this(i2, i3, 0, 0, bigInteger, bigInteger2, bigInteger3, bigInteger4);
    }
}
