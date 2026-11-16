package K;

import android.os.Build;
import android.view.View;
import android.view.WindowInsets;
import java.util.Objects;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class h0 {
    public static final h0 b;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final f0 f456a;

    static {
        if (Build.VERSION.SDK_INT >= 30) {
            b = e0.f447q;
        } else {
            b = f0.b;
        }
    }

    public h0(WindowInsets windowInsets) {
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 30) {
            this.f456a = new e0(this, windowInsets);
            return;
        }
        if (i2 >= 29) {
            this.f456a = new d0(this, windowInsets);
        } else if (i2 >= 28) {
            this.f456a = new c0(this, windowInsets);
        } else {
            this.f456a = new b0(this, windowInsets);
        }
    }

    public static C.d e(C.d dVar, int i2, int i3, int i4, int i5) {
        int iMax = Math.max(0, dVar.f45a - i2);
        int iMax2 = Math.max(0, dVar.b - i3);
        int iMax3 = Math.max(0, dVar.f46c - i4);
        int iMax4 = Math.max(0, dVar.f47d - i5);
        return (iMax == i2 && iMax2 == i3 && iMax3 == i4 && iMax4 == i5) ? dVar : C.d.b(iMax, iMax2, iMax3, iMax4);
    }

    public static h0 g(View view, WindowInsets windowInsets) {
        windowInsets.getClass();
        h0 h0Var = new h0(windowInsets);
        if (view != null && view.isAttachedToWindow()) {
            WeakHashMap weakHashMap = J.f401a;
            h0 h0VarA = C.a(view);
            f0 f0Var = h0Var.f456a;
            f0Var.p(h0VarA);
            f0Var.d(view.getRootView());
        }
        return h0Var;
    }

    public final int a() {
        return this.f456a.j().f47d;
    }

    public final int b() {
        return this.f456a.j().f45a;
    }

    public final int c() {
        return this.f456a.j().f46c;
    }

    public final int d() {
        return this.f456a.j().b;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof h0)) {
            return false;
        }
        return Objects.equals(this.f456a, ((h0) obj).f456a);
    }

    public final WindowInsets f() {
        f0 f0Var = this.f456a;
        if (f0Var instanceof a0) {
            return ((a0) f0Var).f434c;
        }
        return null;
    }

    public final int hashCode() {
        f0 f0Var = this.f456a;
        if (f0Var == null) {
            return 0;
        }
        return f0Var.hashCode();
    }

    public h0() {
        this.f456a = new f0(this);
    }
}
