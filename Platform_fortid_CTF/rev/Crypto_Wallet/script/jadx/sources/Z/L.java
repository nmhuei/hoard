package Z;

import K.C0018j;
import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.Matrix;
import android.graphics.Rect;
import android.graphics.RectF;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityEvent;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class L {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public C0018j f659a;
    public RecyclerView b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final B.i f660c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final B.i f661d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public C0056x f662e;
    public boolean f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final boolean f663h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final boolean f664i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f665j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f666k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f667l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f668m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f669n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f670o;

    public L() {
        J j2 = new J(this, 0);
        J j3 = new J(this, 1);
        this.f660c = new B.i(j2);
        this.f661d = new B.i(j3);
        this.f = false;
        this.g = false;
        this.f663h = true;
        this.f664i = true;
    }

    public static int A(View view) {
        Rect rect = ((M) view.getLayoutParams()).b;
        return view.getMeasuredWidth() + rect.left + rect.right;
    }

    public static int H(View view) {
        return ((M) view.getLayoutParams()).f671a.b();
    }

    public static K I(Context context, AttributeSet attributeSet, int i2, int i3) {
        K k2 = new K();
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, Y.a.f642a, i2, i3);
        k2.f656a = typedArrayObtainStyledAttributes.getInt(0, 1);
        k2.b = typedArrayObtainStyledAttributes.getInt(10, 1);
        k2.f657c = typedArrayObtainStyledAttributes.getBoolean(9, false);
        k2.f658d = typedArrayObtainStyledAttributes.getBoolean(11, false);
        typedArrayObtainStyledAttributes.recycle();
        return k2;
    }

    public static boolean M(int i2, int i3, int i4) {
        int mode = View.MeasureSpec.getMode(i3);
        int size = View.MeasureSpec.getSize(i3);
        if (i4 > 0 && i2 != i4) {
            return false;
        }
        if (mode == Integer.MIN_VALUE) {
            return size >= i2;
        }
        if (mode != 0) {
            return mode == 1073741824 && size == i2;
        }
        return true;
    }

    public static void N(View view, int i2, int i3, int i4, int i5) {
        M m2 = (M) view.getLayoutParams();
        Rect rect = m2.b;
        view.layout(i2 + rect.left + ((ViewGroup.MarginLayoutParams) m2).leftMargin, i3 + rect.top + ((ViewGroup.MarginLayoutParams) m2).topMargin, (i4 - rect.right) - ((ViewGroup.MarginLayoutParams) m2).rightMargin, (i5 - rect.bottom) - ((ViewGroup.MarginLayoutParams) m2).bottomMargin);
    }

    public static int g(int i2, int i3, int i4) {
        int mode = View.MeasureSpec.getMode(i2);
        int size = View.MeasureSpec.getSize(i2);
        if (mode != Integer.MIN_VALUE) {
            return mode != 1073741824 ? Math.max(i3, i4) : size;
        }
        return Math.min(size, Math.max(i3, i4));
    }

    /* JADX WARN: Code duplicated, block: B:10:0x001a  */
    /* JADX WARN: Code duplicated, block: B:14:0x0022  */
    /* JADX WARN: Code duplicated, block: B:5:0x0010  */
    public static int w(boolean z2, int i2, int i3, int i4, int i5) {
        int iMax = Math.max(0, i2 - i4);
        if (z2) {
            if (i5 >= 0) {
                i3 = 1073741824;
            } else if (i5 != -1 || (i3 != Integer.MIN_VALUE && (i3 == 0 || i3 != 1073741824))) {
                i3 = 0;
                i5 = 0;
            } else {
                i5 = iMax;
            }
        } else if (i5 >= 0) {
            i3 = 1073741824;
        } else if (i5 == -1) {
            i5 = iMax;
        } else if (i5 != -2) {
            i3 = 0;
            i5 = 0;
        } else if (i3 == Integer.MIN_VALUE || i3 == 1073741824) {
            i5 = iMax;
            i3 = Integer.MIN_VALUE;
        } else {
            i5 = iMax;
            i3 = 0;
        }
        return View.MeasureSpec.makeMeasureSpec(i5, i3);
    }

    public static int z(View view) {
        Rect rect = ((M) view.getLayoutParams()).b;
        return view.getMeasuredHeight() + rect.top + rect.bottom;
    }

    public final int B() {
        RecyclerView recyclerView = this.b;
        D adapter = recyclerView != null ? recyclerView.getAdapter() : null;
        if (adapter != null) {
            return adapter.a();
        }
        return 0;
    }

    public final int C() {
        RecyclerView recyclerView = this.b;
        WeakHashMap weakHashMap = K.J.f401a;
        return recyclerView.getLayoutDirection();
    }

    public final int D() {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            return recyclerView.getPaddingBottom();
        }
        return 0;
    }

    public final int E() {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            return recyclerView.getPaddingLeft();
        }
        return 0;
    }

    public final int F() {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            return recyclerView.getPaddingRight();
        }
        return 0;
    }

    public final int G() {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            return recyclerView.getPaddingTop();
        }
        return 0;
    }

    public int J(S s2, X x2) {
        RecyclerView recyclerView = this.b;
        if (recyclerView == null || recyclerView.f1556k == null || !e()) {
            return 1;
        }
        return this.b.f1556k.a();
    }

    public final void K(View view, Rect rect) {
        Matrix matrix;
        Rect rect2 = ((M) view.getLayoutParams()).b;
        rect.set(-rect2.left, -rect2.top, view.getWidth() + rect2.right, view.getHeight() + rect2.bottom);
        if (this.b != null && (matrix = view.getMatrix()) != null && !matrix.isIdentity()) {
            RectF rectF = this.b.f1554j;
            rectF.set(rect);
            matrix.mapRect(rectF);
            rect.set((int) Math.floor(rectF.left), (int) Math.floor(rectF.top), (int) Math.ceil(rectF.right), (int) Math.ceil(rectF.bottom));
        }
        rect.offset(view.getLeft(), view.getTop());
    }

    public abstract boolean L();

    public void O(int i2) {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            int iF = recyclerView.f1547e.f();
            for (int i3 = 0; i3 < iF; i3++) {
                recyclerView.f1547e.e(i3).offsetLeftAndRight(i2);
            }
        }
    }

    public void P(int i2) {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            int iF = recyclerView.f1547e.f();
            for (int i3 = 0; i3 < iF; i3++) {
                recyclerView.f1547e.e(i3).offsetTopAndBottom(i2);
            }
        }
    }

    public void Q(RecyclerView recyclerView) {
    }

    public abstract void R(RecyclerView recyclerView);

    public abstract View S(View view, int i2, S s2, X x2);

    public void T(AccessibilityEvent accessibilityEvent) {
        RecyclerView recyclerView = this.b;
        S s2 = recyclerView.b;
        X x2 = recyclerView.f1544c0;
        if (recyclerView == null || accessibilityEvent == null) {
            return;
        }
        boolean z2 = true;
        if (!recyclerView.canScrollVertically(1) && !this.b.canScrollVertically(-1) && !this.b.canScrollHorizontally(-1) && !this.b.canScrollHorizontally(1)) {
            z2 = false;
        }
        accessibilityEvent.setScrollable(z2);
        D d2 = this.b.f1556k;
        if (d2 != null) {
            accessibilityEvent.setItemCount(d2.a());
        }
    }

    public void U(S s2, X x2, View view, L.g gVar) {
        gVar.h(C.g.B(false, e() ? H(view) : 0, 1, d() ? H(view) : 0, 1));
    }

    public final void V(View view, L.g gVar) {
        a0 a0VarI = RecyclerView.I(view);
        if (a0VarI == null || a0VarI.i() || ((ArrayList) this.f659a.f461d).contains(a0VarI.f706a)) {
            return;
        }
        RecyclerView recyclerView = this.b;
        U(recyclerView.b, recyclerView.f1544c0, view, gVar);
    }

    public void W(int i2, int i3) {
    }

    public void X() {
    }

    public void Y(int i2, int i3) {
    }

    public void Z(int i2, int i3) {
    }

    public void a0(int i2, int i3) {
    }

    /* JADX WARN: Code duplicated, block: B:21:0x005e  */
    public final void b(View view, int i2, boolean z2) {
        int iB;
        a0 a0VarI = RecyclerView.I(view);
        if (z2 || a0VarI.i()) {
            p023o.j jVar = (p023o.j) this.b.f.b;
            k0 k0VarA = (k0) jVar.get(a0VarI);
            if (k0VarA == null) {
                k0VarA = k0.a();
                jVar.put(a0VarI, k0VarA);
            }
            k0VarA.f792a |= 1;
        } else {
            this.b.f.J(a0VarI);
        }
        M m2 = (M) view.getLayoutParams();
        if (a0VarI.q() || a0VarI.j()) {
            if (a0VarI.j()) {
                a0VarI.f716n.j(a0VarI);
            } else {
                a0VarI.f712j &= -33;
            }
            this.f659a.b(view, i2, view.getLayoutParams(), false);
        } else {
            if (view.getParent() == this.b) {
                C0018j c0018j = this.f659a;
                int iIndexOfChild = ((C) c0018j.b).f649a.indexOfChild(view);
                if (iIndexOfChild == -1) {
                    iB = -1;
                } else {
                    C0036c c0036c = (C0036c) c0018j.f460c;
                    if (c0036c.d(iIndexOfChild)) {
                        iB = -1;
                    } else {
                        iB = iIndexOfChild - c0036c.b(iIndexOfChild);
                    }
                }
                if (i2 == -1) {
                    i2 = this.f659a.f();
                }
                if (iB == -1) {
                    throw new IllegalStateException("Added View has RecyclerView as parent but view is not a real child. Unfiltered index:" + this.b.indexOfChild(view) + this.b.y());
                }
                if (iB != i2) {
                    L l2 = this.b.f1558l;
                    View viewU = l2.u(iB);
                    if (viewU == null) {
                        throw new IllegalArgumentException("Cannot move a child from non-existing index:" + iB + l2.b.toString());
                    }
                    l2.u(iB);
                    l2.f659a.d(iB);
                    M m3 = (M) viewU.getLayoutParams();
                    a0 a0VarI2 = RecyclerView.I(viewU);
                    if (a0VarI2.i()) {
                        p023o.j jVar2 = (p023o.j) l2.b.f.b;
                        k0 k0VarA2 = (k0) jVar2.get(a0VarI2);
                        if (k0VarA2 == null) {
                            k0VarA2 = k0.a();
                            jVar2.put(a0VarI2, k0VarA2);
                        }
                        k0VarA2.f792a = 1 | k0VarA2.f792a;
                    } else {
                        l2.b.f.J(a0VarI2);
                    }
                    l2.f659a.b(viewU, i2, m3, a0VarI2.i());
                }
            } else {
                this.f659a.a(view, i2, false);
                m2.f672c = true;
                C0056x c0056x = this.f662e;
                if (c0056x != null && c0056x.f862e) {
                    c0056x.b.getClass();
                    a0 a0VarI3 = RecyclerView.I(view);
                    if ((a0VarI3 != null ? a0VarI3.b() : -1) == c0056x.f859a) {
                        c0056x.f = view;
                    }
                }
            }
        }
        if (m2.f673d) {
            a0VarI.f706a.invalidate();
            m2.f673d = false;
        }
    }

    public abstract void b0(S s2, X x2);

    public void c(String str) {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            recyclerView.i(str);
        }
    }

    public abstract void c0(X x2);

    public abstract boolean d();

    public void d0(Parcelable parcelable) {
    }

    public abstract boolean e();

    public Parcelable e0() {
        return null;
    }

    public boolean f(M m2) {
        return m2 != null;
    }

    public void f0(int i2) {
    }

    public final void g0(S s2) {
        for (int iV = v() - 1; iV >= 0; iV--) {
            if (!RecyclerView.I(u(iV)).p()) {
                View viewU = u(iV);
                j0(iV);
                s2.f(viewU);
            }
        }
    }

    public void h(int i2, int i3, X x2, C0048o c0048o) {
    }

    public final void h0(S s2) {
        ArrayList arrayList;
        int size = s2.f678a.size();
        int i2 = size - 1;
        while (true) {
            arrayList = s2.f678a;
            if (i2 < 0) {
                break;
            }
            View view = ((a0) arrayList.get(i2)).f706a;
            a0 a0VarI = RecyclerView.I(view);
            if (!a0VarI.p()) {
                a0VarI.o(false);
                if (a0VarI.k()) {
                    this.b.removeDetachedView(view, false);
                }
                H h2 = this.b.f1524H;
                if (h2 != null) {
                    h2.d(a0VarI);
                }
                a0VarI.o(true);
                a0 a0VarI2 = RecyclerView.I(view);
                a0VarI2.f716n = null;
                a0VarI2.f717o = false;
                a0VarI2.f712j &= -33;
                s2.g(a0VarI2);
            }
            i2--;
        }
        arrayList.clear();
        ArrayList arrayList2 = s2.b;
        if (arrayList2 != null) {
            arrayList2.clear();
        }
        if (size > 0) {
            this.b.invalidate();
        }
    }

    public void i(int i2, C0048o c0048o) {
    }

    public final void i0(View view, S s2) {
        C0018j c0018j = this.f659a;
        C c2 = (C) c0018j.b;
        int iIndexOfChild = c2.f649a.indexOfChild(view);
        if (iIndexOfChild >= 0) {
            if (((C0036c) c0018j.f460c).f(iIndexOfChild)) {
                c0018j.u(view);
            }
            c2.h(iIndexOfChild);
        }
        s2.f(view);
    }

    public abstract int j(X x2);

    public final void j0(int i2) {
        if (u(i2) != null) {
            C0018j c0018j = this.f659a;
            int iK = c0018j.k(i2);
            C c2 = (C) c0018j.b;
            View childAt = c2.f649a.getChildAt(iK);
            if (childAt == null) {
                return;
            }
            if (((C0036c) c0018j.f460c).f(iK)) {
                c0018j.u(childAt);
            }
            c2.h(iK);
        }
    }

    public abstract int k(X x2);

    /* JADX WARN: Code duplicated, block: B:28:0x00ae  */
    /* JADX WARN: Code duplicated, block: B:33:0x00b6  */
    /* JADX WARN: Code duplicated, block: B:34:0x00ba  */
    public boolean k0(RecyclerView recyclerView, View view, Rect rect, boolean z2, boolean z3) {
        int iE = E();
        int iG = G();
        int iF = this.f669n - F();
        int iD = this.f670o - D();
        int left = (view.getLeft() + rect.left) - view.getScrollX();
        int top = (view.getTop() + rect.top) - view.getScrollY();
        int iWidth = rect.width() + left;
        int iHeight = rect.height() + top;
        int i2 = left - iE;
        int iMin = Math.min(0, i2);
        int i3 = top - iG;
        int iMin2 = Math.min(0, i3);
        int i4 = iWidth - iF;
        int iMax = Math.max(0, i4);
        int iMax2 = Math.max(0, iHeight - iD);
        if (C() != 1) {
            if (iMin == 0) {
                iMin = Math.min(i2, iMax);
            }
            iMax = iMin;
        } else if (iMax == 0) {
            iMax = Math.max(iMin, i4);
        }
        if (iMin2 == 0) {
            iMin2 = Math.min(i3, iMax2);
        }
        int[] iArr = {iMax, iMin2};
        int i5 = iArr[0];
        int i6 = iArr[1];
        if (z3) {
            View focusedChild = recyclerView.getFocusedChild();
            if (focusedChild != null) {
                int iE2 = E();
                int iG2 = G();
                int iF2 = this.f669n - F();
                int iD2 = this.f670o - D();
                Rect rect2 = this.b.f1550h;
                y(focusedChild, rect2);
                if (rect2.left - i5 < iF2 && rect2.right - i5 > iE2 && rect2.top - i6 < iD2 && rect2.bottom - i6 > iG2) {
                    if (i5 == 0) {
                    }
                    if (z2) {
                        recyclerView.scrollBy(i5, i6);
                    } else {
                        recyclerView.Z(i5, i6, false);
                    }
                    return true;
                }
            }
        } else if (i5 == 0 || i6 != 0) {
            if (z2) {
                recyclerView.scrollBy(i5, i6);
            } else {
                recyclerView.Z(i5, i6, false);
            }
            return true;
        }
        return false;
    }

    public abstract int l(X x2);

    public final void l0() {
        RecyclerView recyclerView = this.b;
        if (recyclerView != null) {
            recyclerView.requestLayout();
        }
    }

    public abstract int m(X x2);

    public abstract int m0(int i2, S s2, X x2);

    public abstract int n(X x2);

    public abstract void n0(int i2);

    public abstract int o(X x2);

    public abstract int o0(int i2, S s2, X x2);

    public final void p(S s2) {
        for (int iV = v() - 1; iV >= 0; iV--) {
            View viewU = u(iV);
            a0 a0VarI = RecyclerView.I(viewU);
            if (!a0VarI.p()) {
                if (!a0VarI.g() || a0VarI.i() || this.b.f1556k.b) {
                    u(iV);
                    this.f659a.d(iV);
                    s2.h(viewU);
                    this.b.f.J(a0VarI);
                } else {
                    j0(iV);
                    s2.g(a0VarI);
                }
            }
        }
    }

    public final void p0(RecyclerView recyclerView) {
        q0(View.MeasureSpec.makeMeasureSpec(recyclerView.getWidth(), 1073741824), View.MeasureSpec.makeMeasureSpec(recyclerView.getHeight(), 1073741824));
    }

    public View q(int i2) {
        int iV = v();
        for (int i3 = 0; i3 < iV; i3++) {
            View viewU = u(i3);
            a0 a0VarI = RecyclerView.I(viewU);
            if (a0VarI != null && a0VarI.b() == i2 && !a0VarI.p() && (this.b.f1544c0.g || !a0VarI.i())) {
                return viewU;
            }
        }
        return null;
    }

    public final void q0(int i2, int i3) {
        this.f669n = View.MeasureSpec.getSize(i2);
        int mode = View.MeasureSpec.getMode(i2);
        this.f667l = mode;
        if (mode == 0) {
            int[] iArr = RecyclerView.f1515s0;
        }
        this.f670o = View.MeasureSpec.getSize(i3);
        int mode2 = View.MeasureSpec.getMode(i3);
        this.f668m = mode2;
        if (mode2 == 0) {
            int[] iArr2 = RecyclerView.f1515s0;
        }
    }

    public abstract M r();

    public void r0(Rect rect, int i2, int i3) {
        int iF = F() + E() + rect.width();
        int iD = D() + G() + rect.height();
        RecyclerView recyclerView = this.b;
        WeakHashMap weakHashMap = K.J.f401a;
        this.b.setMeasuredDimension(g(i2, iF, recyclerView.getMinimumWidth()), g(i3, iD, this.b.getMinimumHeight()));
    }

    public M s(Context context, AttributeSet attributeSet) {
        return new M(context, attributeSet);
    }

    public final void s0(int i2, int i3) {
        int iV = v();
        if (iV == 0) {
            this.b.n(i2, i3);
            return;
        }
        int i4 = Integer.MIN_VALUE;
        int i5 = Integer.MAX_VALUE;
        int i6 = Integer.MIN_VALUE;
        int i7 = Integer.MAX_VALUE;
        for (int i8 = 0; i8 < iV; i8++) {
            View viewU = u(i8);
            Rect rect = this.b.f1550h;
            y(viewU, rect);
            int i9 = rect.left;
            if (i9 < i7) {
                i7 = i9;
            }
            int i10 = rect.right;
            if (i10 > i4) {
                i4 = i10;
            }
            int i11 = rect.top;
            if (i11 < i5) {
                i5 = i11;
            }
            int i12 = rect.bottom;
            if (i12 > i6) {
                i6 = i12;
            }
        }
        this.b.f1550h.set(i7, i5, i4, i6);
        r0(this.b.f1550h, i2, i3);
    }

    public M t(ViewGroup.LayoutParams layoutParams) {
        if (layoutParams instanceof M) {
            return new M((M) layoutParams);
        }
        return layoutParams instanceof ViewGroup.MarginLayoutParams ? new M((ViewGroup.MarginLayoutParams) layoutParams) : new M(layoutParams);
    }

    public final void t0(RecyclerView recyclerView) {
        if (recyclerView == null) {
            this.b = null;
            this.f659a = null;
            this.f669n = 0;
            this.f670o = 0;
        } else {
            this.b = recyclerView;
            this.f659a = recyclerView.f1547e;
            this.f669n = recyclerView.getWidth();
            this.f670o = recyclerView.getHeight();
        }
        this.f667l = 1073741824;
        this.f668m = 1073741824;
    }

    public final View u(int i2) {
        C0018j c0018j = this.f659a;
        if (c0018j != null) {
            return c0018j.e(i2);
        }
        return null;
    }

    public final boolean u0(View view, int i2, int i3, M m2) {
        return (!view.isLayoutRequested() && this.f663h && M(view.getWidth(), i2, ((ViewGroup.MarginLayoutParams) m2).width) && M(view.getHeight(), i3, ((ViewGroup.MarginLayoutParams) m2).height)) ? false : true;
    }

    public final int v() {
        C0018j c0018j = this.f659a;
        if (c0018j != null) {
            return c0018j.f();
        }
        return 0;
    }

    public boolean v0() {
        return false;
    }

    public final boolean w0(View view, int i2, int i3, M m2) {
        return (this.f663h && M(view.getMeasuredWidth(), i2, ((ViewGroup.MarginLayoutParams) m2).width) && M(view.getMeasuredHeight(), i3, ((ViewGroup.MarginLayoutParams) m2).height)) ? false : true;
    }

    public int x(S s2, X x2) {
        RecyclerView recyclerView = this.b;
        if (recyclerView == null || recyclerView.f1556k == null || !d()) {
            return 1;
        }
        return this.b.f1556k.a();
    }

    public abstract void x0(RecyclerView recyclerView, int i2);

    public void y(View view, Rect rect) {
        int[] iArr = RecyclerView.f1515s0;
        M m2 = (M) view.getLayoutParams();
        Rect rect2 = m2.b;
        rect.set((view.getLeft() - rect2.left) - ((ViewGroup.MarginLayoutParams) m2).leftMargin, (view.getTop() - rect2.top) - ((ViewGroup.MarginLayoutParams) m2).topMargin, view.getRight() + rect2.right + ((ViewGroup.MarginLayoutParams) m2).rightMargin, view.getBottom() + rect2.bottom + ((ViewGroup.MarginLayoutParams) m2).bottomMargin);
    }

    public final void y0(C0056x c0056x) {
        C0056x c0056x2 = this.f662e;
        if (c0056x2 != null && c0056x != c0056x2 && c0056x2.f862e) {
            c0056x2.i();
        }
        this.f662e = c0056x;
        RecyclerView recyclerView = this.b;
        Z z2 = recyclerView.f1539W;
        z2.g.removeCallbacks(z2);
        z2.f700c.abortAnimation();
        if (c0056x.f863h) {
            Log.w("RecyclerView", "An instance of " + c0056x.getClass().getSimpleName() + " was started more than once. Each instance of" + c0056x.getClass().getSimpleName() + " is intended to only be used once. You should create a new instance for each use.");
        }
        c0056x.b = recyclerView;
        c0056x.f860c = this;
        int i2 = c0056x.f859a;
        if (i2 == -1) {
            throw new IllegalArgumentException("Invalid target position");
        }
        recyclerView.f1544c0.f688a = i2;
        c0056x.f862e = true;
        c0056x.f861d = true;
        c0056x.f = recyclerView.f1558l.q(i2);
        c0056x.b.f1539W.a();
        c0056x.f863h = true;
    }

    public boolean z0() {
        return false;
    }
}
