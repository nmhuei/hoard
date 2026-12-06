package K;

import android.animation.ValueAnimator;
import android.os.Build;
import android.view.View;
import android.view.WindowInsets;
import android.view.animation.Interpolator;
import java.util.Objects;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class O implements View.OnApplyWindowInsetsListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0012d f412a;
    public h0 b;

    public O(View view, C0012d c0012d) {
        h0 h0VarB;
        this.f412a = c0012d;
        WeakHashMap weakHashMap = J.f401a;
        h0 h0VarA = C.a(view);
        if (h0VarA != null) {
            int i2 = Build.VERSION.SDK_INT;
            h0VarB = (i2 >= 30 ? new Y(h0VarA) : i2 >= 29 ? new X(h0VarA) : new W(h0VarA)).b();
        } else {
            h0VarB = null;
        }
        this.b = h0VarB;
    }

    @Override // android.view.View.OnApplyWindowInsetsListener
    public final WindowInsets onApplyWindowInsets(View view, WindowInsets windowInsets) {
        f0 f0Var;
        Interpolator interpolator;
        if (!view.isLaidOut()) {
            this.b = h0.g(view, windowInsets);
            return P.i(view, windowInsets);
        }
        h0 h0VarG = h0.g(view, windowInsets);
        if (this.b == null) {
            WeakHashMap weakHashMap = J.f401a;
            this.b = C.a(view);
        }
        if (this.b == null) {
            this.b = h0VarG;
            return P.i(view, windowInsets);
        }
        C0012d c0012dJ = P.j(view);
        if (c0012dJ != null && Objects.equals((WindowInsets) c0012dJ.b, windowInsets)) {
            return P.i(view, windowInsets);
        }
        h0 h0Var = this.b;
        int i2 = 1;
        int i3 = 0;
        while (true) {
            f0Var = h0VarG.f456a;
            if (i2 > 256) {
                break;
            }
            if (!f0Var.f(i2).equals(h0Var.f456a.f(i2))) {
                i3 |= i2;
            }
            i2 <<= 1;
        }
        if (i3 == 0) {
            return P.i(view, windowInsets);
        }
        h0 h0Var2 = this.b;
        if ((i3 & 8) != 0) {
            interpolator = f0Var.f(8).f47d > h0Var2.f456a.f(8).f47d ? P.f413e : P.f;
        } else {
            interpolator = P.g;
        }
        V v2 = new V(i3, interpolator, 160L);
        v2.f421a.d(0.0f);
        ValueAnimator duration = ValueAnimator.ofFloat(0.0f, 1.0f).setDuration(v2.f421a.a());
        C.d dVarF = f0Var.f(i3);
        C.d dVarF2 = h0Var2.f456a.f(i3);
        int iMin = Math.min(dVarF.f45a, dVarF2.f45a);
        int i4 = dVarF.b;
        int i5 = dVarF2.b;
        int iMin2 = Math.min(i4, i5);
        int i6 = dVarF.f46c;
        int i7 = dVarF2.f46c;
        int iMin3 = Math.min(i6, i7);
        int i8 = dVarF.f47d;
        int i9 = i3;
        int i10 = dVarF2.f47d;
        B.i iVar = new B.i(C.d.b(iMin, iMin2, iMin3, Math.min(i8, i10)), 2, C.d.b(Math.max(dVarF.f45a, dVarF2.f45a), Math.max(i4, i5), Math.max(i6, i7), Math.max(i8, i10)));
        P.f(view, windowInsets, false);
        duration.addUpdateListener(new M(v2, h0VarG, h0Var2, i9, view));
        duration.addListener(new N(v2, view));
        ViewTreeObserverOnPreDrawListenerC0025q.a(view, new H.p(view, v2, iVar, duration));
        this.b = h0VarG;
        return P.i(view, windowInsets);
    }
}
