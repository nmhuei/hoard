package K;

import android.view.WindowInsets;

/* JADX INFO: loaded from: classes.dex */
public class d0 extends c0 {

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public C.d f444n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public C.d f445o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public C.d f446p;

    public d0(h0 h0Var, WindowInsets windowInsets) {
        super(h0Var, windowInsets);
        this.f444n = null;
        this.f445o = null;
        this.f446p = null;
    }

    @Override // K.f0
    public C.d g() {
        if (this.f445o == null) {
            this.f445o = C.d.c(this.f434c.getMandatorySystemGestureInsets());
        }
        return this.f445o;
    }

    @Override // K.f0
    public C.d i() {
        if (this.f444n == null) {
            this.f444n = C.d.c(this.f434c.getSystemGestureInsets());
        }
        return this.f444n;
    }

    @Override // K.f0
    public C.d k() {
        if (this.f446p == null) {
            this.f446p = C.d.c(this.f434c.getTappableElementInsets());
        }
        return this.f446p;
    }

    @Override // K.a0, K.f0
    public h0 l(int i2, int i3, int i4, int i5) {
        return h0.g(null, this.f434c.inset(i2, i3, i4, i5));
    }

    @Override // K.b0, K.f0
    public void q(C.d dVar) {
    }
}
