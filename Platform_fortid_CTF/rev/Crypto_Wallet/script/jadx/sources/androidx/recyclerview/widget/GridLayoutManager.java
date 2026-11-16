package androidx.recyclerview.widget;

import B.i;
import K.J;
import L.g;
import X.d;
import Z.C0048o;
import Z.C0052t;
import Z.C0053u;
import Z.C0054v;
import Z.L;
import Z.M;
import Z.S;
import Z.X;
import Z.r;
import android.content.Context;
import android.graphics.Rect;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseIntArray;
import android.view.View;
import android.view.ViewGroup;
import java.util.Arrays;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public class GridLayoutManager extends LinearLayoutManager {

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public boolean f1493E;
    public int F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public int[] f1494G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public View[] f1495H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public final SparseIntArray f1496I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public final SparseIntArray f1497J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public final i f1498K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public final Rect f1499L;

    public GridLayoutManager(Context context, AttributeSet attributeSet, int i2, int i3) {
        super(context, attributeSet, i2, i3);
        this.f1493E = false;
        this.F = -1;
        this.f1496I = new SparseIntArray();
        this.f1497J = new SparseIntArray();
        this.f1498K = new i(5);
        this.f1499L = new Rect();
        l1(L.I(context, attributeSet, i2, i3).b);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final void B0(X x2, C0054v c0054v, C0048o c0048o) {
        int i2;
        int i3 = this.F;
        for (int i4 = 0; i4 < this.F && (i2 = c0054v.f850d) >= 0 && i2 < x2.b() && i3 > 0; i4++) {
            c0048o.a(c0054v.f850d, Math.max(0, c0054v.g));
            this.f1498K.getClass();
            i3--;
            c0054v.f850d += c0054v.f851e;
        }
    }

    @Override // Z.L
    public final int J(S s2, X x2) {
        if (this.f1504p == 0) {
            return this.F;
        }
        if (x2.b() < 1) {
            return 0;
        }
        return h1(x2.b() - 1, s2, x2) + 1;
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final View N0(S s2, X x2, int i2, int i3, int i4) {
        G0();
        int iK = this.f1506r.k();
        int iG = this.f1506r.g();
        int i5 = i3 > i2 ? 1 : -1;
        View view = null;
        View view2 = null;
        while (i2 != i3) {
            View viewU = u(i2);
            int iH = L.H(viewU);
            if (iH >= 0 && iH < i4 && i1(iH, s2, x2) == 0) {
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

    /* JADX WARN: Code duplicated, block: B:81:0x010b  */
    /* JADX WARN: Code duplicated, block: B:82:0x011c  */
    /* JADX WARN: Code restructure failed: missing block: B:64:0x00e1, code lost:
    
        if (r13 == (r2 > r15)) goto L55;
     */
    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final android.view.View S(android.view.View r23, int r24, Z.S r25, Z.X r26) {
        /*
            Method dump skipped, instruction units count: 323
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: androidx.recyclerview.widget.GridLayoutManager.S(android.view.View, int, Z.S, Z.X):android.view.View");
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r8v23 */
    /* JADX WARN: Type inference failed for: r8v24, types: [boolean, int] */
    /* JADX WARN: Type inference failed for: r8v32 */
    /* JADX WARN: Type inference failed for: r8v33 */
    /* JADX WARN: Type inference failed for: r8v38 */
    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final void T0(S s2, X x2, C0054v c0054v, C0053u c0053u) {
        int i2;
        int i3;
        int i4;
        int iD;
        int iE;
        int iD2;
        int i5;
        int iW;
        int iW2;
        ?? r8;
        int i6;
        View viewB;
        int iJ = this.f1506r.j();
        boolean z2 = iJ != 1073741824;
        int i7 = v() > 0 ? this.f1494G[this.F] : 0;
        if (z2) {
            m1();
        }
        boolean z3 = c0054v.f851e == 1;
        int iI1 = this.F;
        if (!z3) {
            iI1 = i1(c0054v.f850d, s2, x2) + j1(c0054v.f850d, s2, x2);
        }
        int i8 = 0;
        while (i8 < this.F && (i6 = c0054v.f850d) >= 0 && i6 < x2.b() && iI1 > 0) {
            int i9 = c0054v.f850d;
            int iJ1 = j1(i9, s2, x2);
            if (iJ1 > this.F) {
                throw new IllegalArgumentException("Item at position " + i9 + " requires " + iJ1 + " spans but GridLayoutManager has only " + this.F + " spans.");
            }
            iI1 -= iJ1;
            if (iI1 < 0 || (viewB = c0054v.b(s2)) == null) {
                break;
            }
            this.f1495H[i8] = viewB;
            i8++;
        }
        if (i8 == 0) {
            c0053u.b = true;
            return;
        }
        if (z3) {
            i4 = 1;
            i3 = i8;
            i2 = 0;
        } else {
            i2 = i8 - 1;
            i3 = -1;
            i4 = -1;
        }
        int i10 = 0;
        while (i2 != i3) {
            View view = this.f1495H[i2];
            r rVar = (r) view.getLayoutParams();
            int iJ2 = j1(L.H(view), s2, x2);
            rVar.f = iJ2;
            rVar.f834e = i10;
            i10 += iJ2;
            i2 += i4;
        }
        float f = 0.0f;
        int i11 = 0;
        for (int i12 = 0; i12 < i8; i12++) {
            View view2 = this.f1495H[i12];
            if (c0054v.f855k != null) {
                r8 = 0;
                r8 = 0;
                if (z3) {
                    b(view2, -1, true);
                } else {
                    b(view2, 0, true);
                }
            } else if (z3) {
                r8 = 0;
                b(view2, -1, false);
            } else {
                r8 = 0;
                b(view2, 0, false);
            }
            RecyclerView recyclerView = this.b;
            Rect rect = this.f1499L;
            if (recyclerView == null) {
                rect.set(r8, r8, r8, r8);
            } else {
                rect.set(recyclerView.J(view2));
            }
            k1(view2, iJ, r8);
            int iC = this.f1506r.c(view2);
            if (iC > i11) {
                i11 = iC;
            }
            float fD = (this.f1506r.d(view2) * 1.0f) / ((r) view2.getLayoutParams()).f;
            if (fD > f) {
                f = fD;
            }
        }
        if (z2) {
            e1(Math.max(Math.round(f * this.F), i7));
            i11 = 0;
            for (int i13 = 0; i13 < i8; i13++) {
                View view3 = this.f1495H[i13];
                k1(view3, 1073741824, true);
                int iC2 = this.f1506r.c(view3);
                if (iC2 > i11) {
                    i11 = iC2;
                }
            }
        }
        for (int i14 = 0; i14 < i8; i14++) {
            View view4 = this.f1495H[i14];
            if (this.f1506r.c(view4) != i11) {
                r rVar2 = (r) view4.getLayoutParams();
                Rect rect2 = rVar2.b;
                int i15 = rect2.top + rect2.bottom + ((ViewGroup.MarginLayoutParams) rVar2).topMargin + ((ViewGroup.MarginLayoutParams) rVar2).bottomMargin;
                int i16 = rect2.left + rect2.right + ((ViewGroup.MarginLayoutParams) rVar2).leftMargin + ((ViewGroup.MarginLayoutParams) rVar2).rightMargin;
                int iG1 = g1(rVar2.f834e, rVar2.f);
                if (this.f1504p == 1) {
                    iW2 = L.w(false, iG1, 1073741824, i16, ((ViewGroup.MarginLayoutParams) rVar2).width);
                    iW = View.MeasureSpec.makeMeasureSpec(i11 - i15, 1073741824);
                } else {
                    int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(i11 - i16, 1073741824);
                    iW = L.w(false, iG1, 1073741824, i15, ((ViewGroup.MarginLayoutParams) rVar2).height);
                    iW2 = iMakeMeasureSpec;
                }
                if (w0(view4, iW2, iW, (M) view4.getLayoutParams())) {
                    view4.measure(iW2, iW);
                }
            }
        }
        c0053u.f845a = i11;
        if (this.f1504p != 1) {
            if (c0054v.f == -1) {
                int i17 = c0054v.b;
                iE = i17 - i11;
                iD = i17;
            } else {
                int i18 = c0054v.b;
                iD = i18 + i11;
                iE = i18;
            }
            iD2 = 0;
            i5 = 0;
        } else if (c0054v.f == -1) {
            int i19 = c0054v.b;
            iE = 0;
            iD = 0;
            i5 = i19 - i11;
            iD2 = i19;
        } else {
            i5 = c0054v.b;
            iD2 = i5 + i11;
            iE = 0;
            iD = 0;
        }
        for (int i20 = 0; i20 < i8; i20++) {
            View view5 = this.f1495H[i20];
            r rVar3 = (r) view5.getLayoutParams();
            if (this.f1504p != 1) {
                int iG = G() + this.f1494G[rVar3.f834e];
                i5 = iG;
                iD2 = this.f1506r.d(view5) + iG;
            } else if (S0()) {
                int iE2 = E() + this.f1494G[this.F - rVar3.f834e];
                iD = iE2;
                iE = iE2 - this.f1506r.d(view5);
            } else {
                iE = E() + this.f1494G[rVar3.f834e];
                iD = this.f1506r.d(view5) + iE;
            }
            L.N(view5, iE, i5, iD, iD2);
            if (rVar3.f671a.i() || rVar3.f671a.l()) {
                c0053u.f846c = true;
            }
            c0053u.f847d = view5.hasFocusable() | c0053u.f847d;
        }
        Arrays.fill(this.f1495H, (Object) null);
    }

    @Override // Z.L
    public final void U(S s2, X x2, View view, g gVar) {
        ViewGroup.LayoutParams layoutParams = view.getLayoutParams();
        if (!(layoutParams instanceof r)) {
            V(view, gVar);
            return;
        }
        r rVar = (r) layoutParams;
        int iH1 = h1(rVar.f671a.b(), s2, x2);
        if (this.f1504p == 0) {
            gVar.h(C.g.B(false, rVar.f834e, rVar.f, iH1, 1));
        } else {
            gVar.h(C.g.B(false, iH1, 1, rVar.f834e, rVar.f));
        }
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final void U0(S s2, X x2, C0052t c0052t, int i2) {
        m1();
        if (x2.b() > 0 && !x2.g) {
            boolean z2 = i2 == 1;
            int iI1 = i1(c0052t.b, s2, x2);
            if (z2) {
                while (iI1 > 0) {
                    int i3 = c0052t.b;
                    if (i3 <= 0) {
                        break;
                    }
                    int i4 = i3 - 1;
                    c0052t.b = i4;
                    iI1 = i1(i4, s2, x2);
                }
            } else {
                int iB = x2.b() - 1;
                int i5 = c0052t.b;
                while (i5 < iB) {
                    int i6 = i5 + 1;
                    int iI2 = i1(i6, s2, x2);
                    if (iI2 <= iI1) {
                        break;
                    }
                    i5 = i6;
                    iI1 = iI2;
                }
                c0052t.b = i5;
            }
        }
        f1();
    }

    @Override // Z.L
    public final void W(int i2, int i3) {
        i iVar = this.f1498K;
        iVar.A();
        ((SparseIntArray) iVar.f24c).clear();
    }

    @Override // Z.L
    public final void X() {
        i iVar = this.f1498K;
        iVar.A();
        ((SparseIntArray) iVar.f24c).clear();
    }

    @Override // Z.L
    public final void Y(int i2, int i3) {
        i iVar = this.f1498K;
        iVar.A();
        ((SparseIntArray) iVar.f24c).clear();
    }

    @Override // Z.L
    public final void Z(int i2, int i3) {
        i iVar = this.f1498K;
        iVar.A();
        ((SparseIntArray) iVar.f24c).clear();
    }

    @Override // Z.L
    public final void a0(int i2, int i3) {
        i iVar = this.f1498K;
        iVar.A();
        ((SparseIntArray) iVar.f24c).clear();
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final void a1(boolean z2) {
        if (z2) {
            throw new UnsupportedOperationException("GridLayoutManager does not support stack from end. Consider using reverse layout");
        }
        super.a1(false);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final void b0(S s2, X x2) {
        boolean z2 = x2.g;
        SparseIntArray sparseIntArray = this.f1497J;
        SparseIntArray sparseIntArray2 = this.f1496I;
        if (z2) {
            int iV = v();
            for (int i2 = 0; i2 < iV; i2++) {
                r rVar = (r) u(i2).getLayoutParams();
                int iB = rVar.f671a.b();
                sparseIntArray2.put(iB, rVar.f);
                sparseIntArray.put(iB, rVar.f834e);
            }
        }
        super.b0(s2, x2);
        sparseIntArray2.clear();
        sparseIntArray.clear();
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final void c0(X x2) {
        super.c0(x2);
        this.f1493E = false;
    }

    public final void e1(int i2) {
        int i3;
        int[] iArr = this.f1494G;
        int i4 = this.F;
        if (iArr == null || iArr.length != i4 + 1 || iArr[iArr.length - 1] != i2) {
            iArr = new int[i4 + 1];
        }
        int i5 = 0;
        iArr[0] = 0;
        int i6 = i2 / i4;
        int i7 = i2 % i4;
        int i8 = 0;
        for (int i9 = 1; i9 <= i4; i9++) {
            i5 += i7;
            if (i5 <= 0 || i4 - i5 >= i7) {
                i3 = i6;
            } else {
                i3 = i6 + 1;
                i5 -= i4;
            }
            i8 += i3;
            iArr[i9] = i8;
        }
        this.f1494G = iArr;
    }

    @Override // Z.L
    public final boolean f(M m2) {
        return m2 instanceof r;
    }

    public final void f1() {
        View[] viewArr = this.f1495H;
        if (viewArr == null || viewArr.length != this.F) {
            this.f1495H = new View[this.F];
        }
    }

    public final int g1(int i2, int i3) {
        if (this.f1504p != 1 || !S0()) {
            int[] iArr = this.f1494G;
            return iArr[i3 + i2] - iArr[i2];
        }
        int[] iArr2 = this.f1494G;
        int i4 = this.F;
        return iArr2[i4 - i2] - iArr2[(i4 - i2) - i3];
    }

    public final int h1(int i2, S s2, X x2) {
        boolean z2 = x2.g;
        i iVar = this.f1498K;
        if (!z2) {
            int i3 = this.F;
            iVar.getClass();
            return i.z(i2, i3);
        }
        int iB = s2.b(i2);
        if (iB != -1) {
            int i4 = this.F;
            iVar.getClass();
            return i.z(iB, i4);
        }
        Log.w("GridLayoutManager", "Cannot find span size for pre layout position. " + i2);
        return 0;
    }

    public final int i1(int i2, S s2, X x2) {
        boolean z2 = x2.g;
        i iVar = this.f1498K;
        if (!z2) {
            int i3 = this.F;
            iVar.getClass();
            return i2 % i3;
        }
        int i4 = this.f1497J.get(i2, -1);
        if (i4 != -1) {
            return i4;
        }
        int iB = s2.b(i2);
        if (iB != -1) {
            int i5 = this.F;
            iVar.getClass();
            return iB % i5;
        }
        Log.w("GridLayoutManager", "Cannot find span size for pre layout position. It is not cached, not in the adapter. Pos:" + i2);
        return 0;
    }

    public final int j1(int i2, S s2, X x2) {
        boolean z2 = x2.g;
        i iVar = this.f1498K;
        if (!z2) {
            iVar.getClass();
            return 1;
        }
        int i3 = this.f1496I.get(i2, -1);
        if (i3 != -1) {
            return i3;
        }
        if (s2.b(i2) != -1) {
            iVar.getClass();
            return 1;
        }
        Log.w("GridLayoutManager", "Cannot find span size for pre layout position. It is not cached, not in the adapter. Pos:" + i2);
        return 1;
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int k(X x2) {
        return D0(x2);
    }

    public final void k1(View view, int i2, boolean z2) {
        int iW;
        int iW2;
        r rVar = (r) view.getLayoutParams();
        Rect rect = rVar.b;
        int i3 = rect.top + rect.bottom + ((ViewGroup.MarginLayoutParams) rVar).topMargin + ((ViewGroup.MarginLayoutParams) rVar).bottomMargin;
        int i4 = rect.left + rect.right + ((ViewGroup.MarginLayoutParams) rVar).leftMargin + ((ViewGroup.MarginLayoutParams) rVar).rightMargin;
        int iG1 = g1(rVar.f834e, rVar.f);
        if (this.f1504p == 1) {
            iW2 = L.w(false, iG1, i2, i4, ((ViewGroup.MarginLayoutParams) rVar).width);
            iW = L.w(true, this.f1506r.l(), this.f668m, i3, ((ViewGroup.MarginLayoutParams) rVar).height);
        } else {
            int iW3 = L.w(false, iG1, i2, i3, ((ViewGroup.MarginLayoutParams) rVar).height);
            int iW4 = L.w(true, this.f1506r.l(), this.f667l, i4, ((ViewGroup.MarginLayoutParams) rVar).width);
            iW = iW3;
            iW2 = iW4;
        }
        M m2 = (M) view.getLayoutParams();
        if (z2 ? w0(view, iW2, iW, m2) : u0(view, iW2, iW, m2)) {
            view.measure(iW2, iW);
        }
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int l(X x2) {
        return E0(x2);
    }

    public final void l1(int i2) {
        if (i2 == this.F) {
            return;
        }
        this.f1493E = true;
        if (i2 < 1) {
            throw new IllegalArgumentException(d.d("Span count should be at least 1. Provided ", i2));
        }
        this.F = i2;
        this.f1498K.A();
        l0();
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int m0(int i2, S s2, X x2) {
        m1();
        f1();
        return super.m0(i2, s2, x2);
    }

    public final void m1() {
        int iD;
        int iG;
        if (this.f1504p == 1) {
            iD = this.f669n - F();
            iG = E();
        } else {
            iD = this.f670o - D();
            iG = G();
        }
        e1(iD - iG);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int n(X x2) {
        return D0(x2);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int o(X x2) {
        return E0(x2);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final int o0(int i2, S s2, X x2) {
        m1();
        f1();
        return super.o0(i2, s2, x2);
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final M r() {
        return this.f1504p == 0 ? new r(-2, -1) : new r(-1, -2);
    }

    @Override // Z.L
    public final void r0(Rect rect, int i2, int i3) {
        int iG;
        int iG2;
        if (this.f1494G == null) {
            super.r0(rect, i2, i3);
        }
        int iF = F() + E();
        int iD = D() + G();
        if (this.f1504p == 1) {
            int iHeight = rect.height() + iD;
            RecyclerView recyclerView = this.b;
            WeakHashMap weakHashMap = J.f401a;
            iG2 = L.g(i3, iHeight, recyclerView.getMinimumHeight());
            int[] iArr = this.f1494G;
            iG = L.g(i2, iArr[iArr.length - 1] + iF, this.b.getMinimumWidth());
        } else {
            int iWidth = rect.width() + iF;
            RecyclerView recyclerView2 = this.b;
            WeakHashMap weakHashMap2 = J.f401a;
            iG = L.g(i2, iWidth, recyclerView2.getMinimumWidth());
            int[] iArr2 = this.f1494G;
            iG2 = L.g(i3, iArr2[iArr2.length - 1] + iD, this.b.getMinimumHeight());
        }
        this.b.setMeasuredDimension(iG, iG2);
    }

    @Override // Z.L
    public final M s(Context context, AttributeSet attributeSet) {
        r rVar = new r(context, attributeSet);
        rVar.f834e = -1;
        rVar.f = 0;
        return rVar;
    }

    @Override // Z.L
    public final M t(ViewGroup.LayoutParams layoutParams) {
        if (layoutParams instanceof ViewGroup.MarginLayoutParams) {
            r rVar = new r((ViewGroup.MarginLayoutParams) layoutParams);
            rVar.f834e = -1;
            rVar.f = 0;
            return rVar;
        }
        r rVar2 = new r(layoutParams);
        rVar2.f834e = -1;
        rVar2.f = 0;
        return rVar2;
    }

    @Override // Z.L
    public final int x(S s2, X x2) {
        if (this.f1504p == 1) {
            return this.F;
        }
        if (x2.b() < 1) {
            return 0;
        }
        return h1(x2.b() - 1, s2, x2) + 1;
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final boolean z0() {
        return this.f1514z == null && !this.f1493E;
    }

    public GridLayoutManager(int i2) {
        super(1);
        this.f1493E = false;
        this.F = -1;
        this.f1496I = new SparseIntArray();
        this.f1497J = new SparseIntArray();
        this.f1498K = new i(5);
        this.f1499L = new Rect();
        l1(i2);
    }
}
