package androidx.lifecycle;

import android.os.Handler;

/* JADX INFO: loaded from: classes.dex */
public final class B implements r {

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final B f1443i = new B();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f1444a;
    public int b;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Handler f1447e;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f1445c = true;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1446d = true;
    public final t f = new t(this);
    public final G0.f g = new G0.f(8, this);

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final C.g f1448h = new C.g(20, this);

    public final void a() {
        int i2 = this.b + 1;
        this.b = i2;
        if (i2 == 1) {
            if (this.f1445c) {
                this.f.d(EnumC0088l.ON_RESUME);
                this.f1445c = false;
            } else {
                Handler handler = this.f1447e;
                T0.c.b(handler);
                handler.removeCallbacks(this.g);
            }
        }
    }

    @Override // androidx.lifecycle.r
    public final t d() {
        return this.f;
    }
}
