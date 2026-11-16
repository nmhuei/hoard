package e1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final BigInteger f2307a;
    public final BigInteger b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final BigInteger f2308c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final c f2309d;

    public b(BigInteger bigInteger, BigInteger bigInteger2, BigInteger bigInteger3, c cVar) {
        this.f2307a = bigInteger3;
        this.f2308c = bigInteger;
        this.b = bigInteger2;
        this.f2309d = cVar;
    }

    public final boolean equals(Object obj) {
        if (!(obj instanceof b)) {
            return false;
        }
        b bVar = (b) obj;
        if (!bVar.f2308c.equals(this.f2308c)) {
            return false;
        }
        if (bVar.b.equals(this.b)) {
            return bVar.f2307a.equals(this.f2307a);
        }
        return false;
    }

    public final int hashCode() {
        return (this.f2308c.hashCode() ^ this.b.hashCode()) ^ this.f2307a.hashCode();
    }
}
