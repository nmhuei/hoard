package e1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public BigInteger f2305a;
    public BigInteger b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public BigInteger f2306c;

    public final boolean equals(Object obj) {
        if (!(obj instanceof a)) {
            return false;
        }
        a aVar = (a) obj;
        BigInteger bigInteger = this.f2306c;
        if (bigInteger != null) {
            if (!bigInteger.equals(aVar.f2306c)) {
                return false;
            }
        } else if (aVar.f2306c != null) {
            return false;
        }
        if (aVar.b.equals(this.b)) {
            return aVar.f2305a.equals(this.f2305a);
        }
        return false;
    }

    public final int hashCode() {
        int iHashCode = this.b.hashCode() ^ this.f2305a.hashCode();
        BigInteger bigInteger = this.f2306c;
        return iHashCode ^ (bigInteger != null ? bigInteger.hashCode() : 0);
    }
}
