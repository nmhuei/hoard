package p005d0;

import P.e;
import android.view.ViewGroup;

/* JADX INFO: renamed from: d0.d, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0093d extends n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f2021a = false;
    public final ViewGroup b;

    public C0093d(ViewGroup viewGroup) {
        this.b = viewGroup;
    }

    @Override // p005d0.n, p005d0.k
    public final void a() {
        e.W(this.b, false);
    }

    @Override // p005d0.k
    public final void c(m mVar) {
        if (!this.f2021a) {
            e.W(this.b, false);
        }
        mVar.x(this);
    }

    @Override // p005d0.n, p005d0.k
    public final void d() {
        e.W(this.b, true);
    }

    @Override // p005d0.n, p005d0.k
    public final void e(m mVar) {
        e.W(this.b, false);
        this.f2021a = true;
    }
}
