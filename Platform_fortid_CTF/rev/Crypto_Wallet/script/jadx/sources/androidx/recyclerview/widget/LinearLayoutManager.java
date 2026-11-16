package androidx.recyclerview.widget;

import P.e;
import X.d;
import Z.AbstractC0058z;
import Z.C0048o;
import Z.C0052t;
import Z.C0053u;
import Z.C0054v;
import Z.C0055w;
import Z.C0056x;
import Z.K;
import Z.L;
import Z.M;
import Z.S;
import Z.W;
import Z.X;
import Z.a0;
import android.content.Context;
import android.graphics.PointF;
import android.graphics.Rect;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityEvent;
import java.util.ArrayList;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public class LinearLayoutManager extends L implements W {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final C0052t f1500A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final C0053u f1501B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public final int f1502C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public final int[] f1503D;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f1504p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public C0054v f1505q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public AbstractC0058z f1506r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f1507s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final boolean f1508t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f1509u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f1510v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final boolean f1511w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public int f1512x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public int f1513y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public C0055w f1514z;

    public LinearLayoutManager(int i2) {
        this.f1504p = 1;
        this.f1508t = false;
        this.f1509u = false;
        this.f1510v = false;
        this.f1511w = true;
        this.f1512x = -1;
        this.f1513y = Integer.MIN_VALUE;
        this.f1514z = null;
        this.f1500A = new C0052t();
        this.f1501B = new C0053u();
        this.f1502C = 2;
        this.f1503D = new int[2];
        Z0(i2);
        c(null);
        if (this.f1508t) {
            this.f1508t = false;
            l0();
        }
    }

    public void A0(X x2, int[] iArr) {
        int i2;
        int iL = x2.f688a != -1 ? this.f1506r.l() : 0;
        if (this.f1505q.f == -1) {
            i2 = 0;
        } else {
            i2 = iL;
            iL = 0;
        }
        iArr[0] = iL;
        iArr[1] = i2;
    }

    public void B0(X x2, C0054v c0054v, C0048o c0048o) {
        int i2 = c0054v.f850d;
        if (i2 < 0 || i2 >= x2.b()) {
            return;
        }
        c0048o.a(i2, Math.max(0, c0054v.g));
    }

    public final int C0(X x2) {
        if (v() == 0) {
            return 0;
        }
        G0();
        AbstractC0058z abstractC0058z = this.f1506r;
        boolean z2 = !this.f1511w;
        return e.k(x2, abstractC0058z, J0(z2), I0(z2), this, this.f1511w);
    }

    public final int D0(X x2) {
        if (v() == 0) {
            return 0;
        }
        G0();
        AbstractC0058z abstractC0058z = this.f1506r;
        boolean z2 = !this.f1511w;
        return e.l(x2, abstractC0058z, J0(z2), I0(z2), this, this.f1511w, this.f1509u);
    }

    public final int E0(X x2) {
        if (v() == 0) {
            return 0;
        }
        G0();
        AbstractC0058z abstractC0058z = this.f1506r;
        boolean z2 = !this.f1511w;
        return e.m(x2, abstractC0058z, J0(z2), I0(z2), this, this.f1511w);
    }

    public final int F0(int i2) {
        if (i2 == 1) {
            return (this.f1504p != 1 && S0()) ? 1 : -1;
        }
        if (i2 == 2) {
            return (this.f1504p != 1 && S0()) ? -1 : 1;
        }
        if (i2 == 17) {
            return this.f1504p == 0 ? -1 : Integer.MIN_VALUE;
        }
        if (i2 == 33) {
            return this.f1504p == 1 ? -1 : Integer.MIN_VALUE;
        }
        if (i2 != 66) {
            return (i2 == 130 && this.f1504p == 1) ? 1 : Integer.MIN_VALUE;
        }
        return this.f1504p == 0 ? 1 : Integer.MIN_VALUE;
    }

    public final void G0() {
        if (this.f1505q == null) {
            C0054v c0054v = new C0054v();
            c0054v.f848a = true;
            c0054v.f852h = 0;
            c0054v.f853i = 0;
            c0054v.f855k = null;
            this.f1505q = c0054v;
        }
    }

    public final int H0(S s2, C0054v c0054v, X x2, boolean z2) {
        int i2;
        int i3 = c0054v.f849c;
        int i4 = c0054v.g;
        if (i4 != Integer.MIN_VALUE) {
            if (i3 < 0) {
                c0054v.g = i4 + i3;
            }
            V0(s2, c0054v);
        }
        int i5 = c0054v.f849c + c0054v.f852h;
        while (true) {
            if ((!c0054v.f856l && i5 <= 0) || (i2 = c0054v.f850d) < 0 || i2 >= x2.b()) {
                break;
            }
            C0053u c0053u = this.f1501B;
            c0053u.f845a = 0;
            c0053u.b = false;
            c0053u.f846c = false;
            c0053u.f847d = false;
            T0(s2, x2, c0054v, c0053u);
            if (!c0053u.b) {
                int i6 = c0054v.b;
                int i7 = c0053u.f845a;
                c0054v.b = (c0054v.f * i7) + i6;
                if (!c0053u.f846c || c0054v.f855k != null || !x2.g) {
                    c0054v.f849c -= i7;
                    i5 -= i7;
                }
                int i8 = c0054v.g;
                if (i8 != Integer.MIN_VALUE) {
                    int i9 = i8 + i7;
                    c0054v.g = i9;
                    int i10 = c0054v.f849c;
                    if (i10 < 0) {
                        c0054v.g = i9 + i10;
                    }
                    V0(s2, c0054v);
                }
                if (z2 && c0053u.f847d) {
                    break;
                }
            } else {
                break;
            }
        }
        return i3 - c0054v.f849c;
    }

    public final View I0(boolean z2) {
        return this.f1509u ? M0(0, v(), z2) : M0(v() - 1, -1, z2);
    }

    public final View J0(boolean z2) {
        return this.f1509u ? M0(v() - 1, -1, z2) : M0(0, v(), z2);
    }

    public final int K0() {
        View viewM0 = M0(v() - 1, -1, false);
        if (viewM0 == null) {
            return -1;
        }
        return L.H(viewM0);
    }

    @Override // Z.L
    public final boolean L() {
        return true;
    }

    public final View L0(int i2, int i3) {
        int i4;
        int i5;
        G0();
        if (i3 <= i2 && i3 >= i2) {
            return u(i2);
        }
        if (this.f1506r.e(u(i2)) < this.f1506r.k()) {
            i4 = 16644;
            i5 = 16388;
        } else {
            i4 = 4161;
            i5 = 4097;
        }
        return this.f1504p == 0 ? this.f660c.x(i2, i3, i4, i5) : this.f661d.x(i2, i3, i4, i5);
    }

    public final View M0(int i2, int i3, boolean z2) {
        G0();
        int i4 = z2 ? 24579 : 320;
        return this.f1504p == 0 ? this.f660c.x(i2, i3, i4, 320) : this.f661d.x(i2, i3, i4, 320);
    }

    public View N0(S s2, X x2, int i2, int i3, int i4) {
        G0();
        int iK = this.f1506r.k();
        int iG = this.f1506r.g();
        int i5 = i3 > i2 ? 1 : -1;
        View view = null;
        View view2 = null;
        while (i2 != i3) {
            View viewU = u(i2);
            int iH = L.H(viewU);
            if (iH >= 0 && iH < i4) {
                if (((M) viewU.getLayoutParams()).f671a.i()) {
                    if (view2 == null) {
                        view2 = viewU;
                    }
                } else {
                    if (this.f1506r.e(viewU) < iG && this.f1506r.b(viewU) >= iK) {
                        return viewU;
                    }
                    if (view == null) {
                        view = viewU;
                    }
                }
            }
            i2 += i5;
        }
        return view != null ? view : view2;
    }

    public final int O0(int i2, S s2, X x2, boolean z2) {
        int iG;
        int iG2 = this.f1506r.g() - i2;
        if (iG2 <= 0) {
            return 0;
        }
        int i3 = -Y0(-iG2, s2, x2);
        int i4 = i2 + i3;
        if (!z2 || (iG = this.f1506r.g() - i4) <= 0) {
            return i3;
        }
        this.f1506r.p(iG);
        return iG + i3;
    }

    public final int P0(int i2, S s2, X x2, boolean z2) {
        int iK;
        int iK2 = i2 - this.f1506r.k();
        if (iK2 <= 0) {
            return 0;
        }
        int i3 = -Y0(iK2, s2, x2);
        int i4 = i2 + i3;
        if (!z2 || (iK = i4 - this.f1506r.k()) <= 0) {
            return i3;
        }
        this.f1506r.p(-iK);
        return i3 - iK;
    }

    public final View Q0() {
        return u(this.f1509u ? 0 : v() - 1);
    }

    @Override // Z.L
    public final void R(RecyclerView recyclerView) {
    }

    public final View R0() {
        return u(this.f1509u ? v() - 1 : 0);
    }

    @Override // Z.L
    public View S(View view, int i2, S s2, X x2) {
        int iF0;
        View viewL0;
        X0();
        if (v() == 0 || (iF0 = F0(i2)) == Integer.MIN_VALUE) {
            return null;
        }
        G0();
        b1(iF0, (int) (this.f1506r.l() * 0.33333334f), false, x2);
        C0054v c0054v = this.f1505q;
        c0054v.g = Integer.MIN_VALUE;
        c0054v.f848a = false;
        H0(s2, c0054v, x2, true);
        if (iF0 == -1) {
            viewL0 = this.f1509u ? L0(v() - 1, -1) : L0(0, v());
        } else {
            viewL0 = this.f1509u ? L0(0, v()) : L0(v() - 1, -1);
        }
        View viewR0 = iF0 == -1 ? R0() : Q0();
        if (!viewR0.hasFocusable()) {
            return viewL0;
        }
        if (viewL0 == null) {
            return null;
        }
        return viewR0;
    }

    public final boolean S0() {
        return C() == 1;
    }

    @Override // Z.L
    public final void T(AccessibilityEvent accessibilityEvent) {
        super.T(accessibilityEvent);
        if (v() > 0) {
            View viewM0 = M0(0, v(), false);
            accessibilityEvent.setFromIndex(viewM0 == null ? -1 : L.H(viewM0));
            accessibilityEvent.setToIndex(K0());
        }
    }

    public void T0(S s2, X x2, C0054v c0054v, C0053u c0053u) {
        int iE;
        int i2;
        int i3;
        int iD;
        View viewB = c0054v.b(s2);
        if (viewB == null) {
            c0053u.b = true;
            return;
        }
        M m2 = (M) viewB.getLayoutParams();
        if (c0054v.f855k == null) {
            if (this.f1509u == (c0054v.f == -1)) {
                b(viewB, -1, false);
            } else {
                b(viewB, 0, false);
            }
        } else {
            if (this.f1509u == (c0054v.f == -1)) {
                b(viewB, -1, true);
            } else {
                b(viewB, 0, true);
            }
        }
        M m3 = (M) viewB.getLayoutParams();
        Rect rectJ = this.b.J(viewB);
        int i4 = rectJ.left + rectJ.right;
        int i5 = rectJ.top + rectJ.bottom;
        int iW = L.w(d(), this.f669n, this.f667l, F() + E() + ((ViewGroup.MarginLayoutParams) m3).leftMargin + ((ViewGroup.MarginLayoutParams) m3).rightMargin + i4, ((ViewGroup.MarginLayoutParams) m3).width);
        int iW2 = L.w(e(), this.f670o, this.f668m, D() + G() + ((ViewGroup.MarginLayoutParams) m3).topMargin + ((ViewGroup.MarginLayoutParams) m3).bottomMargin + i5, ((ViewGroup.MarginLayoutParams) m3).height);
        if (u0(viewB, iW, iW2, m3)) {
            viewB.measure(iW, iW2);
        }
        c0053u.f845a = this.f1506r.c(viewB);
        if (this.f1504p == 1) {
            if (S0()) {
                iD = this.f669n - F();
                iE = iD - this.f1506r.d(viewB);
            } else {
                iE = E();
                iD = this.f1506r.d(viewB) + iE;
            }
            if (c0054v.f == -1) {
                i2 = c0054v.b;
                i3 = i2 - c0053u.f845a;
            } else {
                i3 = c0054v.b;
                i2 = c0053u.f845a + i3;
            }
        } else {
            int iG = G();
            int iD2 = this.f1506r.d(viewB) + iG;
            if (c0054v.f == -1) {
                int i6 = c0054v.b;
                int i7 = i6 - c0053u.f845a;
                iD = i6;
                i2 = iD2;
                iE = i7;
                i3 = iG;
            } else {
                int i8 = c0054v.b;
                int i9 = c0053u.f845a + i8;
                iE = i8;
                i2 = iD2;
                i3 = iG;
                iD = i9;
            }
        }
        L.N(viewB, iE, i3, iD, i2);
        if (m2.f671a.i() || m2.f671a.l()) {
            c0053u.f846c = true;
        }
        c0053u.f847d = viewB.hasFocusable();
    }

    public void U0(S s2, X x2, C0052t c0052t, int i2) {
    }

    public final void V0(S s2, C0054v c0054v) {
        if (!c0054v.f848a || c0054v.f856l) {
            return;
        }
        int i2 = c0054v.g;
        int i3 = c0054v.f853i;
        if (c0054v.f == -1) {
            int iV = v();
            if (i2 < 0) {
                return;
            }
            int iF = (this.f1506r.f() - i2) + i3;
            if (this.f1509u) {
                for (int i4 = 0; i4 < iV; i4++) {
                    View viewU = u(i4);
                    if (this.f1506r.e(viewU) < iF || this.f1506r.o(viewU) < iF) {
                        W0(s2, 0, i4);
                        return;
                    }
                }
                return;
            }
            int i5 = iV - 1;
            for (int i6 = i5; i6 >= 0; i6--) {
                View viewU2 = u(i6);
                if (this.f1506r.e(viewU2) < iF || this.f1506r.o(viewU2) < iF) {
                    W0(s2, i5, i6);
                    return;
                }
            }
            return;
        }
        if (i2 < 0) {
            return;
        }
        int i7 = i2 - i3;
        int iV2 = v();
        if (!this.f1509u) {
            for (int i8 = 0; i8 < iV2; i8++) {
                View viewU3 = u(i8);
                if (this.f1506r.b(viewU3) > i7 || this.f1506r.n(viewU3) > i7) {
                    W0(s2, 0, i8);
                    return;
                }
            }
            return;
        }
        int i9 = iV2 - 1;
        for (int i10 = i9; i10 >= 0; i10--) {
            View viewU4 = u(i10);
            if (this.f1506r.b(viewU4) > i7 || this.f1506r.n(viewU4) > i7) {
                W0(s2, i9, i10);
                return;
            }
        }
    }

    public final void W0(S s2, int i2, int i3) {
        if (i2 == i3) {
            return;
        }
        if (i3 <= i2) {
            while (i2 > i3) {
                View viewU = u(i2);
                j0(i2);
                s2.f(viewU);
                i2--;
            }
            return;
        }
        for (int i4 = i3 - 1; i4 >= i2; i4--) {
            View viewU2 = u(i4);
            j0(i4);
            s2.f(viewU2);
        }
    }

    public final void X0() {
        if (this.f1504p == 1 || !S0()) {
            this.f1509u = this.f1508t;
        } else {
            this.f1509u = !this.f1508t;
        }
    }

    public final int Y0(int i2, S s2, X x2) {
        if (v() == 0 || i2 == 0) {
            return 0;
        }
        G0();
        this.f1505q.f848a = true;
        int i3 = i2 > 0 ? 1 : -1;
        int iAbs = Math.abs(i2);
        b1(i3, iAbs, true, x2);
        C0054v c0054v = this.f1505q;
        int iH0 = H0(s2, c0054v, x2, false) + c0054v.g;
        if (iH0 < 0) {
            return 0;
        }
        if (iAbs > iH0) {
            i2 = i3 * iH0;
        }
        this.f1506r.p(-i2);
        this.f1505q.f854j = i2;
        return i2;
    }

    public final void Z0(int i2) {
        if (i2 != 0 && i2 != 1) {
            throw new IllegalArgumentException(d.d("invalid orientation:", i2));
        }
        c(null);
        if (i2 != this.f1504p || this.f1506r == null) {
            AbstractC0058z abstractC0058zA = AbstractC0058z.a(this, i2);
            this.f1506r = abstractC0058zA;
            this.f1500A.f841a = abstractC0058zA;
            this.f1504p = i2;
            l0();
        }
    }

    @Override // Z.W
    public final PointF a(int i2) {
        if (v() == 0) {
            return null;
        }
        int i3 = (i2 < L.H(u(0))) != this.f1509u ? -1 : 1;
        return this.f1504p == 0 ? new PointF(i3, 0.0f) : new PointF(0.0f, i3);
    }

    public void a1(boolean z2) {
        c(null);
        if (this.f1510v == z2) {
            return;
        }
        this.f1510v = z2;
        l0();
    }

    /* JADX WARN: Code duplicated, block: B:100:0x01a7  */
    /* JADX WARN: Code duplicated, block: B:107:0x01d2  */
    /* JADX WARN: Code duplicated, block: B:110:0x01da  */
    /* JADX WARN: Code duplicated, block: B:112:0x01de  */
    /* JADX WARN: Code duplicated, block: B:114:0x01e2  */
    /* JADX WARN: Code duplicated, block: B:115:0x01f6  */
    /* JADX WARN: Code duplicated, block: B:116:0x020c  */
    /* JADX WARN: Code duplicated, block: B:118:0x0210  */
    /* JADX WARN: Code duplicated, block: B:119:0x0226  */
    /* JADX WARN: Code duplicated, block: B:121:0x023b  */
    /* JADX WARN: Code duplicated, block: B:123:0x0246  */
    /* JADX WARN: Code duplicated, block: B:131:0x026c  */
    /* JADX WARN: Code duplicated, block: B:132:0x0273  */
    /* JADX WARN: Code duplicated, block: B:134:0x027c  */
    /* JADX WARN: Code duplicated, block: B:136:0x0283  */
    /* JADX WARN: Code duplicated, block: B:137:0x0289  */
    /* JADX WARN: Code duplicated, block: B:91:0x018c  */
    /* JADX WARN: Code duplicated, block: B:93:0x0190  */
    @Override // Z.L
    public void b0(S s2, X x2) {
        View focusedChild;
        int iB;
        RecyclerView recyclerView;
        View focusedChild2;
        View viewN0;
        int iK;
        M m2;
        int i2;
        int i3;
        int i4;
        List list;
        int i5;
        int i6;
        int iO0;
        int i7;
        View viewQ;
        int iE;
        int iG;
        int i8;
        int i9 = -1;
        if (!(this.f1514z == null && this.f1512x == -1) && x2.b() == 0) {
            g0(s2);
            return;
        }
        C0055w c0055w = this.f1514z;
        if (c0055w != null && (i8 = c0055w.g) >= 0) {
            this.f1512x = i8;
        }
        G0();
        this.f1505q.f848a = false;
        X0();
        RecyclerView recyclerView2 = this.b;
        if (recyclerView2 == null || (focusedChild = recyclerView2.getFocusedChild()) == null || ((ArrayList) this.f659a.f461d).contains(focusedChild)) {
            focusedChild = null;
        }
        C0052t c0052t = this.f1500A;
        if (!c0052t.f844e || this.f1512x != -1 || this.f1514z != null) {
            c0052t.d();
            c0052t.f843d = this.f1509u ^ this.f1510v;
            if (x2.g || (i2 = this.f1512x) == -1) {
                if (v() != 0) {
                    recyclerView = this.b;
                    if (recyclerView != null || (focusedChild2 = recyclerView.getFocusedChild()) == null || ((ArrayList) this.f659a.f461d).contains(focusedChild2)) {
                        focusedChild2 = null;
                    }
                    if (focusedChild2 != null) {
                        m2 = (M) focusedChild2.getLayoutParams();
                        if (m2.f671a.i() && m2.f671a.b() >= 0 && m2.f671a.b() < x2.b()) {
                            c0052t.c(focusedChild2, L.H(focusedChild2));
                        } else if (this.f1507s == this.f1510v) {
                            if (c0052t.f843d) {
                                if (this.f1509u) {
                                    viewN0 = N0(s2, x2, 0, v(), x2.b());
                                } else {
                                    viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                                }
                            } else if (this.f1509u) {
                                viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                            } else {
                                viewN0 = N0(s2, x2, 0, v(), x2.b());
                            }
                            if (viewN0 != null) {
                                c0052t.b(viewN0, L.H(viewN0));
                                if (!x2.g && z0() && (this.f1506r.e(viewN0) >= this.f1506r.g() || this.f1506r.b(viewN0) < this.f1506r.k())) {
                                    if (c0052t.f843d) {
                                        iK = this.f1506r.g();
                                    } else {
                                        iK = this.f1506r.k();
                                    }
                                    c0052t.f842c = iK;
                                }
                            } else {
                                c0052t.a();
                                if (this.f1510v) {
                                    iB = x2.b() - 1;
                                } else {
                                    iB = 0;
                                }
                                c0052t.b = iB;
                            }
                        } else {
                            c0052t.a();
                            if (this.f1510v) {
                                iB = x2.b() - 1;
                            } else {
                                iB = 0;
                            }
                            c0052t.b = iB;
                        }
                    } else if (this.f1507s == this.f1510v) {
                        if (c0052t.f843d) {
                            if (this.f1509u) {
                                viewN0 = N0(s2, x2, 0, v(), x2.b());
                            } else {
                                viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                            }
                        } else if (this.f1509u) {
                            viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                        } else {
                            viewN0 = N0(s2, x2, 0, v(), x2.b());
                        }
                        if (viewN0 != null) {
                            c0052t.b(viewN0, L.H(viewN0));
                            if (!x2.g) {
                                if (c0052t.f843d) {
                                    iK = this.f1506r.g();
                                } else {
                                    iK = this.f1506r.k();
                                }
                                c0052t.f842c = iK;
                            }
                        } else {
                            c0052t.a();
                            if (this.f1510v) {
                                iB = x2.b() - 1;
                            } else {
                                iB = 0;
                            }
                            c0052t.b = iB;
                        }
                    } else {
                        c0052t.a();
                        if (this.f1510v) {
                            iB = x2.b() - 1;
                        } else {
                            iB = 0;
                        }
                        c0052t.b = iB;
                    }
                } else {
                    c0052t.a();
                    if (this.f1510v) {
                        iB = x2.b() - 1;
                    } else {
                        iB = 0;
                    }
                    c0052t.b = iB;
                }
            } else if (i2 < 0 || i2 >= x2.b()) {
                this.f1512x = -1;
                this.f1513y = Integer.MIN_VALUE;
                if (v() != 0) {
                    recyclerView = this.b;
                    if (recyclerView != null) {
                        focusedChild2 = null;
                    } else {
                        focusedChild2 = null;
                    }
                    if (focusedChild2 != null) {
                        m2 = (M) focusedChild2.getLayoutParams();
                        if (m2.f671a.i()) {
                            if (this.f1507s == this.f1510v) {
                                if (c0052t.f843d) {
                                    if (this.f1509u) {
                                        viewN0 = N0(s2, x2, 0, v(), x2.b());
                                    } else {
                                        viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                                    }
                                } else if (this.f1509u) {
                                    viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                                } else {
                                    viewN0 = N0(s2, x2, 0, v(), x2.b());
                                }
                                if (viewN0 != null) {
                                    c0052t.b(viewN0, L.H(viewN0));
                                    if (!x2.g) {
                                        if (c0052t.f843d) {
                                            iK = this.f1506r.g();
                                        } else {
                                            iK = this.f1506r.k();
                                        }
                                        c0052t.f842c = iK;
                                    }
                                } else {
                                    c0052t.a();
                                    if (this.f1510v) {
                                        iB = x2.b() - 1;
                                    } else {
                                        iB = 0;
                                    }
                                    c0052t.b = iB;
                                }
                            } else {
                                c0052t.a();
                                if (this.f1510v) {
                                    iB = x2.b() - 1;
                                } else {
                                    iB = 0;
                                }
                                c0052t.b = iB;
                            }
                        } else if (this.f1507s == this.f1510v) {
                            if (c0052t.f843d) {
                                if (this.f1509u) {
                                    viewN0 = N0(s2, x2, 0, v(), x2.b());
                                } else {
                                    viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                                }
                            } else if (this.f1509u) {
                                viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                            } else {
                                viewN0 = N0(s2, x2, 0, v(), x2.b());
                            }
                            if (viewN0 != null) {
                                c0052t.b(viewN0, L.H(viewN0));
                                if (!x2.g) {
                                    if (c0052t.f843d) {
                                        iK = this.f1506r.g();
                                    } else {
                                        iK = this.f1506r.k();
                                    }
                                    c0052t.f842c = iK;
                                }
                            } else {
                                c0052t.a();
                                if (this.f1510v) {
                                    iB = x2.b() - 1;
                                } else {
                                    iB = 0;
                                }
                                c0052t.b = iB;
                            }
                        } else {
                            c0052t.a();
                            if (this.f1510v) {
                                iB = x2.b() - 1;
                            } else {
                                iB = 0;
                            }
                            c0052t.b = iB;
                        }
                    } else if (this.f1507s == this.f1510v) {
                        if (c0052t.f843d) {
                            if (this.f1509u) {
                                viewN0 = N0(s2, x2, 0, v(), x2.b());
                            } else {
                                viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                            }
                        } else if (this.f1509u) {
                            viewN0 = N0(s2, x2, v() - 1, -1, x2.b());
                        } else {
                            viewN0 = N0(s2, x2, 0, v(), x2.b());
                        }
                        if (viewN0 != null) {
                            c0052t.b(viewN0, L.H(viewN0));
                            if (!x2.g) {
                                if (c0052t.f843d) {
                                    iK = this.f1506r.g();
                                } else {
                                    iK = this.f1506r.k();
                                }
                                c0052t.f842c = iK;
                            }
                        } else {
                            c0052t.a();
                            if (this.f1510v) {
                                iB = x2.b() - 1;
                            } else {
                                iB = 0;
                            }
                            c0052t.b = iB;
                        }
                    } else {
                        c0052t.a();
                        if (this.f1510v) {
                            iB = x2.b() - 1;
                        } else {
                            iB = 0;
                        }
                        c0052t.b = iB;
                    }
                } else {
                    c0052t.a();
                    if (this.f1510v) {
                        iB = x2.b() - 1;
                    } else {
                        iB = 0;
                    }
                    c0052t.b = iB;
                }
            } else {
                int i10 = this.f1512x;
                c0052t.b = i10;
                C0055w c0055w2 = this.f1514z;
                if (c0055w2 != null && c0055w2.g >= 0) {
                    boolean z2 = c0055w2.f858i;
                    c0052t.f843d = z2;
                    if (z2) {
                        c0052t.f842c = this.f1506r.g() - this.f1514z.f857h;
                    } else {
                        c0052t.f842c = this.f1506r.k() + this.f1514z.f857h;
                    }
                } else if (this.f1513y == Integer.MIN_VALUE) {
                    View viewQ2 = q(i10);
                    if (viewQ2 == null) {
                        if (v() > 0) {
                            c0052t.f843d = (this.f1512x < L.H(u(0))) == this.f1509u;
                        }
                        c0052t.a();
                    } else if (this.f1506r.c(viewQ2) > this.f1506r.l()) {
                        c0052t.a();
                    } else if (this.f1506r.e(viewQ2) - this.f1506r.k() < 0) {
                        c0052t.f842c = this.f1506r.k();
                        c0052t.f843d = false;
                    } else if (this.f1506r.g() - this.f1506r.b(viewQ2) < 0) {
                        c0052t.f842c = this.f1506r.g();
                        c0052t.f843d = true;
                    } else {
                        c0052t.f842c = c0052t.f843d ? this.f1506r.m() + this.f1506r.b(viewQ2) : this.f1506r.e(viewQ2);
                    }
                } else {
                    boolean z3 = this.f1509u;
                    c0052t.f843d = z3;
                    if (z3) {
                        c0052t.f842c = this.f1506r.g() - this.f1513y;
                    } else {
                        c0052t.f842c = this.f1506r.k() + this.f1513y;
                    }
                }
            }
            c0052t.f844e = true;
        } else if (focusedChild != null && (this.f1506r.e(focusedChild) >= this.f1506r.g() || this.f1506r.b(focusedChild) <= this.f1506r.k())) {
            c0052t.c(focusedChild, L.H(focusedChild));
        }
        C0054v c0054v = this.f1505q;
        c0054v.f = c0054v.f854j >= 0 ? 1 : -1;
        int[] iArr = this.f1503D;
        iArr[0] = 0;
        iArr[1] = 0;
        A0(x2, iArr);
        int iK2 = this.f1506r.k() + Math.max(0, iArr[0]);
        int iH = this.f1506r.h() + Math.max(0, iArr[1]);
        if (x2.g && (i7 = this.f1512x) != -1 && this.f1513y != Integer.MIN_VALUE && (viewQ = q(i7)) != null) {
            if (this.f1509u) {
                iG = this.f1506r.g() - this.f1506r.b(viewQ);
                iE = this.f1513y;
            } else {
                iE = this.f1506r.e(viewQ) - this.f1506r.k();
                iG = this.f1513y;
            }
            int i11 = iG - iE;
            if (i11 > 0) {
                iK2 += i11;
            } else {
                iH -= i11;
            }
        }
        if (!c0052t.f843d ? !this.f1509u : this.f1509u) {
            i9 = 1;
        }
        U0(s2, x2, c0052t, i9);
        p(s2);
        this.f1505q.f856l = this.f1506r.i() == 0 && this.f1506r.f() == 0;
        this.f1505q.getClass();
        this.f1505q.f853i = 0;
        if (c0052t.f843d) {
            d1(c0052t.b, c0052t.f842c);
            C0054v c0054v2 = this.f1505q;
            c0054v2.f852h = iK2;
            H0(s2, c0054v2, x2, false);
            C0054v c0054v3 = this.f1505q;
            i4 = c0054v3.b;
            int i12 = c0054v3.f850d;
            int i13 = c0054v3.f849c;
            if (i13 > 0) {
                iH += i13;
            }
            c1(c0052t.b, c0052t.f842c);
            C0054v c0054v4 = this.f1505q;
            c0054v4.f852h = iH;
            c0054v4.f850d += c0054v4.f851e;
            H0(s2, c0054v4, x2, false);
            C0054v c0054v5 = this.f1505q;
            i3 = c0054v5.b;
            int i14 = c0054v5.f849c;
            if (i14 > 0) {
                d1(i12, i4);
                C0054v c0054v6 = this.f1505q;
                c0054v6.f852h = i14;
                H0(s2, c0054v6, x2, false);
                i4 = this.f1505q.b;
            }
        } else {
            c1(c0052t.b, c0052t.f842c);
            C0054v c0054v7 = this.f1505q;
            c0054v7.f852h = iH;
            H0(s2, c0054v7, x2, false);
            C0054v c0054v8 = this.f1505q;
            i3 = c0054v8.b;
            int i15 = c0054v8.f850d;
            int i16 = c0054v8.f849c;
            if (i16 > 0) {
                iK2 += i16;
            }
            d1(c0052t.b, c0052t.f842c);
            C0054v c0054v9 = this.f1505q;
            c0054v9.f852h = iK2;
            c0054v9.f850d += c0054v9.f851e;
            H0(s2, c0054v9, x2, false);
            C0054v c0054v10 = this.f1505q;
            i4 = c0054v10.b;
            int i17 = c0054v10.f849c;
            if (i17 > 0) {
                c1(i15, i3);
                C0054v c0054v11 = this.f1505q;
                c0054v11.f852h = i17;
                H0(s2, c0054v11, x2, false);
                i3 = this.f1505q.b;
            }
        }
        if (v() > 0) {
            if (this.f1509u ^ this.f1510v) {
                int iO1 = O0(i3, s2, x2, true);
                i5 = i4 + iO1;
                i6 = i3 + iO1;
                iO0 = P0(i5, s2, x2, false);
            } else {
                int iP0 = P0(i4, s2, x2, true);
                i5 = i4 + iP0;
                i6 = i3 + iP0;
                iO0 = O0(i6, s2, x2, false);
            }
            i4 = i5 + iO0;
            i3 = i6 + iO0;
        }
        if (x2.f695k && v() != 0 && !x2.g && z0()) {
            List list2 = s2.f680d;
            int size = list2.size();
            int iH2 = L.H(u(0));
            int iC = 0;
            int iC2 = 0;
            for (int i18 = 0; i18 < size; i18++) {
                a0 a0Var = (a0) list2.get(i18);
                if (!a0Var.i()) {
                    boolean z4 = a0Var.b() < iH2;
                    boolean z5 = this.f1509u;
                    View view = a0Var.f706a;
                    if (z4 != z5) {
                        iC += this.f1506r.c(view);
                    } else {
                        iC2 += this.f1506r.c(view);
                    }
                }
            }
            this.f1505q.f855k = list2;
            if (iC > 0) {
                d1(L.H(R0()), i4);
                C0054v c0054v12 = this.f1505q;
                c0054v12.f852h = iC;
                c0054v12.f849c = 0;
                c0054v12.a(null);
                H0(s2, this.f1505q, x2, false);
            }
            if (iC2 > 0) {
                c1(L.H(Q0()), i3);
                C0054v c0054v13 = this.f1505q;
                c0054v13.f852h = iC2;
                c0054v13.f849c = 0;
                list = null;
                c0054v13.a(null);
                H0(s2, this.f1505q, x2, false);
            } else {
                list = null;
            }
            this.f1505q.f855k = list;
        }
        if (x2.g) {
            c0052t.d();
        } else {
            AbstractC0058z abstractC0058z = this.f1506r;
            abstractC0058z.f873a = abstractC0058z.l();
        }
        this.f1507s = this.f1510v;
    }

    public final void b1(int i2, int i3, boolean z2, X x2) {
        int iK;
        this.f1505q.f856l = this.f1506r.i() == 0 && this.f1506r.f() == 0;
        this.f1505q.f = i2;
        int[] iArr = this.f1503D;
        iArr[0] = 0;
        iArr[1] = 0;
        A0(x2, iArr);
        int iMax = Math.max(0, iArr[0]);
        int iMax2 = Math.max(0, iArr[1]);
        boolean z3 = i2 == 1;
        C0054v c0054v = this.f1505q;
        int i4 = z3 ? iMax2 : iMax;
        c0054v.f852h = i4;
        if (!z3) {
            iMax = iMax2;
        }
        c0054v.f853i = iMax;
        if (z3) {
            c0054v.f852h = this.f1506r.h() + i4;
            View viewQ0 = Q0();
            C0054v c0054v2 = this.f1505q;
            c0054v2.f851e = this.f1509u ? -1 : 1;
            int iH = L.H(viewQ0);
            C0054v c0054v3 = this.f1505q;
            c0054v2.f850d = iH + c0054v3.f851e;
            c0054v3.b = this.f1506r.b(viewQ0);
            iK = this.f1506r.b(viewQ0) - this.f1506r.g();
        } else {
            View viewR0 = R0();
            C0054v c0054v4 = this.f1505q;
            c0054v4.f852h = this.f1506r.k() + c0054v4.f852h;
            C0054v c0054v5 = this.f1505q;
            c0054v5.f851e = this.f1509u ? 1 : -1;
            int iH2 = L.H(viewR0);
            C0054v c0054v6 = this.f1505q;
            c0054v5.f850d = iH2 + c0054v6.f851e;
            c0054v6.b = this.f1506r.e(viewR0);
            iK = (-this.f1506r.e(viewR0)) + this.f1506r.k();
        }
        C0054v c0054v7 = this.f1505q;
        c0054v7.f849c = i3;
        if (z2) {
            c0054v7.f849c = i3 - iK;
        }
        c0054v7.g = iK;
    }

    @Override // Z.L
    public final void c(String str) {
        if (this.f1514z == null) {
            super.c(str);
        }
    }

    @Override // Z.L
    public void c0(X x2) {
        this.f1514z = null;
        this.f1512x = -1;
        this.f1513y = Integer.MIN_VALUE;
        this.f1500A.d();
    }

    public final void c1(int i2, int i3) {
        this.f1505q.f849c = this.f1506r.g() - i3;
        C0054v c0054v = this.f1505q;
        c0054v.f851e = this.f1509u ? -1 : 1;
        c0054v.f850d = i2;
        c0054v.f = 1;
        c0054v.b = i3;
        c0054v.g = Integer.MIN_VALUE;
    }

    @Override // Z.L
    public final boolean d() {
        return this.f1504p == 0;
    }

    @Override // Z.L
    public final void d0(Parcelable parcelable) {
        if (parcelable instanceof C0055w) {
            this.f1514z = (C0055w) parcelable;
            l0();
        }
    }

    public final void d1(int i2, int i3) {
        this.f1505q.f849c = i3 - this.f1506r.k();
        C0054v c0054v = this.f1505q;
        c0054v.f850d = i2;
        c0054v.f851e = this.f1509u ? 1 : -1;
        c0054v.f = -1;
        c0054v.b = i3;
        c0054v.g = Integer.MIN_VALUE;
    }

    @Override // Z.L
    public final boolean e() {
        return this.f1504p == 1;
    }

    @Override // Z.L
    public final Parcelable e0() {
        C0055w c0055w = this.f1514z;
        if (c0055w != null) {
            C0055w c0055w2 = new C0055w();
            c0055w2.g = c0055w.g;
            c0055w2.f857h = c0055w.f857h;
            c0055w2.f858i = c0055w.f858i;
            return c0055w2;
        }
        C0055w c0055w3 = new C0055w();
        if (v() > 0) {
            G0();
            boolean z2 = this.f1507s ^ this.f1509u;
            c0055w3.f858i = z2;
            if (z2) {
                View viewQ0 = Q0();
                c0055w3.f857h = this.f1506r.g() - this.f1506r.b(viewQ0);
                c0055w3.g = L.H(viewQ0);
            } else {
                View viewR0 = R0();
                c0055w3.g = L.H(viewR0);
                c0055w3.f857h = this.f1506r.e(viewR0) - this.f1506r.k();
            }
        } else {
            c0055w3.g = -1;
        }
        return c0055w3;
    }

    @Override // Z.L
    public final void h(int i2, int i3, X x2, C0048o c0048o) {
        if (this.f1504p != 0) {
            i2 = i3;
        }
        if (v() == 0 || i2 == 0) {
            return;
        }
        G0();
        b1(i2 > 0 ? 1 : -1, Math.abs(i2), true, x2);
        B0(x2, this.f1505q, c0048o);
    }

    @Override // Z.L
    public final void i(int i2, C0048o c0048o) {
        boolean z2;
        int i3;
        C0055w c0055w = this.f1514z;
        if (c0055w == null || (i3 = c0055w.g) < 0) {
            X0();
            z2 = this.f1509u;
            i3 = this.f1512x;
            if (i3 == -1) {
                i3 = z2 ? i2 - 1 : 0;
            }
        } else {
            z2 = c0055w.f858i;
        }
        int i4 = z2 ? -1 : 1;
        for (int i5 = 0; i5 < this.f1502C && i3 >= 0 && i3 < i2; i5++) {
            c0048o.a(i3, 0);
            i3 += i4;
        }
    }

    @Override // Z.L
    public final int j(X x2) {
        return C0(x2);
    }

    @Override // Z.L
    public int k(X x2) {
        return D0(x2);
    }

    @Override // Z.L
    public int l(X x2) {
        return E0(x2);
    }

    @Override // Z.L
    public final int m(X x2) {
        return C0(x2);
    }

    @Override // Z.L
    public int m0(int i2, S s2, X x2) {
        if (this.f1504p == 1) {
            return 0;
        }
        return Y0(i2, s2, x2);
    }

    @Override // Z.L
    public int n(X x2) {
        return D0(x2);
    }

    @Override // Z.L
    public final void n0(int i2) {
        this.f1512x = i2;
        this.f1513y = Integer.MIN_VALUE;
        C0055w c0055w = this.f1514z;
        if (c0055w != null) {
            c0055w.g = -1;
        }
        l0();
    }

    @Override // Z.L
    public int o(X x2) {
        return E0(x2);
    }

    @Override // Z.L
    public int o0(int i2, S s2, X x2) {
        if (this.f1504p == 0) {
            return 0;
        }
        return Y0(i2, s2, x2);
    }

    @Override // Z.L
    public final View q(int i2) {
        int iV = v();
        if (iV == 0) {
            return null;
        }
        int iH = i2 - L.H(u(0));
        if (iH >= 0 && iH < iV) {
            View viewU = u(iH);
            if (L.H(viewU) == i2) {
                return viewU;
            }
        }
        return super.q(i2);
    }

    @Override // Z.L
    public M r() {
        return new M(-2, -2);
    }

    @Override // Z.L
    public final boolean v0() {
        if (this.f668m == 1073741824 || this.f667l == 1073741824) {
            return false;
        }
        int iV = v();
        for (int i2 = 0; i2 < iV; i2++) {
            ViewGroup.LayoutParams layoutParams = u(i2).getLayoutParams();
            if (layoutParams.width < 0 && layoutParams.height < 0) {
                return true;
            }
        }
        return false;
    }

    @Override // Z.L
    public void x0(RecyclerView recyclerView, int i2) {
        C0056x c0056x = new C0056x(recyclerView.getContext());
        c0056x.f859a = i2;
        y0(c0056x);
    }

    @Override // Z.L
    public boolean z0() {
        return this.f1514z == null && this.f1507s == this.f1510v;
    }

    public LinearLayoutManager(Context context, AttributeSet attributeSet, int i2, int i3) {
        this.f1504p = 1;
        this.f1508t = false;
        this.f1509u = false;
        this.f1510v = false;
        this.f1511w = true;
        this.f1512x = -1;
        this.f1513y = Integer.MIN_VALUE;
        this.f1514z = null;
        this.f1500A = new C0052t();
        this.f1501B = new C0053u();
        this.f1502C = 2;
        this.f1503D = new int[2];
        K kI = L.I(context, attributeSet, i2, i3);
        Z0(kI.f656a);
        boolean z2 = kI.f657c;
        c(null);
        if (z2 != this.f1508t) {
            this.f1508t = z2;
            l0();
        }
        a1(kI.f658d);
    }
}
