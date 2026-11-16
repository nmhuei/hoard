package p014j0;

import Z0.d;
import b1.b;
import b1.c;
import j1.e;
import java.math.BigInteger;
import java.util.Hashtable;
import java.util.LinkedHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final a f2825a = new a();
    public static final b b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final BigInteger f2826c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static volatile LinkedHashMap f2827d;

    static {
        c cVar;
        Hashtable hashtable = a1.c.f891a;
        int i2 = e.f2831a;
        char[] charArray = "secp256k1".toCharArray();
        boolean z2 = false;
        for (int i3 = 0; i3 != charArray.length; i3++) {
            char c2 = charArray[i3];
            if ('A' <= c2 && 'Z' >= c2) {
                charArray[i3] = (char) (c2 + ' ');
                z2 = true;
            }
        }
        d dVar = (d) hashtable.get(z2 ? new String(charArray) : "secp256k1");
        b bVar = null;
        if (dVar != null && (cVar = (c) a1.c.b.get(dVar)) != null) {
            synchronized (cVar) {
                try {
                    if (cVar.b == null) {
                        cVar.b = cVar.b();
                    }
                    bVar = cVar.b;
                } catch (Throwable th) {
                    throw th;
                }
            }
        }
        b = bVar;
        BigInteger bigInteger = bVar.f1612j;
        T0.c.d(bigInteger, "getN(...)");
        f2826c = bigInteger;
    }

    public static byte[] a(BigInteger bigInteger) {
        byte[] byteArray = bigInteger.toByteArray();
        if (byteArray.length == 32) {
            return byteArray;
        }
        return byteArray.length > 32 ? M0.b.D0(byteArray.length - 32, byteArray.length, byteArray) : M0.b.E0(new byte[32 - byteArray.length], byteArray);
    }
}
