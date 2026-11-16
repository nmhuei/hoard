package K;

import android.view.WindowInsets;

/* JADX INFO: loaded from: classes.dex */
public class X extends Z {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final WindowInsets.Builder f426c;

    public X() {
        this.f426c = C.b.f();
    }

    @Override // K.Z
    public h0 b() {
        a();
        h0 h0VarG = h0.g(null, this.f426c.build());
        h0VarG.f456a.o(this.b);
        return h0VarG;
    }

    @Override // K.Z
    public void d(C.d dVar) {
        this.f426c.setMandatorySystemGestureInsets(dVar.d());
    }

    @Override // K.Z
    public void e(C.d dVar) {
        this.f426c.setStableInsets(dVar.d());
    }

    @Override // K.Z
    public void f(C.d dVar) {
        this.f426c.setSystemGestureInsets(dVar.d());
    }

    @Override // K.Z
    public void g(C.d dVar) {
        this.f426c.setSystemWindowInsets(dVar.d());
    }

    @Override // K.Z
    public void h(C.d dVar) {
        this.f426c.setTappableElementInsets(dVar.d());
    }

    public X(h0 h0Var) {
        WindowInsets.Builder builderF;
        super(h0Var);
        WindowInsets windowInsetsF = h0Var.f();
        if (windowInsetsF != null) {
            builderF = C.b.g(windowInsetsF);
        } else {
            builderF = C.b.f();
        }
        this.f426c = builderF;
    }
}
