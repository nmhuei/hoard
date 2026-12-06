package p020m0;

import K.J;
import android.view.View;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import com.google.android.material.datepicker.l;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class a extends p039x.a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public l f2883a;

    @Override // p039x.a
    public boolean g(CoordinatorLayout coordinatorLayout, View view, int i2) {
        r(coordinatorLayout, view, i2);
        if (this.f2883a == null) {
            this.f2883a = new l(view);
        }
        l lVar = this.f2883a;
        View view2 = (View) lVar.f1785a;
        lVar.b = view2.getTop();
        lVar.f1786c = view2.getLeft();
        l lVar2 = this.f2883a;
        View view3 = (View) lVar2.f1785a;
        int top = 0 - (view3.getTop() - lVar2.b);
        WeakHashMap weakHashMap = J.f401a;
        view3.offsetTopAndBottom(top);
        view3.offsetLeftAndRight(0 - (view3.getLeft() - lVar2.f1786c));
        return true;
    }

    public void r(CoordinatorLayout coordinatorLayout, View view, int i2) {
        coordinatorLayout.q(view, i2);
    }
}
