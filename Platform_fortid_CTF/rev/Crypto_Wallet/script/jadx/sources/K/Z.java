package K;

/* JADX INFO: loaded from: classes.dex */
public abstract class Z {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final h0 f427a;
    public C.d[] b;

    public Z() {
        this(new h0());
    }

    public final void a() {
        C.d[] dVarArr = this.b;
        if (dVarArr != null) {
            C.d dVarF = dVarArr[0];
            C.d dVarF2 = dVarArr[1];
            h0 h0Var = this.f427a;
            if (dVarF2 == null) {
                dVarF2 = h0Var.f456a.f(2);
            }
            if (dVarF == null) {
                dVarF = h0Var.f456a.f(1);
            }
            g(C.d.a(dVarF, dVarF2));
            C.d dVar = this.b[A.a.T(16)];
            if (dVar != null) {
                f(dVar);
            }
            C.d dVar2 = this.b[A.a.T(32)];
            if (dVar2 != null) {
                d(dVar2);
            }
            C.d dVar3 = this.b[A.a.T(64)];
            if (dVar3 != null) {
                h(dVar3);
            }
        }
    }

    public abstract h0 b();

    public void c(int i2, C.d dVar) {
        if (this.b == null) {
            this.b = new C.d[9];
        }
        for (int i3 = 1; i3 <= 256; i3 <<= 1) {
            if ((i2 & i3) != 0) {
                this.b[A.a.T(i3)] = dVar;
            }
        }
    }

    public void d(C.d dVar) {
    }

    public abstract void e(C.d dVar);

    public void f(C.d dVar) {
    }

    public abstract void g(C.d dVar);

    public void h(C.d dVar) {
    }

    public Z(h0 h0Var) {
        this.f427a = h0Var;
    }
}
