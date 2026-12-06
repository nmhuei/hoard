package f1;

import java.math.BigInteger;
import java.security.SecureRandom;
import java.util.Hashtable;

/* JADX INFO: loaded from: classes.dex */
public abstract class e {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final h1.a f2333a;
    public v b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public v f2334c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public BigInteger f2335d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public BigInteger f2336e;
    public int f = 0;
    public B.i g = null;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public v f2337h = null;

    public e(h1.a aVar) {
        this.f2333a = aVar;
    }

    public v a() {
        B.i iVar = this.g;
        return iVar != null ? new l(this, iVar) : new s(0);
    }

    public k b(BigInteger bigInteger, BigInteger bigInteger2) {
        return c(h(bigInteger), h(bigInteger2));
    }

    public abstract k c(v vVar, v vVar2);

    public abstract k d(v vVar, v vVar2, v[] vVarArr);

    public final k e(byte[] bArr) {
        k kVarJ;
        int i2 = (i() + 7) / 8;
        byte b = bArr[0];
        if (b != 0) {
            if (b == 2 || b == 3) {
                if (bArr.length != i2 + 1) {
                    throw new IllegalArgumentException("Incorrect length for compressed encoding");
                }
                kVarJ = f(b & 1, j1.a.b(1, i2, bArr));
                if (!kVarJ.h(true, true)) {
                    throw new IllegalArgumentException("Invalid point");
                }
            } else if (b != 4) {
                if (b != 6 && b != 7) {
                    throw new IllegalArgumentException("Invalid point encoding 0x" + Integer.toString(b, 16));
                }
                if (bArr.length != (i2 * 2) + 1) {
                    throw new IllegalArgumentException("Incorrect length for hybrid encoding");
                }
                BigInteger bigIntegerB = j1.a.b(1, i2, bArr);
                BigInteger bigIntegerB2 = j1.a.b(i2 + 1, i2, bArr);
                if (bigIntegerB2.testBit(0) != (b == 7)) {
                    throw new IllegalArgumentException("Inconsistent Y coordinate in hybrid encoding");
                }
                kVarJ = b(bigIntegerB, bigIntegerB2);
                if (!kVarJ.h(false, true)) {
                    throw new IllegalArgumentException("Invalid point coordinates");
                }
            } else {
                if (bArr.length != (i2 * 2) + 1) {
                    throw new IllegalArgumentException("Incorrect length for uncompressed encoding");
                }
                kVarJ = b(j1.a.b(1, i2, bArr), j1.a.b(i2 + 1, i2, bArr));
                if (!kVarJ.h(false, true)) {
                    throw new IllegalArgumentException("Invalid point coordinates");
                }
            }
        } else {
            if (bArr.length != 1) {
                throw new IllegalArgumentException("Incorrect length for infinity encoding");
            }
            kVarJ = j();
        }
        if (b == 0 || !kVarJ.i()) {
            return kVarJ;
        }
        throw new IllegalArgumentException("Invalid infinity encoding");
    }

    public final boolean equals(Object obj) {
        return this == obj || ((obj instanceof e) && g((e) obj));
    }

    public abstract k f(int i2, BigInteger bigInteger);

    public final boolean g(e eVar) {
        if (this != eVar) {
            if (eVar != null) {
                if (!this.f2333a.equals(eVar.f2333a) || !this.b.w().equals(eVar.b.w()) || !this.f2334c.w().equals(eVar.f2334c.w())) {
                }
            }
            return false;
        }
        return true;
    }

    public abstract v h(BigInteger bigInteger);

    public final int hashCode() {
        return (this.f2333a.hashCode() ^ Integer.rotateLeft(this.b.w().hashCode(), 8)) ^ Integer.rotateLeft(this.f2334c.w().hashCode(), 16);
    }

    public abstract int i();

    public abstract k j();

    public k k(k kVar) {
        if (this == kVar.f2347a) {
            return kVar;
        }
        if (kVar.i()) {
            return j();
        }
        k kVarL = kVar.l();
        return b(kVarL.b.w(), kVarL.f().w());
    }

    public final void l(k[] kVarArr, int i2, int i3, v vVar) {
        if (i2 < 0 || i3 < 0 || i2 > kVarArr.length - i3) {
            throw new IllegalArgumentException("invalid range specified for 'points'");
        }
        for (int i4 = 0; i4 < i3; i4++) {
            k kVar = kVarArr[i2 + i4];
            if (kVar != null && this != kVar.f2347a) {
                throw new IllegalArgumentException("'points' entries must be null or on this curve");
            }
        }
        int i5 = this.f;
        if (i5 == 0 || i5 == 5) {
            if (vVar != null) {
                throw new IllegalArgumentException("'iso' not valid for affine coordinates");
            }
            return;
        }
        v[] vVarArr = new v[i3];
        int[] iArr = new int[i3];
        int i6 = 0;
        for (int i7 = 0; i7 < i3; i7++) {
            int i8 = i2 + i7;
            k kVar2 = kVarArr[i8];
            if (kVar2 != null && (vVar != null || !kVar2.j())) {
                vVarArr[i6] = kVar2.g();
                iArr[i6] = i8;
                i6++;
            }
        }
        if (i6 == 0) {
            return;
        }
        v[] vVarArr2 = new v[i6];
        vVarArr2[0] = vVarArr[0];
        int i9 = 0;
        while (true) {
            int i10 = i9 + 1;
            if (i10 >= i6) {
                break;
            }
            vVarArr2[i10] = vVarArr2[i9].l(vVarArr[i10]);
            i9 = i10;
        }
        if (vVar != null) {
            vVarArr2[i9] = vVarArr2[i9].l(vVar);
        }
        v vVarI = vVarArr2[i9].i();
        while (i9 > 0) {
            int i11 = i9 - 1;
            v vVar2 = vVarArr[i9];
            vVarArr[i9] = vVarArr2[i11].l(vVarI);
            vVarI = vVarI.l(vVar2);
            i9 = i11;
        }
        vVarArr[0] = vVarI;
        for (int i12 = 0; i12 < i6; i12++) {
            int i13 = iArr[i12];
            kVarArr[i13] = kVarArr[i13].m(vVarArr[i12]);
        }
    }

    public final o m(k kVar, String str, n nVar) {
        Hashtable hashtable;
        o oVarA;
        if (kVar == null || this != kVar.f2347a) {
            throw new IllegalArgumentException("'point' must be non-null and on this curve");
        }
        synchronized (kVar) {
            try {
                hashtable = kVar.f2350e;
                if (hashtable == null) {
                    hashtable = new Hashtable(4);
                    kVar.f2350e = hashtable;
                }
            } catch (Throwable th) {
                throw th;
            }
        }
        synchronized (hashtable) {
            try {
                o oVar = (o) hashtable.get(str);
                oVarA = nVar.a(oVar);
                if (oVarA != oVar) {
                    hashtable.put(str, oVarA);
                }
            } catch (Throwable th2) {
                throw th2;
            }
        }
        return oVarA;
    }

    public abstract v n(SecureRandom secureRandom);
}
