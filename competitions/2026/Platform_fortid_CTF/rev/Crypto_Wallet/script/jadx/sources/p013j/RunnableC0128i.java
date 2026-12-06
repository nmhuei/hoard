package p013j;

import android.view.View;
import p011i.k;
import p011i.m;

/* JADX INFO: renamed from: j.i, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0128i implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0124g f2729a;
    public final /* synthetic */ C0132k b;

    public RunnableC0128i(C0132k c0132k, C0124g c0124g) {
        this.b = c0132k;
        this.f2729a = c0124g;
    }

    @Override // java.lang.Runnable
    public final void run() {
        k kVar;
        C0132k c0132k = this.b;
        m mVar = c0132k.f2736c;
        if (mVar != null && (kVar = mVar.f2512e) != null) {
            kVar.g(mVar);
        }
        View view = (View) c0132k.f2739h;
        if (view != null && view.getWindowToken() != null) {
            C0124g c0124g = this.f2729a;
            if (c0124g.b()) {
                c0132k.f2750s = c0124g;
            } else if (c0124g.f2570e != null) {
                c0124g.d(0, 0, false, false);
                c0132k.f2750s = c0124g;
            }
        }
        c0132k.f2752u = null;
    }
}
