package G0;

import android.view.View;
import android.view.ViewGroup;
import com.google.android.material.bottomsheet.BottomSheetBehavior;
import com.google.android.material.sidesheet.SideSheetBehavior;
import java.lang.ref.WeakReference;
import java.util.Iterator;
import java.util.LinkedHashSet;

/* JADX INFO: loaded from: classes.dex */
public final class c extends P.e {
    public final /* synthetic */ int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ p039x.a f178h;

    public /* synthetic */ c(p039x.a aVar, int i2) {
        this.g = i2;
        this.f178h = aVar;
    }

    @Override // P.e
    public final void K(int i2) {
        switch (this.g) {
            case 0:
                if (i2 == 1) {
                    SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                    if (sideSheetBehavior.g) {
                        sideSheetBehavior.r(1);
                    }
                }
                break;
            default:
                if (i2 == 1) {
                    BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) this.f178h;
                    if (bottomSheetBehavior.f1662K) {
                        bottomSheetBehavior.C(1);
                    }
                }
                break;
        }
    }

    @Override // P.e
    public final void L(View view, int i2, int i3) {
        ViewGroup.MarginLayoutParams marginLayoutParams;
        switch (this.g) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                WeakReference weakReference = sideSheetBehavior.f1858q;
                View view2 = weakReference != null ? (View) weakReference.get() : null;
                if (view2 != null && (marginLayoutParams = (ViewGroup.MarginLayoutParams) view2.getLayoutParams()) != null) {
                    sideSheetBehavior.f1845a.y0(marginLayoutParams, view.getLeft(), view.getRight());
                    view2.setLayoutParams(marginLayoutParams);
                }
                LinkedHashSet linkedHashSet = sideSheetBehavior.f1862u;
                if (linkedHashSet.isEmpty()) {
                    return;
                }
                sideSheetBehavior.f1845a.h(i2);
                Iterator it = linkedHashSet.iterator();
                if (it.hasNext()) {
                    it.next().getClass();
                    throw new ClassCastException();
                }
                return;
            default:
                ((BottomSheetBehavior) this.f178h).u(i3);
                return;
        }
    }

    /* JADX WARN: Code duplicated, block: B:22:0x0053  */
    /* JADX WARN: Code duplicated, block: B:36:0x008c  */
    /* JADX WARN: Code duplicated, block: B:65:0x0117  */
    /* JADX WARN: Code duplicated, block: B:8:0x0014  */
    @Override // P.e
    public final void M(View view, float f, float f2) {
        switch (this.g) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                int i2 = 3;
                if (!sideSheetBehavior.f1845a.W(f)) {
                    if (sideSheetBehavior.f1845a.x0(view, f)) {
                        if (sideSheetBehavior.f1845a.a0(f, f2) || sideSheetBehavior.f1845a.Z(view)) {
                            i2 = 5;
                        }
                    } else if (f == 0.0f || Math.abs(f) <= Math.abs(f2)) {
                        int left = view.getLeft();
                        if (Math.abs(left - sideSheetBehavior.f1845a.J()) >= Math.abs(left - sideSheetBehavior.f1845a.K())) {
                            i2 = 5;
                        }
                    } else {
                        i2 = 5;
                    }
                }
                sideSheetBehavior.t(view, i2, true);
                break;
            default:
                int i3 = 6;
                BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) this.f178h;
                if (f2 < 0.0f) {
                    if (bottomSheetBehavior.b) {
                        i3 = 3;
                    } else {
                        int top = view.getTop();
                        System.currentTimeMillis();
                        bottomSheetBehavior.getClass();
                        if (top <= bottomSheetBehavior.f1657E) {
                            i3 = 3;
                        }
                    }
                } else if (bottomSheetBehavior.f1660I && bottomSheetBehavior.D(view, f2)) {
                    if (Math.abs(f) >= Math.abs(f2) || f2 <= bottomSheetBehavior.f1683d) {
                        if (view.getTop() > (bottomSheetBehavior.x() + bottomSheetBehavior.f1671T) / 2) {
                            i3 = 5;
                        } else if (bottomSheetBehavior.b || Math.abs(view.getTop() - bottomSheetBehavior.x()) < Math.abs(view.getTop() - bottomSheetBehavior.f1657E)) {
                            i3 = 3;
                        }
                    } else {
                        i3 = 5;
                    }
                } else if (f2 == 0.0f || Math.abs(f) > Math.abs(f2)) {
                    int top2 = view.getTop();
                    if (!bottomSheetBehavior.b) {
                        int i4 = bottomSheetBehavior.f1657E;
                        if (top2 < i4) {
                            if (top2 < Math.abs(top2 - bottomSheetBehavior.f1658G)) {
                                i3 = 3;
                            } else {
                                bottomSheetBehavior.getClass();
                            }
                        } else if (Math.abs(top2 - i4) < Math.abs(top2 - bottomSheetBehavior.f1658G)) {
                            bottomSheetBehavior.getClass();
                        } else {
                            i3 = 4;
                        }
                    } else if (Math.abs(top2 - bottomSheetBehavior.f1656D) < Math.abs(top2 - bottomSheetBehavior.f1658G)) {
                        i3 = 3;
                    } else {
                        i3 = 4;
                    }
                } else if (bottomSheetBehavior.b) {
                    i3 = 4;
                } else {
                    int top3 = view.getTop();
                    if (Math.abs(top3 - bottomSheetBehavior.f1657E) < Math.abs(top3 - bottomSheetBehavior.f1658G)) {
                        bottomSheetBehavior.getClass();
                    } else {
                        i3 = 4;
                    }
                }
                bottomSheetBehavior.getClass();
                bottomSheetBehavior.E(view, i3, true);
                break;
        }
    }

    @Override // P.e
    public final boolean Y(View view, int i2) {
        WeakReference weakReference;
        switch (this.g) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                return (sideSheetBehavior.f1849h == 1 || (weakReference = sideSheetBehavior.f1857p) == null || weakReference.get() != view) ? false : true;
            default:
                BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) this.f178h;
                int i3 = bottomSheetBehavior.f1663L;
                if (i3 == 1 || bottomSheetBehavior.f1679a0) {
                    return false;
                }
                if (i3 == 3 && bottomSheetBehavior.f1676Y == i2) {
                    WeakReference weakReference2 = bottomSheetBehavior.f1673V;
                    View view2 = weakReference2 != null ? (View) weakReference2.get() : null;
                    if (view2 != null && view2.canScrollVertically(-1)) {
                        return false;
                    }
                }
                System.currentTimeMillis();
                WeakReference weakReference3 = bottomSheetBehavior.f1672U;
                return weakReference3 != null && weakReference3.get() == view;
        }
    }

    @Override // P.e
    public final int g(View view, int i2) {
        switch (this.g) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                return A.a.m(i2, sideSheetBehavior.f1845a.N(), sideSheetBehavior.f1845a.M());
            default:
                return view.getLeft();
        }
    }

    @Override // P.e
    public final int h(View view, int i2) {
        switch (this.g) {
            case 0:
                return view.getTop();
            default:
                return A.a.m(i2, ((BottomSheetBehavior) this.f178h).x(), y());
        }
    }

    @Override // P.e
    public int x(View view) {
        switch (this.g) {
            case 0:
                SideSheetBehavior sideSheetBehavior = (SideSheetBehavior) this.f178h;
                return sideSheetBehavior.f1853l + sideSheetBehavior.f1856o;
            default:
                return super.x(view);
        }
    }

    @Override // P.e
    public int y() {
        switch (this.g) {
            case 1:
                BottomSheetBehavior bottomSheetBehavior = (BottomSheetBehavior) this.f178h;
                return bottomSheetBehavior.f1660I ? bottomSheetBehavior.f1671T : bottomSheetBehavior.f1658G;
            default:
                return super.y();
        }
    }
}
