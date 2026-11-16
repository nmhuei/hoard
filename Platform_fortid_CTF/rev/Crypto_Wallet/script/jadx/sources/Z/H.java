package Z;

import K.C0018j;
import K.C0022n;
import android.view.View;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public abstract class H {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public C f651a;
    public ArrayList b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public long f652c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public long f653d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public long f654e;
    public long f;

    public static void b(a0 a0Var) {
        RecyclerView recyclerView;
        int i2 = a0Var.f712j;
        if (a0Var.g() || (i2 & 4) != 0 || (recyclerView = a0Var.f720r) == null) {
            return;
        }
        recyclerView.F(a0Var);
    }

    public abstract boolean a(a0 a0Var, a0 a0Var2, C0022n c0022n, C0022n c0022n2);

    public final void c(a0 a0Var) {
        C c2 = this.f651a;
        if (c2 != null) {
            boolean z2 = true;
            a0Var.o(true);
            if (a0Var.f710h != null && a0Var.f711i == null) {
                a0Var.f710h = null;
            }
            a0Var.f711i = null;
            if ((a0Var.f712j & 16) != 0) {
                return;
            }
            RecyclerView recyclerView = c2.f649a;
            recyclerView.a0();
            C0018j c0018j = recyclerView.f1547e;
            C c3 = (C) c0018j.b;
            RecyclerView recyclerView2 = c3.f649a;
            View view = a0Var.f706a;
            int iIndexOfChild = recyclerView2.indexOfChild(view);
            if (iIndexOfChild == -1) {
                c0018j.u(view);
            } else {
                C0036c c0036c = (C0036c) c0018j.f460c;
                if (c0036c.d(iIndexOfChild)) {
                    c0036c.f(iIndexOfChild);
                    c0018j.u(view);
                    c3.h(iIndexOfChild);
                } else {
                    z2 = false;
                }
            }
            if (z2) {
                a0 a0VarI = RecyclerView.I(view);
                S s2 = recyclerView.b;
                s2.j(a0VarI);
                s2.g(a0VarI);
            }
            recyclerView.b0(!z2);
            if (z2 || !a0Var.k()) {
                return;
            }
            recyclerView.removeDetachedView(view, false);
        }
    }

    public abstract void d(a0 a0Var);

    public abstract void e();

    public abstract boolean f();
}
