package p023o;

import T0.c;
import java.util.ConcurrentModificationException;
import p025p.a;

/* JADX INFO: loaded from: classes.dex */
public abstract class i {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final Object f2916a = new Object();
    public static final Object b = new Object();

    public static final int a(g gVar, Object obj, int i2) {
        c.e(gVar, "<this>");
        int i3 = gVar.f2912i;
        if (i3 == 0) {
            return -1;
        }
        try {
            int iA = a.a(gVar.f2912i, i2, gVar.g);
            if (iA < 0 || c.a(obj, gVar.f2911h[iA])) {
                return iA;
            }
            int i4 = iA + 1;
            while (i4 < i3 && gVar.g[i4] == i2) {
                if (c.a(obj, gVar.f2911h[i4])) {
                    return i4;
                }
                i4++;
            }
            for (int i5 = iA - 1; i5 >= 0 && gVar.g[i5] == i2; i5--) {
                if (c.a(obj, gVar.f2911h[i5])) {
                    return i5;
                }
            }
            return ~i4;
        } catch (IndexOutOfBoundsException unused) {
            throw new ConcurrentModificationException();
        }
    }
}
