package h1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class e implements a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final BigInteger f2436a;

    public e(BigInteger bigInteger) {
        this.f2436a = bigInteger;
    }

    @Override // h1.a
    public final int a() {
        return 1;
    }

    @Override // h1.a
    public final BigInteger b() {
        return this.f2436a;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj instanceof e) {
            return this.f2436a.equals(((e) obj).f2436a);
        }
        return false;
    }

    public final int hashCode() {
        return this.f2436a.hashCode();
    }
}
