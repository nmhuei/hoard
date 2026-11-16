package f1;

import java.math.BigInteger;
import java.util.Hashtable;

/* JADX INFO: loaded from: classes.dex */
public abstract class k {
    public static final v[] f = new v[0];

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final e f2347a;
    public final v b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final v f2348c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final v[] f2349d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Hashtable f2350e;

    /* JADX WARN: Illegal instructions before constructor call */
    public k(e eVar, v vVar, v vVar2) {
        v[] vVarArr;
        int i2 = eVar == null ? 0 : eVar.f;
        if (i2 == 0 || i2 == 5) {
            vVarArr = f;
        } else {
            v vVarH = eVar.h(a.b);
            if (i2 == 1 || i2 == 2) {
                vVarArr = new v[]{vVarH};
            } else if (i2 == 3) {
                vVarArr = new v[]{vVarH, vVarH, vVarH};
            } else if (i2 != 4) {
                if (i2 != 6) {
                    throw new IllegalArgumentException("unknown coordinate system");
                }
                vVarArr = new v[]{vVarH};
            } else {
                vVarArr = new v[]{vVarH, eVar.b};
            }
        }
        this(eVar, vVar, vVar2, vVarArr);
    }

    public abstract k a(k kVar);

    public final void b() {
        if (!j()) {
            throw new IllegalStateException("point not in normal form");
        }
    }

    public abstract boolean c();

    public final int d() {
        e eVar = this.f2347a;
        if (eVar == null) {
            return 0;
        }
        return eVar.f;
    }

    public final byte[] e(boolean z2) {
        if (i()) {
            return new byte[1];
        }
        k kVarL = l();
        byte[] bArrF = kVarL.b.f();
        if (z2) {
            byte[] bArr = new byte[bArrF.length + 1];
            bArr[0] = (byte) (kVarL.c() ? 3 : 2);
            System.arraycopy(bArrF, 0, bArr, 1, bArrF.length);
            return bArr;
        }
        byte[] bArrF2 = kVarL.f().f();
        byte[] bArr2 = new byte[bArrF.length + bArrF2.length + 1];
        bArr2[0] = 4;
        System.arraycopy(bArrF, 0, bArr2, 1, bArrF.length);
        System.arraycopy(bArrF2, 0, bArr2, bArrF.length + 1, bArrF2.length);
        return bArr2;
    }

    /* JADX WARN: Code duplicated, block: B:39:0x0070  */
    public final boolean equals(Object obj) {
        k kVarL;
        k kVarL2;
        boolean z2 = true;
        if (obj == this) {
            return true;
        }
        if (!(obj instanceof k) || (kVarL = (k) obj) == null) {
            return false;
        }
        e eVar = this.f2347a;
        boolean z3 = eVar == null;
        e eVar2 = kVarL.f2347a;
        boolean z4 = eVar2 == null;
        boolean zI = i();
        boolean zI2 = kVarL.i();
        if (!zI && !zI2) {
            if (z3 && z4) {
                kVarL2 = this;
            } else if (z3) {
                kVarL = kVarL.l();
                kVarL2 = this;
            } else if (z4) {
                kVarL2 = l();
            } else {
                if (!eVar.g(eVar2)) {
                    return false;
                }
                k[] kVarArr = {this, eVar.k(kVarL)};
                eVar.l(kVarArr, 0, 2, null);
                kVarL2 = kVarArr[0];
                kVarL = kVarArr[1];
            }
            if (!kVarL2.b.equals(kVarL.b) || !kVarL2.f().equals(kVarL.f())) {
                z2 = false;
            }
        } else if (!zI || !zI2 || (!z3 && !z4 && !eVar.g(eVar2))) {
            z2 = false;
        }
        return z2;
    }

    public v f() {
        return this.f2348c;
    }

    public v g() {
        v[] vVarArr = this.f2349d;
        if (vVarArr.length <= 0) {
            return null;
        }
        return vVarArr[0];
    }

    public final boolean h(boolean z2, boolean z3) {
        if (i()) {
            return true;
        }
        return !((r) this.f2347a.m(this, "bc_validity", new h(this, z2, z3))).f2360a;
    }

    public final int hashCode() {
        e eVar = this.f2347a;
        int i2 = eVar == null ? 0 : ~eVar.hashCode();
        if (i()) {
            return i2;
        }
        k kVarL = l();
        return (i2 ^ (kVarL.b.hashCode() * 17)) ^ (kVarL.f().hashCode() * 257);
    }

    public final boolean i() {
        if (this.b != null && this.f2348c != null) {
            v[] vVarArr = this.f2349d;
            if (vVarArr.length <= 0 || !vVarArr[0].k()) {
                return false;
            }
        }
        return true;
    }

    public final boolean j() {
        int iD = d();
        return iD == 0 || iD == 5 || i() || this.f2349d[0].j();
    }

    public abstract k k();

    public final k l() {
        int iD;
        if (i() || (iD = d()) == 0 || iD == 5) {
            return this;
        }
        v vVarG = g();
        if (vVarG.j()) {
            return this;
        }
        e eVar = this.f2347a;
        if (eVar == null) {
            throw new IllegalStateException("Detached points must be in affine coordinates");
        }
        v vVarN = eVar.n(c1.d.a());
        return m(vVarG.l(vVarN).i().l(vVarN));
    }

    public final k m(v vVar) {
        int iD = d();
        if (iD != 1) {
            if (iD == 2 || iD == 3 || iD == 4) {
                v vVarR = vVar.r();
                v vVarL = vVarR.l(vVar);
                return this.f2347a.c(this.b.l(vVarR), this.f2348c.l(vVarL));
            }
            if (iD != 6) {
                throw new IllegalStateException("not a projective coordinate system");
            }
        }
        return this.f2347a.c(this.b.l(vVar), this.f2348c.l(vVar));
    }

    public abstract boolean n();

    public boolean o() {
        BigInteger bigInteger;
        BigInteger bigInteger2 = a.b;
        e eVar = this.f2347a;
        if (bigInteger2.equals(eVar.f2336e) || (bigInteger = eVar.f2335d) == null) {
            return true;
        }
        BigInteger bigIntegerAbs = bigInteger.abs();
        k kVarJ = eVar.j();
        int iBitLength = bigIntegerAbs.bitLength();
        if (iBitLength > 0) {
            if (bigIntegerAbs.testBit(0)) {
                kVarJ = this;
            }
            k kVarT = this;
            for (int i2 = 1; i2 < iBitLength; i2++) {
                kVarT = kVarT.t();
                if (bigIntegerAbs.testBit(i2)) {
                    kVarJ = kVarJ.a(kVarT);
                }
            }
        }
        if (bigInteger.signum() < 0) {
            kVarJ = kVarJ.k();
        }
        return kVarJ.i();
    }

    public k p(v vVar) {
        if (i()) {
            return this;
        }
        return this.f2347a.d(this.b.l(vVar), this.f2348c, this.f2349d);
    }

    public k q(v vVar) {
        if (i()) {
            return this;
        }
        return this.f2347a.d(this.b, this.f2348c.l(vVar), this.f2349d);
    }

    public k r() {
        return u(this);
    }

    public k s(int i2) {
        if (i2 < 0) {
            throw new IllegalArgumentException("'e' cannot be negative");
        }
        k kVarT = this;
        while (true) {
            i2--;
            if (i2 < 0) {
                return kVarT;
            }
            kVarT = kVarT.t();
        }
    }

    public abstract k t();

    public final String toString() {
        if (i()) {
            return "INF";
        }
        StringBuffer stringBuffer = new StringBuffer("(");
        stringBuffer.append(this.b);
        stringBuffer.append(',');
        stringBuffer.append(this.f2348c);
        int i2 = 0;
        while (true) {
            v[] vVarArr = this.f2349d;
            if (i2 >= vVarArr.length) {
                stringBuffer.append(')');
                return stringBuffer.toString();
            }
            stringBuffer.append(',');
            stringBuffer.append(vVarArr[i2]);
            i2++;
        }
    }

    public abstract k u(k kVar);

    public k(e eVar, v vVar, v vVar2, v[] vVarArr) {
        this.f2350e = null;
        this.f2347a = eVar;
        this.b = vVar;
        this.f2348c = vVar2;
        this.f2349d = vVarArr;
    }
}
