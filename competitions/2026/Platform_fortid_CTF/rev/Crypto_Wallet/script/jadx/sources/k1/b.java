package k1;

import B.i;

/* JADX INFO: loaded from: classes.dex */
public abstract class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final i f2862a = new i(20);

    public static byte[] a(String str) {
        try {
            return f2862a.e(str, str.length());
        } catch (Exception e2) {
            a aVar = new a("exception decoding Hex string: " + e2.getMessage(), 0);
            aVar.f2861h = e2;
            throw aVar;
        }
    }
}
