package g1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final BigInteger f2374a;
    public final BigInteger b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final BigInteger f2375c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final BigInteger f2376d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final BigInteger f2377e;
    public final BigInteger f;
    public final int g;

    public b(BigInteger[] bigIntegerArr, BigInteger[] bigIntegerArr2, BigInteger bigInteger, BigInteger bigInteger2, int i2) {
        a(bigIntegerArr, "v1");
        a(bigIntegerArr2, "v2");
        this.f2374a = bigIntegerArr[0];
        this.b = bigIntegerArr[1];
        this.f2375c = bigIntegerArr2[0];
        this.f2376d = bigIntegerArr2[1];
        this.f2377e = bigInteger;
        this.f = bigInteger2;
        this.g = i2;
    }

    public static void a(BigInteger[] bigIntegerArr, String str) {
        if (bigIntegerArr.length != 2 || bigIntegerArr[0] == null || bigIntegerArr[1] == null) {
            throw new IllegalArgumentException("'" + str + "' must consist of exactly 2 (non-null) values");
        }
    }
}
