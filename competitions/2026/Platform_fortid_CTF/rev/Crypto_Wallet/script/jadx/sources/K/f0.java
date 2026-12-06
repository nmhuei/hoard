package K;

import android.os.Build;
import android.view.View;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public class f0 {
    public static final h0 b;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final h0 f449a;

    static {
        Z x2;
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 30) {
            x2 = new Y();
        } else {
            x2 = i2 >= 29 ? new X() : new W();
        }
        b = x2.b().f456a.a().f456a.b().f456a.c();
    }

    public f0(h0 h0Var) {
        this.f449a = h0Var;
    }

    public h0 a() {
        return this.f449a;
    }

    public h0 b() {
        return this.f449a;
    }

    public h0 c() {
        return this.f449a;
    }

    public void d(View view) {
    }

    public C0016h e() {
        return null;
    }

    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof f0)) {
            return false;
        }
        f0 f0Var = (f0) obj;
        return n() == f0Var.n() && m() == f0Var.m() && Objects.equals(j(), f0Var.j()) && Objects.equals(h(), f0Var.h()) && Objects.equals(e(), f0Var.e());
    }

    public C.d f(int i2) {
        return C.d.f44e;
    }

    public C.d g() {
        return j();
    }

    public C.d h() {
        return C.d.f44e;
    }

    public int hashCode() {
        return Objects.hash(Boolean.valueOf(n()), Boolean.valueOf(m()), j(), h(), e());
    }

    public C.d i() {
        return j();
    }

    public C.d j() {
        return C.d.f44e;
    }

    public C.d k() {
        return j();
    }

    public h0 l(int i2, int i3, int i4, int i5) {
        return b;
    }

    public boolean m() {
        return false;
    }

    public boolean n() {
        return false;
    }

    public void o(C.d[] dVarArr) {
    }

    public void p(h0 h0Var) {
    }

    public void q(C.d dVar) {
    }
}
