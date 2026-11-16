package f1;

import java.math.BigInteger;
import java.util.Collections;
import java.util.HashSet;
import java.util.Set;

/* JADX INFO: loaded from: classes.dex */
public final class d extends b {

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static final Set f2329l = Collections.synchronizedSet(new HashSet());

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public BigInteger f2330i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public BigInteger f2331j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public j f2332k;

    static {
        new F0.e();
    }

    public d(BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3, BigInteger bigInteger4, BigInteger bigInteger5) {
        super(bigInteger);
        this.f2330i = bigInteger;
        f2329l.add(bigInteger);
        int iBitLength = bigInteger.bitLength();
        this.f2331j = (iBitLength < 96 || bigInteger.shiftRight(iBitLength + (-64)).longValue() != -1) ? null : a.b.shiftLeft(iBitLength).subtract(bigInteger);
        this.f2332k = new j(this, null, null);
        this.b = h(bigInteger2);
        this.f2334c = h(bigInteger3);
        this.f2335d = bigInteger4;
        this.f2336e = bigInteger5;
        this.f = 4;
    }

    @Override // f1.e
    public final k c(v vVar, v vVar2) {
        return new j(this, vVar, vVar2);
    }

    @Override // f1.e
    public final k d(v vVar, v vVar2, v[] vVarArr) {
        return new j(this, vVar, vVar2, vVarArr);
    }

    @Override // f1.e
    public final v h(BigInteger bigInteger) {
        if (bigInteger != null && bigInteger.signum() >= 0) {
            BigInteger bigInteger2 = this.f2330i;
            if (bigInteger.compareTo(bigInteger2) < 0) {
                return new g(bigInteger2, this.f2331j, bigInteger);
            }
        }
        throw new IllegalArgumentException("x value invalid for Fp field element");
    }

    @Override // f1.e
    public final int i() {
        return this.f2330i.bitLength();
    }

    @Override // f1.e
    public final k j() {
        return this.f2332k;
    }

    @Override // f1.e
    public final k k(k kVar) {
        int i2;
        return (this == kVar.f2347a || this.f != 2 || kVar.i() || !((i2 = kVar.f2347a.f) == 2 || i2 == 3 || i2 == 4)) ? super.k(kVar) : new j(this, h(kVar.b.w()), h(kVar.f2348c.w()), new v[]{h(kVar.f2349d[0].w())});
    }
}
