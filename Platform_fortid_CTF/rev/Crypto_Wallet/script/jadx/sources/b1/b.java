package b1;

import Z0.i;
import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class b extends Z0.c implements e {

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public static final BigInteger f1609m = BigInteger.valueOf(1);
    public final d g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final f1.e f1610h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final a f1611i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final BigInteger f1612j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final BigInteger f1613k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final byte[] f1614l;

    public b(f1.e eVar, a aVar, BigInteger bigInteger, BigInteger bigInteger2, byte[] bArr) {
        d dVar;
        this.f1610h = eVar;
        this.f1611i = aVar;
        this.f1612j = bigInteger;
        this.f1613k = bigInteger2;
        this.f1614l = P.e.i(bArr);
        boolean z2 = eVar.f2333a.a() == 1;
        h1.a aVar2 = eVar.f2333a;
        if (z2) {
            BigInteger bigIntegerB = aVar2.b();
            dVar = new d();
            dVar.g = e.f1617a;
            dVar.f1616h = new Z0.b(bigIntegerB);
        } else {
            if (aVar2.a() <= 1 || !aVar2.b().equals(f1.a.f2320c) || !(aVar2 instanceof h1.d)) {
                throw new IllegalArgumentException("'curve' is of an unsupported type");
            }
            int[] iArr = ((h1.d) aVar2).b.f2434a;
            int[] iArr2 = iArr == null ? null : (int[]) iArr.clone();
            if (iArr2.length == 3) {
                dVar = new d(iArr2[2], iArr2[1], 0, 0);
            } else {
                if (iArr2.length != 5) {
                    throw new IllegalArgumentException("Only trinomial and pentomial curves are supported");
                }
                dVar = new d(iArr2[4], iArr2[1], iArr2[2], iArr2[3]);
            }
        }
        this.g = dVar;
    }

    @Override // Z0.c
    public final Z0.e a() {
        Z0.d dVar;
        Z0.a aVar = new Z0.a(6);
        aVar.a(new Z0.b(f1609m));
        aVar.a(this.g);
        a aVar2 = new a();
        aVar2.f1608j = null;
        f1.e eVar = this.f1610h;
        aVar2.f1606h = eVar;
        aVar2.f1607i = P.e.i(this.f1614l);
        if (eVar.f2333a.a() == 1) {
            dVar = e.f1617a;
        } else {
            h1.a aVar3 = eVar.f2333a;
            if (aVar3.a() <= 1 || !aVar3.b().equals(f1.a.f2320c) || !(aVar3 instanceof h1.d)) {
                throw new IllegalArgumentException("This type of ECCurve is not implemented");
            }
            dVar = e.b;
        }
        aVar2.f1608j = dVar;
        aVar.a(aVar2);
        aVar.a(this.f1611i);
        aVar.a(new Z0.b(this.f1612j));
        BigInteger bigInteger = this.f1613k;
        if (bigInteger != null) {
            aVar.a(new Z0.b(bigInteger));
        }
        return new i(aVar);
    }
}
