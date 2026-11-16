package p022n0;

import H0.j;
import H0.n;
import K.J;
import P.e;
import android.view.View;
import android.view.ViewParent;
import com.google.android.material.behavior.SwipeDismissBehavior;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class a extends e {
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f2897h = -1;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final /* synthetic */ SwipeDismissBehavior f2898i;

    public a(SwipeDismissBehavior swipeDismissBehavior) {
        this.f2898i = swipeDismissBehavior;
    }

    @Override // P.e
    public final void J(View view, int i2) {
        this.f2897h = i2;
        this.g = view.getLeft();
        ViewParent parent = view.getParent();
        if (parent != null) {
            SwipeDismissBehavior swipeDismissBehavior = this.f2898i;
            swipeDismissBehavior.f1650d = true;
            parent.requestDisallowInterceptTouchEvent(true);
            swipeDismissBehavior.f1650d = false;
        }
    }

    @Override // P.e
    public final void K(int i2) {
        H0.e eVar = this.f2898i.b;
        if (eVar != null) {
            j jVar = eVar.f219a;
            if (i2 == 0) {
                n.j().r(jVar.f253s);
            } else if (i2 == 1 || i2 == 2) {
                n.j().p(jVar.f253s);
            }
        }
    }

    @Override // P.e
    public final void L(View view, int i2, int i3) {
        float width = view.getWidth();
        SwipeDismissBehavior swipeDismissBehavior = this.f2898i;
        float f = width * swipeDismissBehavior.f;
        float width2 = view.getWidth() * swipeDismissBehavior.g;
        float fAbs = Math.abs(i2 - this.g);
        if (fAbs <= f) {
            view.setAlpha(1.0f);
        } else if (fAbs >= width2) {
            view.setAlpha(0.0f);
        } else {
            view.setAlpha(Math.min(Math.max(0.0f, 1.0f - ((fAbs - f) / (width2 - f))), 1.0f));
        }
    }

    /* JADX WARN: Code duplicated, block: B:27:0x0055  */
    /* JADX WARN: Code duplicated, block: B:29:0x0059  */
    /* JADX WARN: Code duplicated, block: B:32:0x0062  */
    /* JADX WARN: Code duplicated, block: B:33:0x0064  */
    /* JADX WARN: Code duplicated, block: B:34:0x0069  */
    @Override // P.e
    public final void M(View view, float f, float f2) {
        int i2;
        int left;
        int i3;
        H0.e eVar;
        this.f2897h = -1;
        int width = view.getWidth();
        boolean z2 = true;
        SwipeDismissBehavior swipeDismissBehavior = this.f2898i;
        if (f != 0.0f) {
            WeakHashMap weakHashMap = J.f401a;
            boolean z3 = view.getLayoutDirection() == 1;
            int i4 = swipeDismissBehavior.f1651e;
            if (i4 != 2 && (i4 != 0 ? i4 != 1 || (!z3 ? f < 0.0f : f > 0.0f) : !z3 ? f > 0.0f : f < 0.0f)) {
                i2 = this.g;
                z2 = false;
            } else if (f >= 0.0f) {
                left = view.getLeft();
                i3 = this.g;
                if (left < i3) {
                    i2 = this.g - width;
                } else {
                    i2 = i3 + width;
                }
            } else {
                i2 = this.g - width;
            }
        } else {
            int left2 = view.getLeft() - this.g;
            float width2 = view.getWidth();
            swipeDismissBehavior.getClass();
            if (Math.abs(left2) < Math.round(width2 * 0.5f)) {
                i2 = this.g;
                z2 = false;
            } else if (f >= 0.0f) {
                left = view.getLeft();
                i3 = this.g;
                if (left < i3) {
                    i2 = this.g - width;
                } else {
                    i2 = i3 + width;
                }
            } else {
                i2 = this.g - width;
            }
        }
        if (swipeDismissBehavior.f1648a.o(i2, view.getTop())) {
            b bVar = new b(swipeDismissBehavior, view, z2);
            WeakHashMap weakHashMap2 = J.f401a;
            view.postOnAnimation(bVar);
        } else {
            if (!z2 || (eVar = swipeDismissBehavior.b) == null) {
                return;
            }
            eVar.a(view);
        }
    }

    @Override // P.e
    public final boolean Y(View view, int i2) {
        int i3 = this.f2897h;
        return (i3 == -1 || i3 == i2) && this.f2898i.r(view);
    }

    @Override // P.e
    public final int g(View view, int i2) {
        int width;
        int width2;
        int width3;
        WeakHashMap weakHashMap = J.f401a;
        boolean z2 = view.getLayoutDirection() == 1;
        int i3 = this.f2898i.f1651e;
        if (i3 == 0) {
            if (z2) {
                width = this.g - view.getWidth();
                width2 = this.g;
            } else {
                width = this.g;
                width3 = view.getWidth();
                width2 = width3 + width;
            }
        } else if (i3 != 1) {
            width = this.g - view.getWidth();
            width2 = view.getWidth() + this.g;
        } else if (z2) {
            width = this.g;
            width3 = view.getWidth();
            width2 = width3 + width;
        } else {
            width = this.g - view.getWidth();
            width2 = this.g;
        }
        return Math.min(Math.max(width, i2), width2);
    }

    @Override // P.e
    public final int h(View view, int i2) {
        return view.getTop();
    }

    @Override // P.e
    public final int x(View view) {
        return view.getWidth();
    }
}
