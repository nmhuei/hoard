package K;

import android.view.WindowInsets;

/* JADX INFO: loaded from: classes.dex */
public class b0 extends a0 {

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public C.d f439m;

    public b0(h0 h0Var, WindowInsets windowInsets) {
        super(h0Var, windowInsets);
        this.f439m = null;
    }

    @Override // K.f0
    public h0 b() {
        return h0.g(null, this.f434c.consumeStableInsets());
    }

    @Override // K.f0
    public h0 c() {
        return h0.g(null, this.f434c.consumeSystemWindowInsets());
    }

    @Override // K.f0
    public final C.d h() {
        if (this.f439m == null) {
            WindowInsets windowInsets = this.f434c;
            this.f439m = C.d.b(windowInsets.getStableInsetLeft(), windowInsets.getStableInsetTop(), windowInsets.getStableInsetRight(), windowInsets.getStableInsetBottom());
        }
        return this.f439m;
    }

    @Override // K.f0
    public boolean m() {
        return this.f434c.isConsumed();
    }

    @Override // K.f0
    public void q(C.d dVar) {
        this.f439m = dVar;
    }
}
