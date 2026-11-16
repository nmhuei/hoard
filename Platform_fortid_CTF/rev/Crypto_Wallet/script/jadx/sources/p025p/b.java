package p025p;

import K.InterfaceC0023o;
import K.J;
import K.f0;
import K.h0;
import android.view.View;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import java.util.LinkedHashMap;
import java.util.Objects;
import java.util.WeakHashMap;
import p028q0.a;
import p039x.d;

/* JADX INFO: loaded from: classes.dex */
public final class b implements a, InterfaceC0023o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object f2923a;

    public /* synthetic */ b(Object obj) {
        this.f2923a = obj;
    }

    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        CoordinatorLayout coordinatorLayout = (CoordinatorLayout) this.f2923a;
        if (!Objects.equals(coordinatorLayout.f1147n, h0Var)) {
            coordinatorLayout.f1147n = h0Var;
            boolean z2 = h0Var.d() > 0;
            coordinatorLayout.f1148o = z2;
            coordinatorLayout.setWillNotDraw(!z2 && coordinatorLayout.getBackground() == null);
            f0 f0Var = h0Var.f456a;
            if (!f0Var.m()) {
                int childCount = coordinatorLayout.getChildCount();
                for (int i2 = 0; i2 < childCount; i2++) {
                    View childAt = coordinatorLayout.getChildAt(i2);
                    WeakHashMap weakHashMap = J.f401a;
                    if (childAt.getFitsSystemWindows() && ((d) childAt.getLayoutParams()).f3469a != null && f0Var.m()) {
                        break;
                    }
                }
            }
            coordinatorLayout.requestLayout();
        }
        return h0Var;
    }

    public b() {
        this.f2923a = new LinkedHashMap(0, 0.75f, true);
    }
}
