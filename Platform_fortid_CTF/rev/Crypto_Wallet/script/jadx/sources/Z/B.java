package Z;

import android.view.View;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class B extends N {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public RecyclerView f646a;
    public final d0 b = new d0(this);

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public C0057y f647c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C0057y f648d;

    public static int b(View view, AbstractC0058z abstractC0058z) {
        return ((abstractC0058z.c(view) / 2) + abstractC0058z.e(view)) - ((abstractC0058z.l() / 2) + abstractC0058z.k());
    }

    public static View c(L l2, AbstractC0058z abstractC0058z) {
        int iV = l2.v();
        View view = null;
        if (iV == 0) {
            return null;
        }
        int iL = (abstractC0058z.l() / 2) + abstractC0058z.k();
        int i2 = Integer.MAX_VALUE;
        for (int i3 = 0; i3 < iV; i3++) {
            View viewU = l2.u(i3);
            int iAbs = Math.abs(((abstractC0058z.c(viewU) / 2) + abstractC0058z.e(viewU)) - iL);
            if (iAbs < i2) {
                view = viewU;
                i2 = iAbs;
            }
        }
        return view;
    }

    public final int[] a(L l2, View view) {
        int[] iArr = new int[2];
        if (l2.d()) {
            iArr[0] = b(view, d(l2));
        } else {
            iArr[0] = 0;
        }
        if (l2.e()) {
            iArr[1] = b(view, e(l2));
        } else {
            iArr[1] = 0;
        }
        return iArr;
    }

    public final AbstractC0058z d(L l2) {
        C0057y c0057y = this.f648d;
        if (c0057y == null || ((L) c0057y.b) != l2) {
            this.f648d = new C0057y(l2, 0);
        }
        return this.f648d;
    }

    public final AbstractC0058z e(L l2) {
        C0057y c0057y = this.f647c;
        if (c0057y == null || ((L) c0057y.b) != l2) {
            this.f647c = new C0057y(l2, 1);
        }
        return this.f647c;
    }

    public final void f() {
        L layoutManager;
        View viewC;
        RecyclerView recyclerView = this.f646a;
        if (recyclerView == null || (layoutManager = recyclerView.getLayoutManager()) == null) {
            return;
        }
        if (layoutManager.e()) {
            viewC = c(layoutManager, e(layoutManager));
        } else {
            viewC = layoutManager.d() ? c(layoutManager, d(layoutManager)) : null;
        }
        if (viewC == null) {
            return;
        }
        int[] iArrA = a(layoutManager, viewC);
        int i2 = iArrA[0];
        if (i2 == 0 && iArrA[1] == 0) {
            return;
        }
        this.f646a.Z(i2, iArrA[1], false);
    }
}
