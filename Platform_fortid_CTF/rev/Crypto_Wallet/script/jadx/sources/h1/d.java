package h1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class d implements a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final e f2435a;
    public final c b;

    public d(e eVar, c cVar) {
        this.f2435a = eVar;
        this.b = cVar;
    }

    @Override // h1.a
    public final int a() {
        this.f2435a.getClass();
        int[] iArr = this.b.f2434a;
        return iArr[iArr.length - 1];
    }

    @Override // h1.a
    public final BigInteger b() {
        return this.f2435a.f2436a;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof d)) {
            return false;
        }
        d dVar = (d) obj;
        return this.f2435a.equals(dVar.f2435a) && this.b.equals(dVar.b);
    }

    public final int hashCode() {
        return this.f2435a.f2436a.hashCode() ^ Integer.rotateLeft(this.b.hashCode(), 16);
    }
}
