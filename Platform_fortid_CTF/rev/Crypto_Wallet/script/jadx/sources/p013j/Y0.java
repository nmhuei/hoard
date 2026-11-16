package p013j;

import android.content.Context;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewParent;
import androidx.appcompat.widget.Toolbar;
import java.util.ArrayList;
import p009h.b;
import p011i.E;
import p011i.m;
import p011i.o;
import p011i.q;
import p011i.y;

/* JADX INFO: loaded from: classes.dex */
public final class Y0 implements y {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public m f2687a;
    public o b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Toolbar f2688c;

    public Y0(Toolbar toolbar) {
        this.f2688c = toolbar;
    }

    @Override // p011i.y
    public final void a(m mVar, boolean z2) {
    }

    @Override // p011i.y
    public final void c() {
        if (this.b != null) {
            m mVar = this.f2687a;
            if (mVar != null) {
                int size = mVar.f.size();
                for (int i2 = 0; i2 < size; i2++) {
                    if (this.f2687a.getItem(i2) == this.b) {
                        return;
                    }
                }
            }
            d(this.b);
        }
    }

    @Override // p011i.y
    public final boolean d(o oVar) {
        Toolbar toolbar = this.f2688c;
        KeyEvent.Callback callback = toolbar.f1098i;
        if (callback instanceof b) {
            ((q) ((b) callback)).f2560a.onActionViewCollapsed();
        }
        toolbar.removeView(toolbar.f1098i);
        toolbar.removeView(toolbar.f1097h);
        toolbar.f1098i = null;
        ArrayList arrayList = toolbar.f1081E;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            toolbar.addView((View) arrayList.get(size));
        }
        arrayList.clear();
        this.b = null;
        toolbar.requestLayout();
        oVar.f2534C = false;
        oVar.f2545n.p(false);
        toolbar.u();
        return true;
    }

    @Override // p011i.y
    public final boolean f() {
        return false;
    }

    @Override // p011i.y
    public final void g(Context context, m mVar) {
        o oVar;
        m mVar2 = this.f2687a;
        if (mVar2 != null && (oVar = this.b) != null) {
            mVar2.d(oVar);
        }
        this.f2687a = mVar;
    }

    @Override // p011i.y
    public final boolean j(o oVar) {
        Toolbar toolbar = this.f2688c;
        toolbar.c();
        ViewParent parent = toolbar.f1097h.getParent();
        if (parent != toolbar) {
            if (parent instanceof ViewGroup) {
                ((ViewGroup) parent).removeView(toolbar.f1097h);
            }
            toolbar.addView(toolbar.f1097h);
        }
        View actionView = oVar.getActionView();
        toolbar.f1098i = actionView;
        this.b = oVar;
        ViewParent parent2 = actionView.getParent();
        if (parent2 != toolbar) {
            if (parent2 instanceof ViewGroup) {
                ((ViewGroup) parent2).removeView(toolbar.f1098i);
            }
            Z0 z0H = Toolbar.h();
            z0H.f2689a = (toolbar.f1103n & 112) | 8388611;
            z0H.b = 2;
            toolbar.f1098i.setLayoutParams(z0H);
            toolbar.addView(toolbar.f1098i);
        }
        for (int childCount = toolbar.getChildCount() - 1; childCount >= 0; childCount--) {
            View childAt = toolbar.getChildAt(childCount);
            if (((Z0) childAt.getLayoutParams()).b != 2 && childAt != toolbar.f1093a) {
                toolbar.removeViewAt(childCount);
                toolbar.f1081E.add(childAt);
            }
        }
        toolbar.requestLayout();
        oVar.f2534C = true;
        oVar.f2545n.p(false);
        KeyEvent.Callback callback = toolbar.f1098i;
        if (callback instanceof b) {
            ((q) ((b) callback)).f2560a.onActionViewExpanded();
        }
        toolbar.u();
        return true;
    }

    @Override // p011i.y
    public final boolean k(E e2) {
        return false;
    }
}
