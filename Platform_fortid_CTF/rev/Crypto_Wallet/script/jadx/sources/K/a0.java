package K;

import android.annotation.SuppressLint;
import android.graphics.Rect;
import android.os.Build;
import android.util.Log;
import android.view.View;
import android.view.WindowInsets;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public abstract class a0 extends f0 {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static boolean f429h = false;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static Method f430i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static Class f431j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public static Field f432k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static Field f433l;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final WindowInsets f434c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C.d[] f435d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public C.d f436e;
    public h0 f;
    public C.d g;

    public a0(h0 h0Var, WindowInsets windowInsets) {
        super(h0Var);
        this.f436e = null;
        this.f434c = windowInsets;
    }

    @SuppressLint({"WrongConstant"})
    private C.d r(int i2, boolean z2) {
        C.d dVarA = C.d.f44e;
        for (int i3 = 1; i3 <= 256; i3 <<= 1) {
            if ((i2 & i3) != 0) {
                dVarA = C.d.a(dVarA, s(i3, z2));
            }
        }
        return dVarA;
    }

    private C.d t() {
        h0 h0Var = this.f;
        return h0Var != null ? h0Var.f456a.h() : C.d.f44e;
    }

    private C.d u(View view) {
        if (Build.VERSION.SDK_INT >= 30) {
            throw new UnsupportedOperationException("getVisibleInsets() should not be called on API >= 30. Use WindowInsets.isVisible() instead.");
        }
        if (!f429h) {
            v();
        }
        Method method = f430i;
        if (method != null && f431j != null && f432k != null) {
            try {
                Object objInvoke = method.invoke(view, null);
                if (objInvoke == null) {
                    Log.w("WindowInsetsCompat", "Failed to get visible insets. getViewRootImpl() returned null from the provided view. This means that the view is either not attached or the method has been overridden", new NullPointerException());
                    return null;
                }
                Rect rect = (Rect) f432k.get(f433l.get(objInvoke));
                if (rect != null) {
                    return C.d.b(rect.left, rect.top, rect.right, rect.bottom);
                }
                return null;
            } catch (ReflectiveOperationException e2) {
                Log.e("WindowInsetsCompat", "Failed to get visible insets. (Reflection error). " + e2.getMessage(), e2);
            }
        }
        return null;
    }

    @SuppressLint({"PrivateApi"})
    private static void v() {
        try {
            f430i = View.class.getDeclaredMethod("getViewRootImpl", null);
            Class<?> cls = Class.forName("android.view.View$AttachInfo");
            f431j = cls;
            f432k = cls.getDeclaredField("mVisibleInsets");
            f433l = Class.forName("android.view.ViewRootImpl").getDeclaredField("mAttachInfo");
            f432k.setAccessible(true);
            f433l.setAccessible(true);
        } catch (ReflectiveOperationException e2) {
            Log.e("WindowInsetsCompat", "Failed to get visible insets. (Reflection error). " + e2.getMessage(), e2);
        }
        f429h = true;
    }

    @Override // K.f0
    public void d(View view) {
        C.d dVarU = u(view);
        if (dVarU == null) {
            dVarU = C.d.f44e;
        }
        w(dVarU);
    }

    @Override // K.f0
    public boolean equals(Object obj) {
        if (super.equals(obj)) {
            return Objects.equals(this.g, ((a0) obj).g);
        }
        return false;
    }

    @Override // K.f0
    public C.d f(int i2) {
        return r(i2, false);
    }

    @Override // K.f0
    public final C.d j() {
        if (this.f436e == null) {
            WindowInsets windowInsets = this.f434c;
            this.f436e = C.d.b(windowInsets.getSystemWindowInsetLeft(), windowInsets.getSystemWindowInsetTop(), windowInsets.getSystemWindowInsetRight(), windowInsets.getSystemWindowInsetBottom());
        }
        return this.f436e;
    }

    @Override // K.f0
    public h0 l(int i2, int i3, int i4, int i5) {
        Z x2;
        h0 h0VarG = h0.g(null, this.f434c);
        int i6 = Build.VERSION.SDK_INT;
        if (i6 >= 30) {
            x2 = new Y(h0VarG);
        } else {
            x2 = i6 >= 29 ? new X(h0VarG) : new W(h0VarG);
        }
        x2.g(h0.e(j(), i2, i3, i4, i5));
        x2.e(h0.e(h(), i2, i3, i4, i5));
        return x2.b();
    }

    @Override // K.f0
    public boolean n() {
        return this.f434c.isRound();
    }

    @Override // K.f0
    public void o(C.d[] dVarArr) {
        this.f435d = dVarArr;
    }

    @Override // K.f0
    public void p(h0 h0Var) {
        this.f = h0Var;
    }

    public C.d s(int i2, boolean z2) {
        C.d dVarH;
        int i3;
        if (i2 == 1) {
            return z2 ? C.d.b(0, Math.max(t().b, j().b), 0, 0) : C.d.b(0, j().b, 0, 0);
        }
        if (i2 == 2) {
            if (z2) {
                C.d dVarT = t();
                C.d dVarH2 = h();
                return C.d.b(Math.max(dVarT.f45a, dVarH2.f45a), 0, Math.max(dVarT.f46c, dVarH2.f46c), Math.max(dVarT.f47d, dVarH2.f47d));
            }
            C.d dVarJ = j();
            h0 h0Var = this.f;
            dVarH = h0Var != null ? h0Var.f456a.h() : null;
            int iMin = dVarJ.f47d;
            if (dVarH != null) {
                iMin = Math.min(iMin, dVarH.f47d);
            }
            return C.d.b(dVarJ.f45a, 0, dVarJ.f46c, iMin);
        }
        C.d dVar = C.d.f44e;
        if (i2 == 8) {
            C.d[] dVarArr = this.f435d;
            dVarH = dVarArr != null ? dVarArr[A.a.T(8)] : null;
            if (dVarH != null) {
                return dVarH;
            }
            C.d dVarJ2 = j();
            C.d dVarT2 = t();
            int i4 = dVarJ2.f47d;
            if (i4 > dVarT2.f47d) {
                return C.d.b(0, 0, 0, i4);
            }
            C.d dVar2 = this.g;
            return (dVar2 == null || dVar2.equals(dVar) || (i3 = this.g.f47d) <= dVarT2.f47d) ? dVar : C.d.b(0, 0, 0, i3);
        }
        if (i2 == 16) {
            return i();
        }
        if (i2 == 32) {
            return g();
        }
        if (i2 == 64) {
            return k();
        }
        if (i2 != 128) {
            return dVar;
        }
        h0 h0Var2 = this.f;
        C0016h c0016hE = h0Var2 != null ? h0Var2.f456a.e() : e();
        if (c0016hE == null) {
            return dVar;
        }
        int i5 = Build.VERSION.SDK_INT;
        return C.d.b(i5 >= 28 ? D.a.d(c0016hE.f455a) : 0, i5 >= 28 ? D.a.f(c0016hE.f455a) : 0, i5 >= 28 ? D.a.e(c0016hE.f455a) : 0, i5 >= 28 ? D.a.c(c0016hE.f455a) : 0);
    }

    public void w(C.d dVar) {
        this.g = dVar;
    }
}
