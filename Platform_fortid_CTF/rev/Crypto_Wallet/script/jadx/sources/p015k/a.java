package p015k;

import java.util.concurrent.Executors;

/* JADX INFO: loaded from: classes.dex */
public final class a extends c {
    public static volatile a b;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object f2832a;

    public a(int i2) {
        switch (i2) {
            case 1:
                this.f2832a = new Object();
                Executors.newFixedThreadPool(4, new b());
                break;
            default:
                this.f2832a = new a(1);
                break;
        }
    }

    public static a k() {
        if (b != null) {
            return b;
        }
        synchronized (a.class) {
            try {
                if (b == null) {
                    b = new a(0);
                }
            } catch (Throwable th) {
                throw th;
            }
        }
        return b;
    }
}
