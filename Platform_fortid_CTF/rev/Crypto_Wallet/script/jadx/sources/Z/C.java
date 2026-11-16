package Z;

import K.C0022n;
import android.view.View;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class C {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ RecyclerView f649a;

    public /* synthetic */ C(RecyclerView recyclerView) {
        this.f649a = recyclerView;
    }

    public void a(C0034a c0034a) {
        int i2 = c0034a.f703a;
        RecyclerView recyclerView = this.f649a;
        if (i2 == 1) {
            recyclerView.f1558l.W(c0034a.b, c0034a.f704c);
            return;
        }
        if (i2 == 2) {
            recyclerView.f1558l.Z(c0034a.b, c0034a.f704c);
        } else if (i2 == 4) {
            recyclerView.f1558l.a0(c0034a.b, c0034a.f704c);
        } else {
            if (i2 != 8) {
                return;
            }
            recyclerView.f1558l.Y(c0034a.b, c0034a.f704c);
        }
    }

    public a0 b(int i2) {
        RecyclerView recyclerView = this.f649a;
        int iM = recyclerView.f1547e.m();
        a0 a0Var = null;
        for (int i3 = 0; i3 < iM; i3++) {
            a0 a0VarI = RecyclerView.I(recyclerView.f1547e.l(i3));
            if (a0VarI != null && !a0VarI.i() && a0VarI.f707c == i2) {
                if (!((ArrayList) recyclerView.f1547e.f461d).contains(a0VarI.f706a)) {
                    a0Var = a0VarI;
                    break;
                }
                a0Var = a0VarI;
            }
        }
        if (a0Var == null || ((ArrayList) recyclerView.f1547e.f461d).contains(a0Var.f706a)) {
            return null;
        }
        return a0Var;
    }

    public void c(int i2, int i3) {
        int i4;
        int i5;
        RecyclerView recyclerView = this.f649a;
        int iM = recyclerView.f1547e.m();
        int i6 = i3 + i2;
        for (int i7 = 0; i7 < iM; i7++) {
            View viewL = recyclerView.f1547e.l(i7);
            a0 a0VarI = RecyclerView.I(viewL);
            if (a0VarI != null && !a0VarI.p() && (i5 = a0VarI.f707c) >= i2 && i5 < i6) {
                a0VarI.a(2);
                a0VarI.a(1024);
                ((M) viewL.getLayoutParams()).f672c = true;
            }
        }
        S s2 = recyclerView.b;
        ArrayList arrayList = s2.f679c;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            a0 a0Var = (a0) arrayList.get(size);
            if (a0Var != null && (i4 = a0Var.f707c) >= i2 && i4 < i6) {
                a0Var.a(2);
                s2.e(size);
            }
        }
        recyclerView.g0 = true;
    }

    public void d(int i2, int i3) {
        RecyclerView recyclerView = this.f649a;
        int iM = recyclerView.f1547e.m();
        for (int i4 = 0; i4 < iM; i4++) {
            a0 a0VarI = RecyclerView.I(recyclerView.f1547e.l(i4));
            if (a0VarI != null && !a0VarI.p() && a0VarI.f707c >= i2) {
                a0VarI.m(i3, false);
                recyclerView.f1544c0.f = true;
            }
        }
        ArrayList arrayList = recyclerView.b.f679c;
        int size = arrayList.size();
        for (int i5 = 0; i5 < size; i5++) {
            a0 a0Var = (a0) arrayList.get(i5);
            if (a0Var != null && a0Var.f707c >= i2) {
                a0Var.m(i3, true);
            }
        }
        recyclerView.requestLayout();
        recyclerView.f1549f0 = true;
    }

    public void e(int i2, int i3) {
        int i4;
        int i5;
        int i6;
        int i7;
        int i8;
        int i9;
        int i10;
        RecyclerView recyclerView = this.f649a;
        int iM = recyclerView.f1547e.m();
        int i11 = -1;
        if (i2 < i3) {
            i5 = i2;
            i4 = i3;
            i6 = -1;
        } else {
            i4 = i2;
            i5 = i3;
            i6 = 1;
        }
        for (int i12 = 0; i12 < iM; i12++) {
            a0 a0VarI = RecyclerView.I(recyclerView.f1547e.l(i12));
            if (a0VarI != null && (i10 = a0VarI.f707c) >= i5 && i10 <= i4) {
                if (i10 == i2) {
                    a0VarI.m(i3 - i2, false);
                } else {
                    a0VarI.m(i6, false);
                }
                recyclerView.f1544c0.f = true;
            }
        }
        S s2 = recyclerView.b;
        s2.getClass();
        if (i2 < i3) {
            i8 = i2;
            i7 = i3;
        } else {
            i7 = i2;
            i8 = i3;
            i11 = 1;
        }
        ArrayList arrayList = s2.f679c;
        int size = arrayList.size();
        for (int i13 = 0; i13 < size; i13++) {
            a0 a0Var = (a0) arrayList.get(i13);
            if (a0Var != null && (i9 = a0Var.f707c) >= i8 && i9 <= i7) {
                if (i9 == i2) {
                    a0Var.m(i3 - i2, false);
                } else {
                    a0Var.m(i11, false);
                }
            }
        }
        recyclerView.requestLayout();
        recyclerView.f1549f0 = true;
    }

    /* JADX WARN: Code duplicated, block: B:9:0x0029  */
    public void f(a0 a0Var, C0022n c0022n, C0022n c0022n2) {
        boolean zG;
        RecyclerView recyclerView = this.f649a;
        recyclerView.getClass();
        a0Var.o(false);
        C0043j c0043j = (C0043j) recyclerView.f1524H;
        if (c0022n != null) {
            c0043j.getClass();
            int i2 = c0022n.f467a;
            int i3 = c0022n2.f467a;
            if (i2 == i3 && c0022n.b == c0022n2.b) {
                c0043j.l(a0Var);
                a0Var.f706a.setAlpha(0.0f);
                c0043j.f776i.add(a0Var);
                zG = true;
            } else {
                zG = c0043j.g(a0Var, i2, c0022n.b, i3, c0022n2.b);
            }
        } else {
            c0043j.l(a0Var);
            a0Var.f706a.setAlpha(0.0f);
            c0043j.f776i.add(a0Var);
            zG = true;
        }
        if (zG) {
            recyclerView.S();
        }
    }

    public void g(a0 a0Var, C0022n c0022n, C0022n c0022n2) {
        boolean zG;
        RecyclerView recyclerView = this.f649a;
        recyclerView.b.j(a0Var);
        recyclerView.f(a0Var);
        a0Var.o(false);
        C0043j c0043j = (C0043j) recyclerView.f1524H;
        c0043j.getClass();
        int i2 = c0022n.f467a;
        int i3 = c0022n.b;
        View view = a0Var.f706a;
        int left = c0022n2 == null ? view.getLeft() : c0022n2.f467a;
        int top = c0022n2 == null ? view.getTop() : c0022n2.b;
        if (a0Var.i() || (i2 == left && i3 == top)) {
            c0043j.l(a0Var);
            c0043j.f775h.add(a0Var);
            zG = true;
        } else {
            view.layout(left, top, view.getWidth() + left, view.getHeight() + top);
            zG = c0043j.g(a0Var, i2, i3, left, top);
        }
        if (zG) {
            recyclerView.S();
        }
    }

    public void h(int i2) {
        RecyclerView recyclerView = this.f649a;
        View childAt = recyclerView.getChildAt(i2);
        if (childAt != null) {
            RecyclerView.I(childAt);
            childAt.clearAnimation();
        }
        recyclerView.removeViewAt(i2);
    }
}
