package p005d0;

import android.animation.ObjectAnimator;
import android.view.View;
import android.view.ViewGroup;
import com.fortid.cryptowallet.R;
import java.util.HashMap;

/* JADX INFO: loaded from: classes.dex */
public final class h extends m {

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public static final String[] f2032B = {"android:visibility:visibility", "android:visibility:parent"};

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final int f2033A;

    public h(int i2) {
        this();
        this.f2033A = i2;
    }

    public static void I(u uVar) {
        int visibility = uVar.b.getVisibility();
        HashMap map = uVar.f2071a;
        map.put("android:visibility:visibility", Integer.valueOf(visibility));
        View view = uVar.b;
        map.put("android:visibility:parent", view.getParent());
        int[] iArr = new int[2];
        view.getLocationOnScreen(iArr);
        map.put("android:visibility:screenLocation", iArr);
    }

    public static float K(u uVar, float f) {
        Float f2;
        return (uVar == null || (f2 = (Float) uVar.f2071a.get("android:fade:transitionAlpha")) == null) ? f : f2.floatValue();
    }

    /* JADX WARN: Code duplicated, block: B:12:0x0052  */
    /* JADX WARN: Code duplicated, block: B:7:0x002f  */
    public static G L(u uVar, u uVar2) {
        G g = new G();
        g.f2011a = false;
        g.b = false;
        if (uVar != null) {
            HashMap map = uVar.f2071a;
            if (map.containsKey("android:visibility:visibility")) {
                g.f2012c = ((Integer) map.get("android:visibility:visibility")).intValue();
                g.f2014e = (ViewGroup) map.get("android:visibility:parent");
            } else {
                g.f2012c = -1;
                g.f2014e = null;
            }
        } else {
            g.f2012c = -1;
            g.f2014e = null;
        }
        if (uVar2 != null) {
            HashMap map2 = uVar2.f2071a;
            if (map2.containsKey("android:visibility:visibility")) {
                g.f2013d = ((Integer) map2.get("android:visibility:visibility")).intValue();
                g.f = (ViewGroup) map2.get("android:visibility:parent");
            } else {
                g.f2013d = -1;
                g.f = null;
            }
        } else {
            g.f2013d = -1;
            g.f = null;
        }
        if (uVar != null && uVar2 != null) {
            int i2 = g.f2012c;
            int i3 = g.f2013d;
            if (i2 == i3 && g.f2014e == g.f) {
                return g;
            }
            if (i2 != i3) {
                if (i2 == 0) {
                    g.b = false;
                    g.f2011a = true;
                } else if (i3 == 0) {
                    g.b = true;
                    g.f2011a = true;
                }
            } else if (g.f == null) {
                g.b = false;
                g.f2011a = true;
            } else if (g.f2014e == null) {
                g.b = true;
                g.f2011a = true;
            }
        } else if (uVar == null && g.f2013d == 0) {
            g.b = true;
            g.f2011a = true;
        } else if (uVar2 == null && g.f2012c == 0) {
            g.b = false;
            g.f2011a = true;
        }
        return g;
    }

    public final ObjectAnimator J(View view, float f, float f2) {
        if (f == f2) {
            return null;
        }
        w.f2073a.U(view, f);
        ObjectAnimator objectAnimatorOfFloat = ObjectAnimator.ofFloat(view, w.b, f2);
        C0096g c0096g = new C0096g(view);
        objectAnimatorOfFloat.addListener(c0096g);
        o().a(c0096g);
        return objectAnimatorOfFloat;
    }

    @Override // p005d0.m
    public final void d(u uVar) {
        I(uVar);
    }

    @Override // p005d0.m
    public final void g(u uVar) {
        I(uVar);
        View view = uVar.b;
        Float fValueOf = (Float) view.getTag(R.id.transition_pause_alpha);
        if (fValueOf == null) {
            fValueOf = view.getVisibility() == 0 ? Float.valueOf(w.f2073a.w(view)) : Float.valueOf(0.0f);
        }
        uVar.f2071a.put("android:fade:transitionAlpha", fValueOf);
    }

    /* JADX WARN: Code duplicated, block: B:49:0x009c  */
    /* JADX WARN: Code duplicated, block: B:51:0x00a2  */
    /* JADX WARN: Code duplicated, block: B:52:0x00a8  */
    /* JADX WARN: Code duplicated, block: B:54:0x00b0  */
    /* JADX WARN: Code duplicated, block: B:56:0x00c6  */
    /* JADX WARN: Code duplicated, block: B:58:0x0122  */
    /* JADX WARN: Code duplicated, block: B:61:0x012b  */
    /* JADX WARN: Code duplicated, block: B:63:0x012f A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:64:0x0131  */
    /* JADX WARN: Code duplicated, block: B:65:0x0138  */
    /* JADX WARN: Code duplicated, block: B:66:0x0156  */
    /* JADX WARN: Code duplicated, block: B:69:0x016e A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:74:0x01c2  */
    /* JADX WARN: Code duplicated, block: B:76:0x01c5  */
    /* JADX WARN: Code duplicated, block: B:78:0x01d1  */
    /* JADX WARN: Code duplicated, block: B:81:0x01ed  */
    /* JADX WARN: Code duplicated, block: B:83:0x01fb  */
    /* JADX WARN: Code duplicated, block: B:86:0x0202  */
    /* JADX WARN: Code restructure failed: missing block: B:19:0x0047, code lost:
    
        if (L(n(r3, false), r(r3, false)).f2011a != false) goto L20;
     */
    @Override // p005d0.m
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final android.animation.Animator k(android.widget.FrameLayout r21, p005d0.u r22, p005d0.u r23) {
        /*
            Method dump skipped, instruction units count: 710
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: p005d0.h.k(android.widget.FrameLayout, d0.u, d0.u):android.animation.Animator");
    }

    @Override // p005d0.m
    public final String[] q() {
        return f2032B;
    }

    @Override // p005d0.m
    public final boolean s(u uVar, u uVar2) {
        if (uVar == null && uVar2 == null) {
            return false;
        }
        if (uVar != null && uVar2 != null && uVar2.f2071a.containsKey("android:visibility:visibility") != uVar.f2071a.containsKey("android:visibility:visibility")) {
            return false;
        }
        G gL = L(uVar, uVar2);
        if (gL.f2011a) {
            return gL.f2012c == 0 || gL.f2013d == 0;
        }
        return false;
    }

    public h() {
        this.f2033A = 3;
    }
}
