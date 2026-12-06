package androidx.recyclerview.widget;

import B.i;
import C.g;
import F0.e;
import I0.E;
import K.C0018j;
import K.C0019k;
import K.C0022n;
import K.J;
import N.b;
import P.d;
import Y.a;
import Z.A;
import Z.AbstractC0058z;
import Z.B;
import Z.C;
import Z.C0034a;
import Z.C0035b;
import Z.C0036c;
import Z.C0043j;
import Z.C0046m;
import Z.C0048o;
import Z.C0056x;
import Z.D;
import Z.F;
import Z.G;
import Z.H;
import Z.I;
import Z.L;
import Z.M;
import Z.N;
import Z.O;
import Z.P;
import Z.Q;
import Z.RunnableC0050q;
import Z.S;
import Z.T;
import Z.U;
import Z.W;
import Z.X;
import Z.Y;
import Z.Z;
import Z.a0;
import Z.c0;
import Z.k0;
import android.R;
import android.animation.LayoutTransition;
import android.content.Context;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.graphics.PointF;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.StateListDrawable;
import android.os.Build;
import android.os.Parcelable;
import android.os.SystemClock;
import android.os.Trace;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseArray;
import android.view.Display;
import android.view.FocusFinder;
import android.view.MotionEvent;
import android.view.VelocityTracker;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityManager;
import android.view.animation.Interpolator;
import android.widget.EdgeEffect;
import android.widget.OverScroller;
import java.lang.ref.WeakReference;
import java.lang.reflect.Constructor;
import java.lang.reflect.InvocationTargetException;
import java.util.ArrayList;
import java.util.WeakHashMap;
import p023o.h;
import p023o.j;

/* JADX INFO: loaded from: classes.dex */
public class RecyclerView extends ViewGroup {

    /* JADX INFO: renamed from: s0, reason: collision with root package name */
    public static final int[] f1515s0 = {R.attr.nestedScrollingEnabled};

    /* JADX INFO: renamed from: t0, reason: collision with root package name */
    public static final Class[] f1516t0;

    /* JADX INFO: renamed from: u0, reason: collision with root package name */
    public static final d f1517u0;

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public int f1518A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public int f1519B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public G f1520C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public EdgeEffect f1521D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public EdgeEffect f1522E;
    public EdgeEffect F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public EdgeEffect f1523G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public H f1524H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public int f1525I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public int f1526J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public VelocityTracker f1527K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public int f1528L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public int f1529M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public int f1530N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public int f1531O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public int f1532P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public N f1533Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public final int f1534R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public final int f1535S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public final float f1536T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public final float f1537U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public boolean f1538V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public final Z f1539W;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final e f1540a;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public RunnableC0050q f1541a0;
    public final S b;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public final C0048o f1542b0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public U f1543c;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public final X f1544c0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final C0035b f1545d;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public O f1546d0;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final C0018j f1547e;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public ArrayList f1548e0;
    public final i f;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public boolean f1549f0;
    public boolean g;
    public boolean g0;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Rect f1550h;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public final C f1551h0;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Rect f1552i;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public boolean f1553i0;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final RectF f1554j;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public c0 f1555j0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public D f1556k;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public final int[] f1557k0;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public L f1558l;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public C0019k f1559l0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final ArrayList f1560m;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public final int[] f1561m0;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final ArrayList f1562n;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public final int[] f1563n0;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public C0046m f1564o;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public final int[] f1565o0;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f1566p;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public final ArrayList f1567p0;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public boolean f1568q;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public final E f1569q0;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f1570r;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public final C f1571r0;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int f1572s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f1573t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f1574u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f1575v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f1576w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final AccessibilityManager f1577x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public boolean f1578y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f1579z;

    static {
        Class cls = Integer.TYPE;
        f1516t0 = new Class[]{Context.class, AttributeSet.class, cls, cls};
        f1517u0 = new d(1);
    }

    public RecyclerView(Context context, AttributeSet attributeSet) {
        this(context, attributeSet, com.fortid.cryptowallet.R.attr.recyclerViewStyle);
    }

    public static RecyclerView D(View view) {
        if (!(view instanceof ViewGroup)) {
            return null;
        }
        if (view instanceof RecyclerView) {
            return (RecyclerView) view;
        }
        ViewGroup viewGroup = (ViewGroup) view;
        int childCount = viewGroup.getChildCount();
        for (int i2 = 0; i2 < childCount; i2++) {
            RecyclerView recyclerViewD = D(viewGroup.getChildAt(i2));
            if (recyclerViewD != null) {
                return recyclerViewD;
            }
        }
        return null;
    }

    public static a0 I(View view) {
        if (view == null) {
            return null;
        }
        return ((M) view.getLayoutParams()).f671a;
    }

    private C0019k getScrollingChildHelper() {
        if (this.f1559l0 == null) {
            this.f1559l0 = new C0019k(this);
        }
        return this.f1559l0;
    }

    public static void j(a0 a0Var) {
        WeakReference weakReference = a0Var.b;
        if (weakReference != null) {
            View view = (View) weakReference.get();
            while (view != null) {
                if (view == a0Var.f706a) {
                    return;
                }
                Object parent = view.getParent();
                view = parent instanceof View ? (View) parent : null;
            }
            a0Var.b = null;
        }
    }

    public final View A(View view) {
        ViewParent parent = view.getParent();
        while (parent != null && parent != this && (parent instanceof View)) {
            view = parent;
            parent = view.getParent();
        }
        if (parent == this) {
            return view;
        }
        return null;
    }

    /* JADX WARN: Code duplicated, block: B:23:0x005e A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:27:0x0061 A[SYNTHETIC] */
    public final boolean B(MotionEvent motionEvent) {
        int action = motionEvent.getAction();
        ArrayList arrayList = this.f1562n;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            C0046m c0046m = (C0046m) arrayList.get(i2);
            int i3 = c0046m.f817v;
            if (i3 == 1) {
                boolean zD = c0046m.d(motionEvent.getX(), motionEvent.getY());
                boolean zC = c0046m.c(motionEvent.getX(), motionEvent.getY());
                if (motionEvent.getAction() == 0 && (zD || zC)) {
                    if (zC) {
                        c0046m.f818w = 1;
                        c0046m.f811p = (int) motionEvent.getX();
                    } else if (zD) {
                        c0046m.f818w = 2;
                        c0046m.f808m = (int) motionEvent.getY();
                    }
                    c0046m.f(2);
                    if (action != 3) {
                        this.f1564o = c0046m;
                        return true;
                    }
                }
            } else if (i3 != 2) {
                continue;
            } else if (action != 3) {
                this.f1564o = c0046m;
                return true;
            }
        }
        return false;
    }

    public final void C(int[] iArr) {
        int iF = this.f1547e.f();
        if (iF == 0) {
            iArr[0] = -1;
            iArr[1] = -1;
            return;
        }
        int i2 = Integer.MAX_VALUE;
        int i3 = Integer.MIN_VALUE;
        for (int i4 = 0; i4 < iF; i4++) {
            a0 a0VarI = I(this.f1547e.e(i4));
            if (!a0VarI.p()) {
                int iB = a0VarI.b();
                if (iB < i2) {
                    i2 = iB;
                }
                if (iB > i3) {
                    i3 = iB;
                }
            }
        }
        iArr[0] = i2;
        iArr[1] = i3;
    }

    public final a0 E(int i2) {
        a0 a0Var = null;
        if (this.f1578y) {
            return null;
        }
        int iM = this.f1547e.m();
        for (int i3 = 0; i3 < iM; i3++) {
            a0 a0VarI = I(this.f1547e.l(i3));
            if (a0VarI != null && !a0VarI.i() && F(a0VarI) == i2) {
                if (!((ArrayList) this.f1547e.f461d).contains(a0VarI.f706a)) {
                    return a0VarI;
                }
                a0Var = a0VarI;
            }
        }
        return a0Var;
    }

    public final int F(a0 a0Var) {
        if (a0Var.d(524) || !a0Var.f()) {
            return -1;
        }
        C0035b c0035b = this.f1545d;
        int i2 = a0Var.f707c;
        ArrayList arrayList = c0035b.b;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            C0034a c0034a = (C0034a) arrayList.get(i3);
            int i4 = c0034a.f703a;
            if (i4 != 1) {
                if (i4 == 2) {
                    int i5 = c0034a.b;
                    if (i5 <= i2) {
                        int i6 = c0034a.f704c;
                        if (i5 + i6 > i2) {
                            return -1;
                        }
                        i2 -= i6;
                    } else {
                        continue;
                    }
                } else if (i4 == 8) {
                    int i7 = c0034a.b;
                    if (i7 == i2) {
                        i2 = c0034a.f704c;
                    } else {
                        if (i7 < i2) {
                            i2--;
                        }
                        if (c0034a.f704c <= i2) {
                            i2++;
                        }
                    }
                }
            } else if (c0034a.b <= i2) {
                i2 += c0034a.f704c;
            }
        }
        return i2;
    }

    public final long G(a0 a0Var) {
        return this.f1556k.b ? a0Var.f709e : a0Var.f707c;
    }

    public final a0 H(View view) {
        ViewParent parent = view.getParent();
        if (parent == null || parent == this) {
            return I(view);
        }
        throw new IllegalArgumentException("View " + view + " is not a direct child of " + this);
    }

    public final Rect J(View view) {
        M m2 = (M) view.getLayoutParams();
        boolean z2 = m2.f672c;
        Rect rect = m2.b;
        if (!z2) {
            return rect;
        }
        if (this.f1544c0.g && (m2.f671a.l() || m2.f671a.g())) {
            return rect;
        }
        rect.set(0, 0, 0, 0);
        ArrayList arrayList = this.f1560m;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            Rect rect2 = this.f1550h;
            rect2.set(0, 0, 0, 0);
            ((I) arrayList.get(i2)).getClass();
            ((M) view.getLayoutParams()).f671a.getClass();
            rect2.set(0, 0, 0, 0);
            rect.left += rect2.left;
            rect.top += rect2.top;
            rect.right += rect2.right;
            rect.bottom += rect2.bottom;
        }
        m2.f672c = false;
        return rect;
    }

    public final boolean K() {
        return !this.f1570r || this.f1578y || this.f1545d.f();
    }

    public final boolean L() {
        return this.f1518A > 0;
    }

    public final void M(int i2) {
        if (this.f1558l == null) {
            return;
        }
        setScrollState(2);
        this.f1558l.n0(i2);
        awakenScrollBars();
    }

    public final void N() {
        int iM = this.f1547e.m();
        for (int i2 = 0; i2 < iM; i2++) {
            ((M) this.f1547e.l(i2).getLayoutParams()).f672c = true;
        }
        ArrayList arrayList = this.b.f679c;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            M m2 = (M) ((a0) arrayList.get(i3)).f706a.getLayoutParams();
            if (m2 != null) {
                m2.f672c = true;
            }
        }
    }

    public final void O(int i2, int i3, boolean z2) {
        int i4 = i2 + i3;
        int iM = this.f1547e.m();
        for (int i5 = 0; i5 < iM; i5++) {
            a0 a0VarI = I(this.f1547e.l(i5));
            if (a0VarI != null && !a0VarI.p()) {
                int i6 = a0VarI.f707c;
                X x2 = this.f1544c0;
                if (i6 >= i4) {
                    a0VarI.m(-i3, z2);
                    x2.f = true;
                } else if (i6 >= i2) {
                    a0VarI.a(8);
                    a0VarI.m(-i3, z2);
                    a0VarI.f707c = i2 - 1;
                    x2.f = true;
                }
            }
        }
        S s2 = this.b;
        ArrayList arrayList = s2.f679c;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            a0 a0Var = (a0) arrayList.get(size);
            if (a0Var != null) {
                int i7 = a0Var.f707c;
                if (i7 >= i4) {
                    a0Var.m(-i3, z2);
                } else if (i7 >= i2) {
                    a0Var.a(8);
                    s2.e(size);
                }
            }
        }
        requestLayout();
    }

    public final void P() {
        this.f1518A++;
    }

    public final void Q(boolean z2) {
        int i2;
        AccessibilityManager accessibilityManager;
        int i3 = this.f1518A - 1;
        this.f1518A = i3;
        if (i3 < 1) {
            this.f1518A = 0;
            if (z2) {
                int i4 = this.f1576w;
                this.f1576w = 0;
                if (i4 != 0 && (accessibilityManager = this.f1577x) != null && accessibilityManager.isEnabled()) {
                    AccessibilityEvent accessibilityEventObtain = AccessibilityEvent.obtain();
                    accessibilityEventObtain.setEventType(2048);
                    accessibilityEventObtain.setContentChangeTypes(i4);
                    sendAccessibilityEventUnchecked(accessibilityEventObtain);
                }
                ArrayList arrayList = this.f1567p0;
                for (int size = arrayList.size() - 1; size >= 0; size--) {
                    a0 a0Var = (a0) arrayList.get(size);
                    if (a0Var.f706a.getParent() == this && !a0Var.p() && (i2 = a0Var.f719q) != -1) {
                        WeakHashMap weakHashMap = J.f401a;
                        a0Var.f706a.setImportantForAccessibility(i2);
                        a0Var.f719q = -1;
                    }
                }
                arrayList.clear();
            }
        }
    }

    public final void R(MotionEvent motionEvent) {
        int actionIndex = motionEvent.getActionIndex();
        if (motionEvent.getPointerId(actionIndex) == this.f1526J) {
            int i2 = actionIndex == 0 ? 1 : 0;
            this.f1526J = motionEvent.getPointerId(i2);
            int x2 = (int) (motionEvent.getX(i2) + 0.5f);
            this.f1530N = x2;
            this.f1528L = x2;
            int y2 = (int) (motionEvent.getY(i2) + 0.5f);
            this.f1531O = y2;
            this.f1529M = y2;
        }
    }

    public final void S() {
        if (this.f1553i0 || !this.f1566p) {
            return;
        }
        WeakHashMap weakHashMap = J.f401a;
        postOnAnimation(this.f1569q0);
        this.f1553i0 = true;
    }

    public final void T(a0 a0Var, C0022n c0022n) {
        a0Var.f712j &= -8193;
        boolean z2 = this.f1544c0.f692h;
        i iVar = this.f;
        if (z2 && a0Var.l() && !a0Var.i() && !a0Var.p()) {
            ((h) iVar.f24c).d(G(a0Var), a0Var);
        }
        j jVar = (j) iVar.b;
        k0 k0VarA = (k0) jVar.get(a0Var);
        if (k0VarA == null) {
            k0VarA = k0.a();
            jVar.put(a0Var, k0VarA);
        }
        k0VarA.b = c0022n;
        k0VarA.f792a |= 4;
    }

    public final void U(View view, View view2) {
        View view3 = view2 != null ? view2 : view;
        int width = view3.getWidth();
        int height = view3.getHeight();
        Rect rect = this.f1550h;
        rect.set(0, 0, width, height);
        ViewGroup.LayoutParams layoutParams = view3.getLayoutParams();
        if (layoutParams instanceof M) {
            M m2 = (M) layoutParams;
            if (!m2.f672c) {
                int i2 = rect.left;
                Rect rect2 = m2.b;
                rect.left = i2 - rect2.left;
                rect.right += rect2.right;
                rect.top -= rect2.top;
                rect.bottom += rect2.bottom;
            }
        }
        if (view2 != null) {
            offsetDescendantRectToMyCoords(view2, rect);
            offsetRectIntoDescendantCoords(view, rect);
        }
        this.f1558l.k0(this, view, this.f1550h, !this.f1570r, view2 == null);
    }

    public final void V() {
        VelocityTracker velocityTracker = this.f1527K;
        if (velocityTracker != null) {
            velocityTracker.clear();
        }
        boolean zIsFinished = false;
        c0(0);
        EdgeEffect edgeEffect = this.f1521D;
        if (edgeEffect != null) {
            edgeEffect.onRelease();
            zIsFinished = this.f1521D.isFinished();
        }
        EdgeEffect edgeEffect2 = this.f1522E;
        if (edgeEffect2 != null) {
            edgeEffect2.onRelease();
            zIsFinished |= this.f1522E.isFinished();
        }
        EdgeEffect edgeEffect3 = this.F;
        if (edgeEffect3 != null) {
            edgeEffect3.onRelease();
            zIsFinished |= this.F.isFinished();
        }
        EdgeEffect edgeEffect4 = this.f1523G;
        if (edgeEffect4 != null) {
            edgeEffect4.onRelease();
            zIsFinished |= this.f1523G.isFinished();
        }
        if (zIsFinished) {
            WeakHashMap weakHashMap = J.f401a;
            postInvalidateOnAnimation();
        }
    }

    /* JADX WARN: Code duplicated, block: B:31:0x00d4  */
    /* JADX WARN: Code duplicated, block: B:33:0x00eb  */
    /* JADX WARN: Code duplicated, block: B:35:0x00ef  */
    /* JADX WARN: Code duplicated, block: B:36:0x0106 A[DONT_INVERT, PHI: r4
      0x0106: PHI (r4v10 boolean) = (r4v8 boolean), (r4v11 boolean) binds: [B:34:0x00ed, B:32:0x00e9] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Code duplicated, block: B:37:0x0108  */
    /* JADX WARN: Code duplicated, block: B:41:0x0110  */
    public final boolean W(int i2, int i3, MotionEvent motionEvent) {
        int i4;
        int i5;
        int i6;
        int i7;
        boolean z2;
        m();
        D d2 = this.f1556k;
        int[] iArr = this.f1565o0;
        if (d2 != null) {
            iArr[0] = 0;
            iArr[1] = 0;
            X(i2, i3, iArr);
            int i8 = iArr[0];
            int i9 = iArr[1];
            i4 = i8;
            i5 = i9;
            i6 = i2 - i8;
            i7 = i3 - i9;
        } else {
            i4 = 0;
            i5 = 0;
            i6 = 0;
            i7 = 0;
        }
        if (!this.f1560m.isEmpty()) {
            invalidate();
        }
        iArr[0] = 0;
        iArr[1] = 0;
        s(i4, i5, i6, i7, this.f1561m0, 0, iArr);
        int i10 = iArr[0];
        int i11 = i6 - i10;
        int i12 = iArr[1];
        int i13 = i7 - i12;
        boolean z3 = (i10 == 0 && i12 == 0) ? false : true;
        int i14 = this.f1530N;
        int[] iArr2 = this.f1561m0;
        int i15 = iArr2[0];
        this.f1530N = i14 - i15;
        int i16 = this.f1531O;
        int i17 = iArr2[1];
        this.f1531O = i16 - i17;
        int[] iArr3 = this.f1563n0;
        iArr3[0] = iArr3[0] + i15;
        iArr3[1] = iArr3[1] + i17;
        if (getOverScrollMode() != 2) {
            if (motionEvent != null && (motionEvent.getSource() & 8194) != 8194) {
                float x2 = motionEvent.getX();
                float f = i11;
                float y2 = motionEvent.getY();
                float f2 = i13;
                if (f < 0.0f) {
                    v();
                    b.a(this.f1521D, (-f) / getWidth(), 1.0f - (y2 / getHeight()));
                } else {
                    if (f > 0.0f) {
                        w();
                        b.a(this.F, f / getWidth(), y2 / getHeight());
                    } else {
                        z2 = false;
                    }
                    if (f2 < 0.0f) {
                        x();
                        b.a(this.f1522E, (-f2) / getHeight(), x2 / getWidth());
                    } else if (f2 > 0.0f) {
                        u();
                        b.a(this.f1523G, f2 / getHeight(), 1.0f - (x2 / getWidth()));
                    } else if (z2 || f != 0.0f || f2 != 0.0f) {
                        WeakHashMap weakHashMap = J.f401a;
                        postInvalidateOnAnimation();
                    }
                    z2 = true;
                    if (z2) {
                        WeakHashMap weakHashMap2 = J.f401a;
                        postInvalidateOnAnimation();
                    } else {
                        WeakHashMap weakHashMap3 = J.f401a;
                        postInvalidateOnAnimation();
                    }
                }
                z2 = true;
                if (f2 < 0.0f) {
                    x();
                    b.a(this.f1522E, (-f2) / getHeight(), x2 / getWidth());
                } else if (f2 > 0.0f) {
                    u();
                    b.a(this.f1523G, f2 / getHeight(), 1.0f - (x2 / getWidth()));
                } else if (z2) {
                    WeakHashMap weakHashMap4 = J.f401a;
                    postInvalidateOnAnimation();
                } else {
                    WeakHashMap weakHashMap5 = J.f401a;
                    postInvalidateOnAnimation();
                }
                z2 = true;
                if (z2) {
                    WeakHashMap weakHashMap6 = J.f401a;
                    postInvalidateOnAnimation();
                } else {
                    WeakHashMap weakHashMap7 = J.f401a;
                    postInvalidateOnAnimation();
                }
            }
            l(i2, i3);
        }
        if (i4 != 0 || i5 != 0) {
            t(i4, i5);
        }
        if (!awakenScrollBars()) {
            invalidate();
        }
        return (!z3 && i4 == 0 && i5 == 0) ? false : true;
    }

    public final void X(int i2, int i3, int[] iArr) {
        a0 a0Var;
        C0018j c0018j = this.f1547e;
        a0();
        P();
        int i4 = G.h.f175a;
        Trace.beginSection("RV Scroll");
        X x2 = this.f1544c0;
        z(x2);
        S s2 = this.b;
        int iM0 = i2 != 0 ? this.f1558l.m0(i2, s2, x2) : 0;
        int iO0 = i3 != 0 ? this.f1558l.o0(i3, s2, x2) : 0;
        Trace.endSection();
        int iF = c0018j.f();
        for (int i5 = 0; i5 < iF; i5++) {
            View viewE = c0018j.e(i5);
            a0 a0VarH = H(viewE);
            if (a0VarH != null && (a0Var = a0VarH.f711i) != null) {
                int left = viewE.getLeft();
                int top = viewE.getTop();
                View view = a0Var.f706a;
                if (left != view.getLeft() || top != view.getTop()) {
                    view.layout(left, top, view.getWidth() + left, view.getHeight() + top);
                }
            }
        }
        Q(true);
        b0(false);
        if (iArr != null) {
            iArr[0] = iM0;
            iArr[1] = iO0;
        }
    }

    public final void Y(int i2) {
        C0056x c0056x;
        if (this.f1574u) {
            return;
        }
        setScrollState(0);
        Z z2 = this.f1539W;
        z2.g.removeCallbacks(z2);
        z2.f700c.abortAnimation();
        L l2 = this.f1558l;
        if (l2 != null && (c0056x = l2.f662e) != null) {
            c0056x.i();
        }
        L l3 = this.f1558l;
        if (l3 == null) {
            Log.e("RecyclerView", "Cannot scroll to position a LayoutManager set. Call setLayoutManager with a non-null argument.");
        } else {
            l3.n0(i2);
            awakenScrollBars();
        }
    }

    public final void Z(int i2, int i3, boolean z2) {
        L l2 = this.f1558l;
        if (l2 == null) {
            Log.e("RecyclerView", "Cannot smooth scroll without a LayoutManager set. Call setLayoutManager with a non-null argument.");
            return;
        }
        if (this.f1574u) {
            return;
        }
        if (!l2.d()) {
            i2 = 0;
        }
        if (!this.f1558l.e()) {
            i3 = 0;
        }
        if (i2 == 0 && i3 == 0) {
            return;
        }
        if (z2) {
            int i4 = i2 != 0 ? 1 : 0;
            if (i3 != 0) {
                i4 |= 2;
            }
            getScrollingChildHelper().g(i4, 1);
        }
        this.f1539W.b(i2, i3, Integer.MIN_VALUE, null);
    }

    public final void a0() {
        int i2 = this.f1572s + 1;
        this.f1572s = i2;
        if (i2 != 1 || this.f1574u) {
            return;
        }
        this.f1573t = false;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void addFocusables(ArrayList arrayList, int i2, int i3) {
        L l2 = this.f1558l;
        if (l2 != null) {
            l2.getClass();
        }
        super.addFocusables(arrayList, i2, i3);
    }

    public final void b0(boolean z2) {
        if (this.f1572s < 1) {
            this.f1572s = 1;
        }
        if (!z2 && !this.f1574u) {
            this.f1573t = false;
        }
        if (this.f1572s == 1) {
            if (z2 && this.f1573t && !this.f1574u && this.f1558l != null && this.f1556k != null) {
                o();
            }
            if (!this.f1574u) {
                this.f1573t = false;
            }
        }
        this.f1572s--;
    }

    public final void c0(int i2) {
        getScrollingChildHelper().h(i2);
    }

    @Override // android.view.ViewGroup
    public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return (layoutParams instanceof M) && this.f1558l.f((M) layoutParams);
    }

    @Override // android.view.View
    public final int computeHorizontalScrollExtent() {
        L l2 = this.f1558l;
        if (l2 != null && l2.d()) {
            return this.f1558l.j(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final int computeHorizontalScrollOffset() {
        L l2 = this.f1558l;
        if (l2 != null && l2.d()) {
            return this.f1558l.k(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final int computeHorizontalScrollRange() {
        L l2 = this.f1558l;
        if (l2 != null && l2.d()) {
            return this.f1558l.l(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final int computeVerticalScrollExtent() {
        L l2 = this.f1558l;
        if (l2 != null && l2.e()) {
            return this.f1558l.m(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final int computeVerticalScrollOffset() {
        L l2 = this.f1558l;
        if (l2 != null && l2.e()) {
            return this.f1558l.n(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final int computeVerticalScrollRange() {
        L l2 = this.f1558l;
        if (l2 != null && l2.e()) {
            return this.f1558l.o(this.f1544c0);
        }
        return 0;
    }

    @Override // android.view.View
    public final boolean dispatchNestedFling(float f, float f2, boolean z2) {
        return getScrollingChildHelper().a(f, f2, z2);
    }

    @Override // android.view.View
    public final boolean dispatchNestedPreFling(float f, float f2) {
        return getScrollingChildHelper().b(f, f2);
    }

    @Override // android.view.View
    public final boolean dispatchNestedPreScroll(int i2, int i3, int[] iArr, int[] iArr2) {
        return getScrollingChildHelper().c(i2, i3, 0, iArr, iArr2);
    }

    @Override // android.view.View
    public final boolean dispatchNestedScroll(int i2, int i3, int i4, int i5, int[] iArr) {
        return getScrollingChildHelper().d(i2, i3, i4, i5, iArr, 0, null);
    }

    @Override // android.view.View
    public final boolean dispatchPopulateAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        onPopulateAccessibilityEvent(accessibilityEvent);
        return true;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchRestoreInstanceState(SparseArray sparseArray) {
        dispatchThawSelfOnly(sparseArray);
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchSaveInstanceState(SparseArray sparseArray) {
        dispatchFreezeSelfOnly(sparseArray);
    }

    @Override // android.view.View
    public final void draw(Canvas canvas) {
        boolean z2;
        super.draw(canvas);
        ArrayList arrayList = this.f1560m;
        int size = arrayList.size();
        boolean z3 = false;
        for (int i2 = 0; i2 < size; i2++) {
            ((I) arrayList.get(i2)).b(canvas, this);
        }
        EdgeEffect edgeEffect = this.f1521D;
        if (edgeEffect == null || edgeEffect.isFinished()) {
            z2 = false;
        } else {
            int iSave = canvas.save();
            int paddingBottom = this.g ? getPaddingBottom() : 0;
            canvas.rotate(270.0f);
            canvas.translate((-getHeight()) + paddingBottom, 0.0f);
            EdgeEffect edgeEffect2 = this.f1521D;
            z2 = edgeEffect2 != null && edgeEffect2.draw(canvas);
            canvas.restoreToCount(iSave);
        }
        EdgeEffect edgeEffect3 = this.f1522E;
        if (edgeEffect3 != null && !edgeEffect3.isFinished()) {
            int iSave2 = canvas.save();
            if (this.g) {
                canvas.translate(getPaddingLeft(), getPaddingTop());
            }
            EdgeEffect edgeEffect4 = this.f1522E;
            z2 |= edgeEffect4 != null && edgeEffect4.draw(canvas);
            canvas.restoreToCount(iSave2);
        }
        EdgeEffect edgeEffect5 = this.F;
        if (edgeEffect5 != null && !edgeEffect5.isFinished()) {
            int iSave3 = canvas.save();
            int width = getWidth();
            int paddingTop = this.g ? getPaddingTop() : 0;
            canvas.rotate(90.0f);
            canvas.translate(-paddingTop, -width);
            EdgeEffect edgeEffect6 = this.F;
            z2 |= edgeEffect6 != null && edgeEffect6.draw(canvas);
            canvas.restoreToCount(iSave3);
        }
        EdgeEffect edgeEffect7 = this.f1523G;
        if (edgeEffect7 != null && !edgeEffect7.isFinished()) {
            int iSave4 = canvas.save();
            canvas.rotate(180.0f);
            if (this.g) {
                canvas.translate(getPaddingRight() + (-getWidth()), getPaddingBottom() + (-getHeight()));
            } else {
                canvas.translate(-getWidth(), -getHeight());
            }
            EdgeEffect edgeEffect8 = this.f1523G;
            if (edgeEffect8 != null && edgeEffect8.draw(canvas)) {
                z3 = true;
            }
            z2 |= z3;
            canvas.restoreToCount(iSave4);
        }
        if ((z2 || this.f1524H == null || arrayList.size() <= 0 || !this.f1524H.f()) ? z2 : true) {
            WeakHashMap weakHashMap = J.f401a;
            postInvalidateOnAnimation();
        }
    }

    @Override // android.view.ViewGroup
    public final boolean drawChild(Canvas canvas, View view, long j2) {
        return super.drawChild(canvas, view, j2);
    }

    public final void f(a0 a0Var) {
        View view = a0Var.f706a;
        boolean z2 = view.getParent() == this;
        this.b.j(H(view));
        if (a0Var.k()) {
            this.f1547e.b(view, -1, view.getLayoutParams(), true);
            return;
        }
        if (!z2) {
            this.f1547e.a(view, -1, true);
            return;
        }
        C0018j c0018j = this.f1547e;
        int iIndexOfChild = ((C) c0018j.b).f649a.indexOfChild(view);
        if (iIndexOfChild >= 0) {
            ((C0036c) c0018j.f460c).h(iIndexOfChild);
            c0018j.o(view);
        } else {
            throw new IllegalArgumentException("view is not a child, cannot hide " + view);
        }
    }

    /* JADX WARN: Code duplicated, block: B:135:0x0195  */
    /* JADX WARN: Code duplicated, block: B:24:0x004c  */
    @Override // android.view.ViewGroup, android.view.ViewParent
    public final View focusSearch(View view, int i2) {
        View viewS;
        int i3;
        byte b;
        boolean z2;
        this.f1558l.getClass();
        boolean z3 = true;
        boolean z4 = (this.f1556k == null || this.f1558l == null || L() || this.f1574u) ? false : true;
        FocusFinder focusFinder = FocusFinder.getInstance();
        X x2 = this.f1544c0;
        S s2 = this.b;
        if (z4 && (i2 == 2 || i2 == 1)) {
            if (this.f1558l.e()) {
                if (focusFinder.findNextFocus(this, view, i2 == 2 ? 130 : 33) == null) {
                    z2 = true;
                } else {
                    z2 = false;
                }
            } else {
                z2 = false;
            }
            if (!z2 && this.f1558l.d()) {
                z2 = focusFinder.findNextFocus(this, view, (this.f1558l.C() == 1) ^ (i2 == 2) ? 66 : 17) == null;
            }
            if (z2) {
                m();
                if (A(view) == null) {
                    return null;
                }
                a0();
                this.f1558l.S(view, i2, s2, x2);
                b0(false);
            }
            viewS = focusFinder.findNextFocus(this, view, i2);
        } else {
            View viewFindNextFocus = focusFinder.findNextFocus(this, view, i2);
            if (viewFindNextFocus == null && z4) {
                m();
                if (A(view) == null) {
                    return null;
                }
                a0();
                viewS = this.f1558l.S(view, i2, s2, x2);
                b0(false);
            } else {
                viewS = viewFindNextFocus;
            }
        }
        if (viewS != null && !viewS.hasFocusable()) {
            if (getFocusedChild() == null) {
                return super.focusSearch(view, i2);
            }
            U(viewS, null);
            return view;
        }
        if (viewS == null || viewS == this) {
            z3 = false;
        } else if (A(viewS) == null) {
            z3 = false;
        } else if (view != null && A(view) != null) {
            int width = view.getWidth();
            int height = view.getHeight();
            Rect rect = this.f1550h;
            rect.set(0, 0, width, height);
            int width2 = viewS.getWidth();
            int height2 = viewS.getHeight();
            Rect rect2 = this.f1552i;
            rect2.set(0, 0, width2, height2);
            offsetDescendantRectToMyCoords(view, rect);
            offsetDescendantRectToMyCoords(viewS, rect2);
            int i4 = this.f1558l.C() == 1 ? -1 : 1;
            int i5 = rect.left;
            int i6 = rect2.left;
            if ((i5 < i6 || rect.right <= i6) && rect.right < rect2.right) {
                i3 = 1;
            } else {
                int i7 = rect.right;
                int i8 = rect2.right;
                i3 = ((i7 > i8 || i5 >= i8) && i5 > i6) ? -1 : 0;
            }
            int i9 = rect.top;
            int i10 = rect2.top;
            if ((i9 < i10 || rect.bottom <= i10) && rect.bottom < rect2.bottom) {
                b = 1;
            } else {
                int i11 = rect.bottom;
                int i12 = rect2.bottom;
                b = ((i11 > i12 || i9 >= i12) && i9 > i10) ? (byte) -1 : (byte) 0;
            }
            if (i2 != 1) {
                if (i2 != 2) {
                    if (i2 != 17) {
                        if (i2 != 33) {
                            if (i2 != 66) {
                                if (i2 != 130) {
                                    throw new IllegalArgumentException("Invalid direction: " + i2 + y());
                                }
                                if (b <= 0) {
                                    z3 = false;
                                }
                            } else if (i3 <= 0) {
                                z3 = false;
                            }
                        } else if (b >= 0) {
                            z3 = false;
                        }
                    } else if (i3 >= 0) {
                        z3 = false;
                    }
                } else if (b <= 0 && (b != 0 || i3 * i4 < 0)) {
                    z3 = false;
                }
            } else if (b >= 0 && (b != 0 || i3 * i4 > 0)) {
                z3 = false;
            }
        }
        return z3 ? viewS : super.focusSearch(view, i2);
    }

    public final void g(I i2) {
        L l2 = this.f1558l;
        if (l2 != null) {
            l2.c("Cannot add item decoration during a scroll  or layout");
        }
        ArrayList arrayList = this.f1560m;
        if (arrayList.isEmpty()) {
            setWillNotDraw(false);
        }
        arrayList.add(i2);
        N();
        requestLayout();
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateDefaultLayoutParams() {
        L l2 = this.f1558l;
        if (l2 != null) {
            return l2.r();
        }
        throw new IllegalStateException("RecyclerView has no LayoutManager" + y());
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        L l2 = this.f1558l;
        if (l2 != null) {
            return l2.s(getContext(), attributeSet);
        }
        throw new IllegalStateException("RecyclerView has no LayoutManager" + y());
    }

    @Override // android.view.ViewGroup, android.view.View
    public CharSequence getAccessibilityClassName() {
        return "androidx.recyclerview.widget.RecyclerView";
    }

    public D getAdapter() {
        return this.f1556k;
    }

    @Override // android.view.View
    public int getBaseline() {
        L l2 = this.f1558l;
        if (l2 == null) {
            return super.getBaseline();
        }
        l2.getClass();
        return -1;
    }

    @Override // android.view.ViewGroup
    public final int getChildDrawingOrder(int i2, int i3) {
        return super.getChildDrawingOrder(i2, i3);
    }

    @Override // android.view.ViewGroup
    public boolean getClipToPadding() {
        return this.g;
    }

    public c0 getCompatAccessibilityDelegate() {
        return this.f1555j0;
    }

    public G getEdgeEffectFactory() {
        return this.f1520C;
    }

    public H getItemAnimator() {
        return this.f1524H;
    }

    public int getItemDecorationCount() {
        return this.f1560m.size();
    }

    public L getLayoutManager() {
        return this.f1558l;
    }

    public int getMaxFlingVelocity() {
        return this.f1535S;
    }

    public int getMinFlingVelocity() {
        return this.f1534R;
    }

    public long getNanoTime() {
        return System.nanoTime();
    }

    public N getOnFlingListener() {
        return this.f1533Q;
    }

    public boolean getPreserveFocusAfterLayout() {
        return this.f1538V;
    }

    public Q getRecycledViewPool() {
        return this.b.c();
    }

    public int getScrollState() {
        return this.f1525I;
    }

    public final void h(O o2) {
        if (this.f1548e0 == null) {
            this.f1548e0 = new ArrayList();
        }
        this.f1548e0.add(o2);
    }

    @Override // android.view.View
    public final boolean hasNestedScrollingParent() {
        return getScrollingChildHelper().f(0);
    }

    public final void i(String str) {
        if (L()) {
            if (str != null) {
                throw new IllegalStateException(str);
            }
            throw new IllegalStateException("Cannot call this method while RecyclerView is computing a layout or scrolling" + y());
        }
        if (this.f1519B > 0) {
            Log.w("RecyclerView", "Cannot call this method in a scroll callback. Scroll callbacks mightbe run during a measure & layout pass where you cannot change theRecyclerView data. Any method call that might change the structureof the RecyclerView or the adapter contents should be postponed tothe next frame.", new IllegalStateException("" + y()));
        }
    }

    @Override // android.view.View
    public final boolean isAttachedToWindow() {
        return this.f1566p;
    }

    @Override // android.view.ViewGroup
    public final boolean isLayoutSuppressed() {
        return this.f1574u;
    }

    @Override // android.view.View
    public final boolean isNestedScrollingEnabled() {
        return getScrollingChildHelper().f465d;
    }

    public final void k() {
        int iM = this.f1547e.m();
        for (int i2 = 0; i2 < iM; i2++) {
            a0 a0VarI = I(this.f1547e.l(i2));
            if (!a0VarI.p()) {
                a0VarI.f708d = -1;
                a0VarI.g = -1;
            }
        }
        S s2 = this.b;
        ArrayList arrayList = s2.f679c;
        int size = arrayList.size();
        for (int i3 = 0; i3 < size; i3++) {
            a0 a0Var = (a0) arrayList.get(i3);
            a0Var.f708d = -1;
            a0Var.g = -1;
        }
        ArrayList arrayList2 = s2.f678a;
        int size2 = arrayList2.size();
        for (int i4 = 0; i4 < size2; i4++) {
            a0 a0Var2 = (a0) arrayList2.get(i4);
            a0Var2.f708d = -1;
            a0Var2.g = -1;
        }
        ArrayList arrayList3 = s2.b;
        if (arrayList3 != null) {
            int size3 = arrayList3.size();
            for (int i5 = 0; i5 < size3; i5++) {
                a0 a0Var3 = (a0) s2.b.get(i5);
                a0Var3.f708d = -1;
                a0Var3.g = -1;
            }
        }
    }

    public final void l(int i2, int i3) {
        boolean zIsFinished;
        EdgeEffect edgeEffect = this.f1521D;
        if (edgeEffect == null || edgeEffect.isFinished() || i2 <= 0) {
            zIsFinished = false;
        } else {
            this.f1521D.onRelease();
            zIsFinished = this.f1521D.isFinished();
        }
        EdgeEffect edgeEffect2 = this.F;
        if (edgeEffect2 != null && !edgeEffect2.isFinished() && i2 < 0) {
            this.F.onRelease();
            zIsFinished |= this.F.isFinished();
        }
        EdgeEffect edgeEffect3 = this.f1522E;
        if (edgeEffect3 != null && !edgeEffect3.isFinished() && i3 > 0) {
            this.f1522E.onRelease();
            zIsFinished |= this.f1522E.isFinished();
        }
        EdgeEffect edgeEffect4 = this.f1523G;
        if (edgeEffect4 != null && !edgeEffect4.isFinished() && i3 < 0) {
            this.f1523G.onRelease();
            zIsFinished |= this.f1523G.isFinished();
        }
        if (zIsFinished) {
            WeakHashMap weakHashMap = J.f401a;
            postInvalidateOnAnimation();
        }
    }

    public final void m() {
        C0035b c0035b = this.f1545d;
        if (!this.f1570r || this.f1578y) {
            int i2 = G.h.f175a;
            Trace.beginSection("RV FullInvalidate");
            o();
            Trace.endSection();
            return;
        }
        if (c0035b.f()) {
            c0035b.getClass();
            if (c0035b.f()) {
                int i3 = G.h.f175a;
                Trace.beginSection("RV FullInvalidate");
                o();
                Trace.endSection();
            }
        }
    }

    public final void n(int i2, int i3) {
        int paddingRight = getPaddingRight() + getPaddingLeft();
        WeakHashMap weakHashMap = J.f401a;
        setMeasuredDimension(L.g(i2, paddingRight, getMinimumWidth()), L.g(i3, getPaddingBottom() + getPaddingTop(), getMinimumHeight()));
    }

    /* JADX WARN: Code duplicated, block: B:155:0x031f  */
    /* JADX WARN: Code duplicated, block: B:174:0x0365  */
    /* JADX WARN: Code duplicated, block: B:176:0x0368  */
    /* JADX WARN: Code duplicated, block: B:182:0x037f  */
    /* JADX WARN: Code duplicated, block: B:184:0x0387  */
    /* JADX WARN: Code duplicated, block: B:186:0x038b  */
    /* JADX WARN: Code duplicated, block: B:189:0x0393  */
    /* JADX WARN: Code duplicated, block: B:192:0x039a  */
    /* JADX WARN: Code duplicated, block: B:195:0x03a4 A[LOOP:4: B:188:0x0391->B:195:0x03a4, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:198:0x03af  */
    /* JADX WARN: Code duplicated, block: B:201:0x03b6  */
    /* JADX WARN: Code duplicated, block: B:204:0x03c0 A[LOOP:5: B:197:0x03ad->B:204:0x03c0, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:206:0x03c5  */
    /* JADX WARN: Code duplicated, block: B:236:0x03a2 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:237:0x03a7 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:238:0x03a7 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:240:0x03c3 A[EDGE_INSN: B:240:0x03c3->B:205:0x03c3 BREAK  A[LOOP:5: B:197:0x03ad->B:204:0x03c0], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:241:0x03be A[SYNTHETIC] */
    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r3v13 */
    /* JADX WARN: Type inference failed for: r3v20 */
    /* JADX WARN: Type inference failed for: r3v21, types: [int] */
    /* JADX WARN: Type inference failed for: r3v24 */
    /* JADX WARN: Type inference failed for: r3v27 */
    /* JADX WARN: Type inference failed for: r3v28 */
    /* JADX WARN: Type inference failed for: r3v29 */
    /* JADX WARN: Type inference failed for: r3v30 */
    /* JADX WARN: Type inference fix 'apply assigned field type' failed
    java.lang.UnsupportedOperationException: ArgType.getObject(), call class: class jadx.core.dex.instructions.args.ArgType$UnknownArg
    	at jadx.core.dex.instructions.args.ArgType.getObject(ArgType.java:596)
    	at jadx.core.dex.attributes.nodes.ClassTypeVarsAttr.getTypeVarsMapFor(ClassTypeVarsAttr.java:35)
    	at jadx.core.dex.nodes.utils.TypeUtils.replaceClassGenerics(TypeUtils.java:177)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.insertExplicitUseCast(FixTypesVisitor.java:397)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryFieldTypeWithNewCasts(FixTypesVisitor.java:359)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.applyFieldType(FixTypesVisitor.java:309)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
     */
    public final void o() {
        long j2;
        a0 a0Var;
        int i2;
        int iB;
        int i3;
        int iMin;
        a0 a0VarE;
        View view;
        a0 a0VarE2;
        View view2;
        int i4;
        View viewFindViewById;
        ArrayList arrayList;
        View view3;
        boolean z2;
        C0022n c0022n;
        ?? r3;
        boolean zG;
        if (this.f1556k == null) {
            Log.e("RecyclerView", "No adapter attached; skipping layout");
            return;
        }
        if (this.f1558l == null) {
            Log.e("RecyclerView", "No layout manager attached; skipping layout");
            return;
        }
        X x2 = this.f1544c0;
        boolean z3 = false;
        x2.f693i = false;
        int i5 = 1;
        if (x2.f690d == 1) {
            p();
            this.f1558l.p0(this);
            q();
        } else {
            C0035b c0035b = this.f1545d;
            if ((c0035b.f722c.isEmpty() || c0035b.b.isEmpty()) && this.f1558l.f669n == getWidth() && this.f1558l.f670o == getHeight()) {
                this.f1558l.p0(this);
            } else {
                this.f1558l.p0(this);
                q();
            }
        }
        x2.a(4);
        a0();
        P();
        x2.f690d = 1;
        boolean z4 = x2.f694j;
        S s2 = this.b;
        i iVar = this.f;
        if (z4) {
            int iF = this.f1547e.f() - 1;
            while (iF >= 0) {
                a0 a0VarI = I(this.f1547e.e(iF));
                if (!a0VarI.p()) {
                    long jG = G(a0VarI);
                    this.f1524H.getClass();
                    C0022n c0022n2 = new C0022n();
                    c0022n2.a(a0VarI);
                    a0 a0Var2 = (a0) ((h) iVar.f24c).b(jG);
                    if (a0Var2 == null || a0Var2.p()) {
                        iVar.d(a0VarI, c0022n2);
                    } else {
                        j jVar = (j) iVar.b;
                        k0 k0Var = (k0) jVar.get(a0Var2);
                        int i6 = (k0Var == null || (k0Var.f792a & i5) == 0) ? 0 : i5;
                        k0 k0Var2 = (k0) jVar.get(a0VarI);
                        int i7 = (k0Var2 == null || (k0Var2.f792a & i5) == 0) ? 0 : i5;
                        if (i6 == 0 || a0Var2 != a0VarI) {
                            C0022n c0022nI = iVar.I(a0Var2, 4);
                            iVar.d(a0VarI, c0022n2);
                            C0022n c0022nI2 = iVar.I(a0VarI, 8);
                            if (c0022nI == null) {
                                int iF2 = this.f1547e.f();
                                for (int i8 = 0; i8 < iF2; i8++) {
                                    a0 a0VarI2 = I(this.f1547e.e(i8));
                                    if (a0VarI2 != a0VarI && G(a0VarI2) == jG) {
                                        D d2 = this.f1556k;
                                        if (d2 == null || !d2.b) {
                                            throw new IllegalStateException("Two different ViewHolders have the same change ID. This might happen due to inconsistent Adapter update events or if the LayoutManager lays out the same View multiple times.\n ViewHolder 1:" + a0VarI2 + " \n View Holder 2:" + a0VarI + y());
                                        }
                                        throw new IllegalStateException("Two different ViewHolders have the same stable ID. Stable IDs in your adapter MUST BE unique and SHOULD NOT change.\n ViewHolder 1:" + a0VarI2 + " \n View Holder 2:" + a0VarI + y());
                                    }
                                }
                                Log.e("RecyclerView", "Problem while matching changed view holders with the newones. The pre-layout information for the change holder " + a0Var2 + " cannot be found but it is necessary for " + a0VarI + y());
                            } else {
                                a0Var2.o(false);
                                if (i6 != 0) {
                                    f(a0Var2);
                                }
                                if (a0Var2 != a0VarI) {
                                    if (i7 != 0) {
                                        f(a0VarI);
                                    }
                                    a0Var2.f710h = a0VarI;
                                    f(a0Var2);
                                    s2.j(a0Var2);
                                    a0VarI.o(false);
                                    a0VarI.f711i = a0Var2;
                                }
                                if (this.f1524H.a(a0Var2, a0VarI, c0022nI, c0022nI2)) {
                                    S();
                                }
                            }
                        } else {
                            iVar.d(a0VarI, c0022n2);
                        }
                    }
                }
                iF--;
                i5 = 1;
            }
            j jVar2 = (j) iVar.b;
            int i9 = jVar2.f2918i - 1;
            while (i9 >= 0) {
                a0 a0Var3 = (a0) jVar2.f(i9);
                k0 k0Var3 = (k0) jVar2.g(i9);
                int i10 = k0Var3.f792a;
                int i11 = i10 & 3;
                C c2 = this.f1571r0;
                if (i11 == 3) {
                    RecyclerView recyclerView = c2.f649a;
                    recyclerView.f1558l.i0(a0Var3.f706a, recyclerView.b);
                    r3 = z3;
                } else if ((i10 & 1) != 0) {
                    C0022n c0022n3 = k0Var3.b;
                    if (c0022n3 == null) {
                        RecyclerView recyclerView2 = c2.f649a;
                        recyclerView2.f1558l.i0(a0Var3.f706a, recyclerView2.b);
                        r3 = z3;
                    } else {
                        c2.g(a0Var3, c0022n3, k0Var3.f793c);
                        r3 = z3;
                    }
                } else if ((i10 & 14) == 14) {
                    c2.f(a0Var3, k0Var3.b, k0Var3.f793c);
                    r3 = z3;
                } else {
                    if ((i10 & 12) == 12) {
                        C0022n c0022n4 = k0Var3.b;
                        C0022n c0022n5 = k0Var3.f793c;
                        c2.getClass();
                        a0Var3.o(z3);
                        RecyclerView recyclerView3 = c2.f649a;
                        if (!recyclerView3.f1578y) {
                            C0043j c0043j = (C0043j) recyclerView3.f1524H;
                            c0043j.getClass();
                            int i12 = c0022n4.f467a;
                            int i13 = c0022n5.f467a;
                            if (i12 == i13 && c0022n4.b == c0022n5.b) {
                                c0043j.c(a0Var3);
                                zG = false;
                            } else {
                                zG = c0043j.g(a0Var3, i12, c0022n4.b, i13, c0022n5.b);
                            }
                            if (zG) {
                                recyclerView3.S();
                            }
                        } else if (recyclerView3.f1524H.a(a0Var3, a0Var3, c0022n4, c0022n5)) {
                            recyclerView3.S();
                        }
                        r3 = 0;
                    } else {
                        if ((i10 & 4) != 0) {
                            c0022n = null;
                            c2.g(a0Var3, k0Var3.b, null);
                        } else {
                            c0022n = null;
                            if ((i10 & 8) != 0) {
                                c2.f(a0Var3, k0Var3.b, k0Var3.f793c);
                            }
                        }
                        r3 = 0;
                    }
                    k0Var3.f792a = r3;
                    k0Var3.b = c0022n;
                    k0Var3.f793c = c0022n;
                    k0.f791d.c(k0Var3);
                    i9--;
                    z3 = false;
                }
                c0022n = null;
                k0Var3.f792a = r3;
                k0Var3.b = c0022n;
                k0Var3.f793c = c0022n;
                k0.f791d.c(k0Var3);
                i9--;
                z3 = false;
            }
        }
        View view4 = null;
        this.f1558l.h0(s2);
        x2.b = x2.f691e;
        this.f1578y = false;
        this.f1579z = false;
        x2.f694j = false;
        x2.f695k = false;
        this.f1558l.f = false;
        ArrayList arrayList2 = s2.b;
        if (arrayList2 != null) {
            arrayList2.clear();
        }
        L l2 = this.f1558l;
        if (l2.f666k) {
            l2.f665j = 0;
            l2.f666k = false;
            s2.k();
        }
        this.f1558l.c0(x2);
        Q(true);
        b0(false);
        ((j) iVar.b).clear();
        ((h) iVar.f24c).a();
        int[] iArr = this.f1557k0;
        int i14 = iArr[0];
        int i15 = iArr[1];
        C(iArr);
        if ((iArr[0] == i14 && iArr[1] == i15) ? false : true) {
            t(0, 0);
        }
        if (this.f1538V && this.f1556k != null && hasFocus() && getDescendantFocusability() != 393216 && (getDescendantFocusability() != 131072 || !isFocused())) {
            if (isFocused()) {
                j2 = x2.f697m;
                if (j2 == -1) {
                    a0Var = null;
                } else {
                    a0Var = null;
                }
                if (a0Var != null) {
                    arrayList = (ArrayList) this.f1547e.f461d;
                    view3 = a0Var.f706a;
                    if (!arrayList.contains(view3)) {
                        if (this.f1547e.f() > 0) {
                            int i16 = x2.f696l;
                            if (i16 != -1) {
                            }
                            iB = x2.b();
                            i3 = i2;
                            while (true) {
                                if (i3 < iB) {
                                    a0VarE2 = E(i3);
                                    if (a0VarE2 != null) {
                                        view2 = a0VarE2.f706a;
                                        if (view2.hasFocusable()) {
                                            view4 = view2;
                                        } else {
                                            i3++;
                                        }
                                    }
                                }
                                for (iMin = Math.min(iB, i2) - 1; iMin >= 0; iMin--) {
                                    a0VarE = E(iMin);
                                    if (a0VarE == null) {
                                        break;
                                        break;
                                    }
                                    view = a0VarE.f706a;
                                    if (view.hasFocusable()) {
                                        view4 = view;
                                        break;
                                    }
                                }
                            }
                        }
                    } else if (this.f1547e.f() > 0) {
                        int i17 = x2.f696l;
                        if (i17 != -1) {
                        }
                        iB = x2.b();
                        i3 = i2;
                        while (true) {
                            if (i3 < iB) {
                                a0VarE2 = E(i3);
                                if (a0VarE2 != null) {
                                    view2 = a0VarE2.f706a;
                                    if (view2.hasFocusable()) {
                                        view4 = view2;
                                    } else {
                                        i3++;
                                    }
                                }
                            }
                            while (iMin >= 0) {
                                a0VarE = E(iMin);
                                if (a0VarE == null) {
                                    break;
                                    break;
                                }
                                view = a0VarE.f706a;
                                if (view.hasFocusable()) {
                                    view4 = view;
                                    break;
                                }
                            }
                        }
                    }
                } else if (this.f1547e.f() > 0) {
                    int i18 = x2.f696l;
                    if (i18 != -1) {
                    }
                    iB = x2.b();
                    i3 = i2;
                    while (true) {
                        if (i3 < iB) {
                            a0VarE2 = E(i3);
                            if (a0VarE2 != null) {
                                view2 = a0VarE2.f706a;
                                if (view2.hasFocusable()) {
                                    view4 = view2;
                                } else {
                                    i3++;
                                }
                            }
                        }
                        while (iMin >= 0) {
                            a0VarE = E(iMin);
                            if (a0VarE == null) {
                                break;
                                break;
                            }
                            view = a0VarE.f706a;
                            if (view.hasFocusable()) {
                                view4 = view;
                                break;
                            }
                        }
                    }
                }
                if (view4 != null) {
                    i4 = x2.f698n;
                    if (i4 != -1) {
                        view4 = viewFindViewById;
                    }
                    view4.requestFocus();
                }
            } else if (((ArrayList) this.f1547e.f461d).contains(getFocusedChild())) {
                j2 = x2.f697m;
                if (j2 == -1 && (z2 = this.f1556k.b) && z2) {
                    int iM = this.f1547e.m();
                    a0Var = null;
                    for (int i19 = 0; i19 < iM; i19++) {
                        a0 a0VarI3 = I(this.f1547e.l(i19));
                        if (a0VarI3 != null && !a0VarI3.i() && a0VarI3.f709e == j2) {
                            if (!((ArrayList) this.f1547e.f461d).contains(a0VarI3.f706a)) {
                                a0Var = a0VarI3;
                                break;
                            }
                            a0Var = a0VarI3;
                        }
                    }
                } else {
                    a0Var = null;
                }
                if (a0Var != null) {
                    arrayList = (ArrayList) this.f1547e.f461d;
                    view3 = a0Var.f706a;
                    if (!arrayList.contains(view3) && view3.hasFocusable()) {
                        view4 = view3;
                    } else if (this.f1547e.f() > 0) {
                        int i110 = x2.f696l;
                        i2 = i110 != -1 ? i110 : 0;
                        iB = x2.b();
                        i3 = i2;
                        while (true) {
                            if (i3 < iB) {
                                a0VarE2 = E(i3);
                                if (a0VarE2 != null) {
                                    view2 = a0VarE2.f706a;
                                    if (view2.hasFocusable()) {
                                        view4 = view2;
                                    } else {
                                        i3++;
                                    }
                                }
                            }
                            while (iMin >= 0) {
                                a0VarE = E(iMin);
                                if (a0VarE == null) {
                                    break;
                                }
                                view = a0VarE.f706a;
                                if (view.hasFocusable()) {
                                    view4 = view;
                                    break;
                                }
                            }
                        }
                    }
                } else if (this.f1547e.f() > 0) {
                    int i111 = x2.f696l;
                    if (i111 != -1) {
                    }
                    iB = x2.b();
                    i3 = i2;
                    while (true) {
                        if (i3 < iB) {
                            a0VarE2 = E(i3);
                            if (a0VarE2 != null) {
                                view2 = a0VarE2.f706a;
                                if (view2.hasFocusable()) {
                                    view4 = view2;
                                } else {
                                    i3++;
                                }
                            }
                        }
                        while (iMin >= 0) {
                            a0VarE = E(iMin);
                            if (a0VarE == null) {
                                break;
                                break;
                            }
                            view = a0VarE.f706a;
                            if (view.hasFocusable()) {
                                view4 = view;
                                break;
                            }
                        }
                    }
                }
                if (view4 != null) {
                    i4 = x2.f698n;
                    if (i4 != -1 && (viewFindViewById = view4.findViewById(i4)) != null && viewFindViewById.isFocusable()) {
                        view4 = viewFindViewById;
                    }
                    view4.requestFocus();
                }
            }
        }
        x2.f697m = -1L;
        x2.f696l = -1;
        x2.f698n = -1;
    }

    /* JADX WARN: Code duplicated, block: B:19:0x005d  */
    @Override // android.view.ViewGroup, android.view.View
    public final void onAttachedToWindow() {
        float refreshRate;
        super.onAttachedToWindow();
        this.f1518A = 0;
        this.f1566p = true;
        this.f1570r = this.f1570r && !isLayoutRequested();
        L l2 = this.f1558l;
        if (l2 != null) {
            l2.g = true;
            l2.Q(this);
        }
        this.f1553i0 = false;
        ThreadLocal threadLocal = RunnableC0050q.f830e;
        RunnableC0050q runnableC0050q = (RunnableC0050q) threadLocal.get();
        this.f1541a0 = runnableC0050q;
        if (runnableC0050q == null) {
            RunnableC0050q runnableC0050q2 = new RunnableC0050q();
            runnableC0050q2.f831a = new ArrayList();
            runnableC0050q2.f833d = new ArrayList();
            this.f1541a0 = runnableC0050q2;
            WeakHashMap weakHashMap = J.f401a;
            Display display = getDisplay();
            if (isInEditMode() || display == null) {
                refreshRate = 60.0f;
            } else {
                refreshRate = display.getRefreshRate();
                if (refreshRate < 30.0f) {
                    refreshRate = 60.0f;
                }
            }
            RunnableC0050q runnableC0050q3 = this.f1541a0;
            runnableC0050q3.f832c = (long) (1.0E9f / refreshRate);
            threadLocal.set(runnableC0050q3);
        }
        this.f1541a0.f831a.add(this);
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        C0056x c0056x;
        super.onDetachedFromWindow();
        H h2 = this.f1524H;
        if (h2 != null) {
            h2.e();
        }
        setScrollState(0);
        Z z2 = this.f1539W;
        z2.g.removeCallbacks(z2);
        z2.f700c.abortAnimation();
        L l2 = this.f1558l;
        if (l2 != null && (c0056x = l2.f662e) != null) {
            c0056x.i();
        }
        this.f1566p = false;
        L l3 = this.f1558l;
        if (l3 != null) {
            l3.g = false;
            l3.R(this);
        }
        this.f1567p0.clear();
        removeCallbacks(this.f1569q0);
        this.f.getClass();
        while (k0.f791d.a() != null) {
        }
        RunnableC0050q runnableC0050q = this.f1541a0;
        if (runnableC0050q != null) {
            runnableC0050q.f831a.remove(this);
            this.f1541a0 = null;
        }
    }

    @Override // android.view.View
    public final void onDraw(Canvas canvas) {
        super.onDraw(canvas);
        ArrayList arrayList = this.f1560m;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((I) arrayList.get(i2)).a(this);
        }
    }

    /* JADX WARN: Code duplicated, block: B:28:0x0062  */
    @Override // android.view.View
    public final boolean onGenericMotionEvent(MotionEvent motionEvent) {
        float f;
        float axisValue;
        if (this.f1558l != null && !this.f1574u && motionEvent.getAction() == 8) {
            if ((motionEvent.getSource() & 2) != 0) {
                f = this.f1558l.e() ? -motionEvent.getAxisValue(9) : 0.0f;
                axisValue = this.f1558l.d() ? motionEvent.getAxisValue(10) : 0.0f;
            } else if ((motionEvent.getSource() & 4194304) != 0) {
                float axisValue2 = motionEvent.getAxisValue(26);
                if (this.f1558l.e()) {
                    f = -axisValue2;
                } else if (this.f1558l.d()) {
                    axisValue = axisValue2;
                    f = 0.0f;
                } else {
                    f = 0.0f;
                    axisValue = 0.0f;
                }
            } else {
                f = 0.0f;
                axisValue = 0.0f;
            }
            if (f != 0.0f || axisValue != 0.0f) {
                W((int) (axisValue * this.f1536T), (int) (f * this.f1537U), motionEvent);
            }
        }
        return false;
    }

    /* JADX WARN: Multi-variable type inference failed */
    @Override // android.view.ViewGroup
    public final boolean onInterceptTouchEvent(MotionEvent motionEvent) {
        boolean z2;
        if (this.f1574u) {
            return false;
        }
        this.f1564o = null;
        if (B(motionEvent)) {
            V();
            setScrollState(0);
            return true;
        }
        L l2 = this.f1558l;
        if (l2 == null) {
            return false;
        }
        boolean zD = l2.d();
        boolean zE = this.f1558l.e();
        if (this.f1527K == null) {
            this.f1527K = VelocityTracker.obtain();
        }
        this.f1527K.addMovement(motionEvent);
        int actionMasked = motionEvent.getActionMasked();
        int actionIndex = motionEvent.getActionIndex();
        if (actionMasked == 0) {
            if (this.f1575v) {
                this.f1575v = false;
            }
            this.f1526J = motionEvent.getPointerId(0);
            int x2 = (int) (motionEvent.getX() + 0.5f);
            this.f1530N = x2;
            this.f1528L = x2;
            int y2 = (int) (motionEvent.getY() + 0.5f);
            this.f1531O = y2;
            this.f1529M = y2;
            if (this.f1525I == 2) {
                getParent().requestDisallowInterceptTouchEvent(true);
                setScrollState(1);
                c0(1);
            }
            int[] iArr = this.f1563n0;
            iArr[1] = 0;
            iArr[0] = 0;
            int i2 = zD;
            if (zE) {
                i2 = (zD ? 1 : 0) | 2;
            }
            getScrollingChildHelper().g(i2, 0);
        } else if (actionMasked == 1) {
            this.f1527K.clear();
            c0(0);
        } else if (actionMasked == 2) {
            int iFindPointerIndex = motionEvent.findPointerIndex(this.f1526J);
            if (iFindPointerIndex < 0) {
                Log.e("RecyclerView", "Error processing scroll; pointer index for id " + this.f1526J + " not found. Did any MotionEvents get skipped?");
                return false;
            }
            int x3 = (int) (motionEvent.getX(iFindPointerIndex) + 0.5f);
            int y3 = (int) (motionEvent.getY(iFindPointerIndex) + 0.5f);
            if (this.f1525I != 1) {
                int i3 = x3 - this.f1528L;
                int i4 = y3 - this.f1529M;
                if (!zD || Math.abs(i3) <= this.f1532P) {
                    z2 = false;
                } else {
                    this.f1530N = x3;
                    z2 = true;
                }
                if (zE && Math.abs(i4) > this.f1532P) {
                    this.f1531O = y3;
                    z2 = true;
                }
                if (z2) {
                    setScrollState(1);
                }
            }
        } else if (actionMasked == 3) {
            V();
            setScrollState(0);
        } else if (actionMasked == 5) {
            this.f1526J = motionEvent.getPointerId(actionIndex);
            int x4 = (int) (motionEvent.getX(actionIndex) + 0.5f);
            this.f1530N = x4;
            this.f1528L = x4;
            int y4 = (int) (motionEvent.getY(actionIndex) + 0.5f);
            this.f1531O = y4;
            this.f1529M = y4;
        } else if (actionMasked == 6) {
            R(motionEvent);
        }
        return this.f1525I == 1;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        int i6 = G.h.f175a;
        Trace.beginSection("RV OnLayout");
        o();
        Trace.endSection();
        this.f1570r = true;
    }

    @Override // android.view.View
    public final void onMeasure(int i2, int i3) {
        L l2 = this.f1558l;
        if (l2 == null) {
            n(i2, i3);
            return;
        }
        boolean zL = l2.L();
        X x2 = this.f1544c0;
        if (!zL) {
            if (this.f1568q) {
                this.f1558l.b.n(i2, i3);
                return;
            }
            if (x2.f695k) {
                setMeasuredDimension(getMeasuredWidth(), getMeasuredHeight());
                return;
            }
            D d2 = this.f1556k;
            if (d2 != null) {
                x2.f691e = d2.a();
            } else {
                x2.f691e = 0;
            }
            a0();
            this.f1558l.b.n(i2, i3);
            b0(false);
            x2.g = false;
            return;
        }
        int mode = View.MeasureSpec.getMode(i2);
        int mode2 = View.MeasureSpec.getMode(i3);
        this.f1558l.b.n(i2, i3);
        if ((mode == 1073741824 && mode2 == 1073741824) || this.f1556k == null) {
            return;
        }
        if (x2.f690d == 1) {
            p();
        }
        this.f1558l.q0(i2, i3);
        x2.f693i = true;
        q();
        this.f1558l.s0(i2, i3);
        if (this.f1558l.v0()) {
            this.f1558l.q0(View.MeasureSpec.makeMeasureSpec(getMeasuredWidth(), 1073741824), View.MeasureSpec.makeMeasureSpec(getMeasuredHeight(), 1073741824));
            x2.f693i = true;
            q();
            this.f1558l.s0(i2, i3);
        }
    }

    @Override // android.view.ViewGroup
    public final boolean onRequestFocusInDescendants(int i2, Rect rect) {
        if (L()) {
            return false;
        }
        return super.onRequestFocusInDescendants(i2, rect);
    }

    @Override // android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        Parcelable parcelable2;
        if (!(parcelable instanceof U)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        U u2 = (U) parcelable;
        this.f1543c = u2;
        super.onRestoreInstanceState(u2.g);
        L l2 = this.f1558l;
        if (l2 == null || (parcelable2 = this.f1543c.f683i) == null) {
            return;
        }
        l2.d0(parcelable2);
    }

    @Override // android.view.View
    public final Parcelable onSaveInstanceState() {
        U u2 = new U(super.onSaveInstanceState());
        U u3 = this.f1543c;
        if (u3 != null) {
            u2.f683i = u3.f683i;
        } else {
            L l2 = this.f1558l;
            if (l2 != null) {
                u2.f683i = l2.e0();
            } else {
                u2.f683i = null;
            }
        }
        return u2;
    }

    @Override // android.view.View
    public final void onSizeChanged(int i2, int i3, int i4, int i5) {
        super.onSizeChanged(i2, i3, i4, i5);
        if (i2 == i4 && i3 == i5) {
            return;
        }
        this.f1523G = null;
        this.f1522E = null;
        this.F = null;
        this.f1521D = null;
    }

    /* JADX WARN: Code duplicated, block: B:192:0x0360  */
    /* JADX WARN: Code duplicated, block: B:255:0x041f  */
    /* JADX WARN: Code duplicated, block: B:257:0x0423 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:258:0x0425  */
    /* JADX WARN: Code duplicated, block: B:261:0x0455  */
    /* JADX WARN: Code duplicated, block: B:263:0x0477  */
    /* JADX WARN: Code duplicated, block: B:96:0x01fa A[PHI: r0
      0x01fa: PHI (r0v51 int) = (r0v38 int), (r0v55 int) binds: [B:90:0x01e3, B:94:0x01f6] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r7v4, types: [boolean] */
    /* JADX WARN: Type inference failed for: r7v7 */
    @Override // android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        boolean zB;
        RecyclerView recyclerView;
        int i2;
        MotionEvent motionEvent2;
        MotionEvent motionEvent3;
        RecyclerView recyclerView2;
        Z z2;
        RecyclerView recyclerView3;
        Interpolator interpolator;
        d dVar;
        int minFlingVelocity;
        boolean z3;
        AbstractC0058z abstractC0058zD;
        int iH;
        PointF pointFA;
        int i3;
        boolean z4;
        if (this.f1574u || this.f1575v) {
            return false;
        }
        C0046m c0046m = this.f1564o;
        if (c0046m == null) {
            zB = motionEvent.getAction() == 0 ? false : B(motionEvent);
        } else {
            if (c0046m.f817v != 0) {
                if (motionEvent.getAction() == 0) {
                    boolean zD = c0046m.d(motionEvent.getX(), motionEvent.getY());
                    boolean zC = c0046m.c(motionEvent.getX(), motionEvent.getY());
                    if (zD || zC) {
                        if (zC) {
                            c0046m.f818w = 1;
                            c0046m.f811p = (int) motionEvent.getX();
                        } else if (zD) {
                            c0046m.f818w = 2;
                            c0046m.f808m = (int) motionEvent.getY();
                        }
                        c0046m.f(2);
                    }
                } else if (motionEvent.getAction() == 1 && c0046m.f817v == 2) {
                    c0046m.f808m = 0.0f;
                    c0046m.f811p = 0.0f;
                    c0046m.f(1);
                    c0046m.f818w = 0;
                } else if (motionEvent.getAction() == 2 && c0046m.f817v == 2) {
                    c0046m.g();
                    int i4 = c0046m.f818w;
                    int i5 = c0046m.b;
                    if (i4 == 1) {
                        float x2 = motionEvent.getX();
                        int[] iArr = c0046m.f820y;
                        iArr[0] = i5;
                        int i6 = c0046m.f812q - i5;
                        iArr[1] = i6;
                        float fMax = Math.max(i5, Math.min(i6, x2));
                        if (Math.abs(c0046m.f810o - fMax) >= 2.0f) {
                            int iE = C0046m.e(c0046m.f811p, fMax, iArr, c0046m.f814s.computeHorizontalScrollRange(), c0046m.f814s.computeHorizontalScrollOffset(), c0046m.f812q);
                            if (iE != 0) {
                                c0046m.f814s.scrollBy(iE, 0);
                            }
                            c0046m.f811p = fMax;
                        }
                    }
                    if (c0046m.f818w == 2) {
                        float y2 = motionEvent.getY();
                        int[] iArr2 = c0046m.f819x;
                        iArr2[0] = i5;
                        int i7 = c0046m.f813r - i5;
                        iArr2[1] = i7;
                        float fMax2 = Math.max(i5, Math.min(i7, y2));
                        if (Math.abs(c0046m.f807l - fMax2) >= 2.0f) {
                            int iE2 = C0046m.e(c0046m.f808m, fMax2, iArr2, c0046m.f814s.computeVerticalScrollRange(), c0046m.f814s.computeVerticalScrollOffset(), c0046m.f813r);
                            if (iE2 != 0) {
                                c0046m.f814s.scrollBy(0, iE2);
                            }
                            c0046m.f808m = fMax2;
                        }
                    }
                }
            }
            int action = motionEvent.getAction();
            if (action == 3 || action == 1) {
                this.f1564o = null;
            }
            zB = true;
        }
        if (zB) {
            V();
            setScrollState(0);
            return true;
        }
        L l2 = this.f1558l;
        if (l2 == null) {
            return false;
        }
        boolean zD2 = l2.d();
        boolean zE = this.f1558l.e();
        if (this.f1527K == null) {
            this.f1527K = VelocityTracker.obtain();
        }
        int actionMasked = motionEvent.getActionMasked();
        int actionIndex = motionEvent.getActionIndex();
        int[] iArr3 = this.f1563n0;
        if (actionMasked == 0) {
            iArr3[1] = 0;
            iArr3[0] = 0;
        }
        MotionEvent motionEventObtain = MotionEvent.obtain(motionEvent);
        motionEventObtain.offsetLocation(iArr3[0], iArr3[1]);
        if (actionMasked != 0) {
            if (actionMasked != 1) {
                if (actionMasked == 2) {
                    int iFindPointerIndex = motionEvent.findPointerIndex(this.f1526J);
                    if (iFindPointerIndex < 0) {
                        Log.e("RecyclerView", "Error processing scroll; pointer index for id " + this.f1526J + " not found. Did any MotionEvents get skipped?");
                        return false;
                    }
                    int x3 = (int) (motionEvent.getX(iFindPointerIndex) + 0.5f);
                    int y3 = (int) (motionEvent.getY(iFindPointerIndex) + 0.5f);
                    int iMax = this.f1530N - x3;
                    int iMax2 = this.f1531O - y3;
                    if (this.f1525I != 1) {
                        if (zD2) {
                            iMax = iMax > 0 ? Math.max(0, iMax - this.f1532P) : Math.min(0, iMax + this.f1532P);
                            if (iMax != 0) {
                                z4 = true;
                            } else {
                                z4 = false;
                            }
                        } else {
                            z4 = false;
                        }
                        if (zE) {
                            iMax2 = iMax2 > 0 ? Math.max(0, iMax2 - this.f1532P) : Math.min(0, iMax2 + this.f1532P);
                            if (iMax2 != 0) {
                                z4 = true;
                            }
                        }
                        if (z4) {
                            setScrollState(1);
                        }
                    }
                    int i8 = iMax;
                    int i9 = iMax2;
                    if (this.f1525I == 1) {
                        int[] iArr4 = this.f1565o0;
                        iArr4[0] = 0;
                        iArr4[1] = 0;
                        boolean zR = r(zD2 ? i8 : 0, zE ? i9 : 0, 0, iArr4, this.f1561m0);
                        int[] iArr5 = this.f1561m0;
                        if (zR) {
                            i8 -= iArr4[0];
                            i9 -= iArr4[1];
                            iArr3[0] = iArr3[0] + iArr5[0];
                            iArr3[1] = iArr3[1] + iArr5[1];
                            getParent().requestDisallowInterceptTouchEvent(true);
                        }
                        int i10 = i8;
                        int i11 = i9;
                        this.f1530N = x3 - iArr5[0];
                        this.f1531O = y3 - iArr5[1];
                        if (W(zD2 ? i10 : 0, zE ? i11 : 0, motionEvent)) {
                            getParent().requestDisallowInterceptTouchEvent(true);
                        }
                        RunnableC0050q runnableC0050q = this.f1541a0;
                        if (runnableC0050q != null && (i10 != 0 || i11 != 0)) {
                            runnableC0050q.a(this, i10, i11);
                        }
                    }
                } else if (actionMasked == 3) {
                    V();
                    setScrollState(0);
                } else if (actionMasked == 5) {
                    this.f1526J = motionEvent.getPointerId(actionIndex);
                    int x4 = (int) (motionEvent.getX(actionIndex) + 0.5f);
                    this.f1530N = x4;
                    this.f1528L = x4;
                    int y4 = (int) (motionEvent.getY(actionIndex) + 0.5f);
                    this.f1531O = y4;
                    this.f1529M = y4;
                } else if (actionMasked == 6) {
                    R(motionEvent);
                }
                recyclerView = this;
            } else {
                this.f1527K.addMovement(motionEventObtain);
                VelocityTracker velocityTracker = this.f1527K;
                int i12 = this.f1535S;
                velocityTracker.computeCurrentVelocity(1000, i12);
                float f = zD2 ? -this.f1527K.getXVelocity(this.f1526J) : 0.0f;
                float f2 = zE ? -this.f1527K.getYVelocity(this.f1526J) : 0.0f;
                if (f == 0.0f && f2 == 0.0f) {
                    recyclerView2 = this;
                    i3 = 0;
                    motionEvent3 = motionEventObtain;
                } else {
                    int i13 = (int) f;
                    int i14 = (int) f2;
                    L l3 = this.f1558l;
                    if (l3 == null) {
                        Log.e("RecyclerView", "Cannot fling without a LayoutManager set. Call setLayoutManager with a non-null argument.");
                    } else {
                        if (!this.f1574u) {
                            int iD = l3.d();
                            boolean zE2 = this.f1558l.e();
                            int i15 = this.f1534R;
                            if (iD == 0 || Math.abs(i13) < i15) {
                                i13 = 0;
                            }
                            if (!zE2 || Math.abs(i14) < i15) {
                                i14 = 0;
                            }
                            if (i13 != 0 || i14 != 0) {
                                float f3 = i13;
                                float f4 = i14;
                                if (!dispatchNestedPreFling(f3, f4)) {
                                    boolean z5 = iD != 0 || zE2;
                                    dispatchNestedFling(f3, f4, z5);
                                    N n2 = this.f1533Q;
                                    if (n2 != null) {
                                        B b = (B) n2;
                                        L layoutManager = b.f646a.getLayoutManager();
                                        if (layoutManager == 0 || b.f646a.getAdapter() == null || ((Math.abs(i14) <= (minFlingVelocity = b.f646a.getMinFlingVelocity()) && Math.abs(i13) <= minFlingVelocity) || !((z3 = layoutManager instanceof W)))) {
                                            motionEvent3 = motionEventObtain;
                                            if (z5) {
                                                if (zE2) {
                                                    iD = (iD == true ? 1 : 0) | 2;
                                                }
                                                getScrollingChildHelper().g(iD, 1);
                                                int i16 = -i12;
                                                int iMax3 = Math.max(i16, Math.min(i13, i12));
                                                int iMax4 = Math.max(i16, Math.min(i14, i12));
                                                z2 = this.f1539W;
                                                recyclerView3 = z2.g;
                                                recyclerView3.setScrollState(2);
                                                z2.b = 0;
                                                z2.f699a = 0;
                                                interpolator = z2.f701d;
                                                dVar = f1517u0;
                                                if (interpolator != dVar) {
                                                    z2.f701d = dVar;
                                                    z2.f700c = new OverScroller(recyclerView3.getContext(), dVar);
                                                }
                                                z2.f700c.fling(0, 0, iMax3, iMax4, Integer.MIN_VALUE, Integer.MAX_VALUE, Integer.MIN_VALUE, Integer.MAX_VALUE);
                                                z2.a();
                                            } else {
                                                recyclerView2 = this;
                                            }
                                        } else {
                                            A a2 = !z3 ? null : new A(b, b.f646a.getContext(), 0);
                                            if (a2 == null) {
                                                motionEvent3 = motionEventObtain;
                                            } else {
                                                int iB = layoutManager.B();
                                                if (iB != 0) {
                                                    if (layoutManager.e()) {
                                                        abstractC0058zD = b.e(layoutManager);
                                                    } else {
                                                        abstractC0058zD = layoutManager.d() ? b.d(layoutManager) : null;
                                                    }
                                                    if (abstractC0058zD == null) {
                                                        motionEvent3 = motionEventObtain;
                                                    } else {
                                                        int iV = layoutManager.v();
                                                        motionEvent3 = motionEventObtain;
                                                        int i17 = Integer.MIN_VALUE;
                                                        int i18 = Integer.MAX_VALUE;
                                                        int i19 = 0;
                                                        View view = null;
                                                        View view2 = null;
                                                        while (i19 < iV) {
                                                            int i20 = iV;
                                                            View viewU = layoutManager.u(i19);
                                                            if (viewU != null) {
                                                                int iB2 = B.b(viewU, abstractC0058zD);
                                                                if (iB2 <= 0 && iB2 > i17) {
                                                                    i17 = iB2;
                                                                    view2 = viewU;
                                                                }
                                                                if (iB2 >= 0 && iB2 < i18) {
                                                                    i18 = iB2;
                                                                    view = viewU;
                                                                }
                                                            }
                                                            i19++;
                                                            iV = i20;
                                                        }
                                                        boolean z6 = !layoutManager.d() ? i14 <= 0 : i13 <= 0;
                                                        if (z6 && view != null) {
                                                            iH = L.H(view);
                                                        } else if (z6 || view2 == null) {
                                                            if (z6) {
                                                                view = view2;
                                                            }
                                                            if (view != null) {
                                                                int iH2 = ((z3 && (pointFA = ((W) layoutManager).a(layoutManager.B() - 1)) != null && ((pointFA.x > 0.0f ? 1 : (pointFA.x == 0.0f ? 0 : -1)) < 0 || (pointFA.y > 0.0f ? 1 : (pointFA.y == 0.0f ? 0 : -1)) < 0)) == z6 ? -1 : 1) + L.H(view);
                                                                if (iH2 >= 0 && iH2 < iB) {
                                                                    iH = iH2;
                                                                }
                                                            }
                                                        } else {
                                                            iH = L.H(view2);
                                                        }
                                                    }
                                                    iH = -1;
                                                } else {
                                                    motionEvent3 = motionEventObtain;
                                                    iH = -1;
                                                }
                                                if (iH != -1) {
                                                    a2.f859a = iH;
                                                    layoutManager.y0(a2);
                                                }
                                            }
                                            if (z5) {
                                                if (zE2) {
                                                    iD = (iD == true ? 1 : 0) | 2;
                                                }
                                                getScrollingChildHelper().g(iD, 1);
                                                int i110 = -i12;
                                                int iMax5 = Math.max(i110, Math.min(i13, i12));
                                                int iMax6 = Math.max(i110, Math.min(i14, i12));
                                                z2 = this.f1539W;
                                                recyclerView3 = z2.g;
                                                recyclerView3.setScrollState(2);
                                                z2.b = 0;
                                                z2.f699a = 0;
                                                interpolator = z2.f701d;
                                                dVar = f1517u0;
                                                if (interpolator != dVar) {
                                                    z2.f701d = dVar;
                                                    z2.f700c = new OverScroller(recyclerView3.getContext(), dVar);
                                                }
                                                z2.f700c.fling(0, 0, iMax5, iMax6, Integer.MIN_VALUE, Integer.MAX_VALUE, Integer.MIN_VALUE, Integer.MAX_VALUE);
                                                z2.a();
                                            } else {
                                                recyclerView2 = this;
                                            }
                                        }
                                    } else {
                                        motionEvent3 = motionEventObtain;
                                        if (z5) {
                                            if (zE2) {
                                                iD = (iD == true ? 1 : 0) | 2;
                                            }
                                            getScrollingChildHelper().g(iD, 1);
                                            int i111 = -i12;
                                            int iMax7 = Math.max(i111, Math.min(i13, i12));
                                            int iMax8 = Math.max(i111, Math.min(i14, i12));
                                            z2 = this.f1539W;
                                            recyclerView3 = z2.g;
                                            recyclerView3.setScrollState(2);
                                            z2.b = 0;
                                            z2.f699a = 0;
                                            interpolator = z2.f701d;
                                            dVar = f1517u0;
                                            if (interpolator != dVar) {
                                                z2.f701d = dVar;
                                                z2.f700c = new OverScroller(recyclerView3.getContext(), dVar);
                                            }
                                            z2.f700c.fling(0, 0, iMax7, iMax8, Integer.MIN_VALUE, Integer.MAX_VALUE, Integer.MIN_VALUE, Integer.MAX_VALUE);
                                            z2.a();
                                        } else {
                                            recyclerView2 = this;
                                        }
                                    }
                                }
                                i3 = 0;
                            }
                        }
                        V();
                        motionEvent2 = motionEvent3;
                    }
                    recyclerView2 = this;
                    motionEvent3 = motionEventObtain;
                    i3 = 0;
                }
                recyclerView2.setScrollState(i3);
                V();
                motionEvent2 = motionEvent3;
            }
            motionEvent2.recycle();
            return true;
        }
        recyclerView = this;
        recyclerView.f1526J = motionEvent.getPointerId(0);
        int x5 = (int) (motionEvent.getX() + 0.5f);
        recyclerView.f1530N = x5;
        recyclerView.f1528L = x5;
        int y5 = (int) (motionEvent.getY() + 0.5f);
        recyclerView.f1531O = y5;
        recyclerView.f1529M = y5;
        if (zE) {
            i2 = zD2;
            i2 = (zD2 ? 1 : 0) | 2;
        }
        i2 = zD2;
        getScrollingChildHelper().g(i2, 0);
        motionEvent2 = motionEventObtain;
        recyclerView.f1527K.addMovement(motionEvent2);
        motionEvent2.recycle();
        return true;
    }

    /* JADX WARN: Code duplicated, block: B:252:0x03a3  */
    /* JADX WARN: Code duplicated, block: B:339:0x0218 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:39:0x00ba  */
    /* JADX WARN: Code duplicated, block: B:40:0x00bf  */
    /* JADX WARN: Code duplicated, block: B:42:0x00c4  */
    /* JADX WARN: Code duplicated, block: B:45:0x00da  */
    /* JADX WARN: Code duplicated, block: B:46:0x00de  */
    /* JADX WARN: Code duplicated, block: B:48:0x00eb  */
    /* JADX WARN: Code duplicated, block: B:50:0x00f0  */
    public final void p() {
        int iF;
        k0 k0Var;
        View viewA;
        boolean z2;
        int i2;
        int i3;
        boolean z3;
        boolean z4;
        byte b;
        int i4;
        boolean z5;
        boolean z6;
        C0034a c0034aG;
        int i5;
        int i6;
        int i7;
        C0034a c0034a;
        X x2 = this.f1544c0;
        x2.a(1);
        z(x2);
        x2.f693i = false;
        a0();
        i iVar = this.f;
        ((j) iVar.b).clear();
        h hVar = (h) iVar.f24c;
        hVar.a();
        P();
        if (this.f1578y) {
            C0035b c0035b = this.f1545d;
            c0035b.i(c0035b.b);
            c0035b.i(c0035b.f722c);
            if (this.f1579z) {
                this.f1558l.X();
            }
        }
        if (this.f1524H == null || !this.f1558l.z0()) {
            this.f1545d.b();
        } else {
            C0035b c0035b2 = this.f1545d;
            ArrayList arrayList = c0035b2.b;
            g gVar = c0035b2.f724e;
            gVar.getClass();
            while (true) {
                int size = arrayList.size() - 1;
                boolean z7 = false;
                while (true) {
                    i2 = 8;
                    if (size < 0) {
                        size = -1;
                        break;
                    }
                    if (((C0034a) arrayList.get(size)).f703a == 8) {
                        if (z7) {
                            break;
                        }
                    } else {
                        z7 = true;
                    }
                    size--;
                }
                if (size == -1) {
                    break;
                }
                int i8 = size + 1;
                C0034a c0034a2 = (C0034a) arrayList.get(size);
                C0034a c0034a3 = (C0034a) arrayList.get(i8);
                int i9 = c0034a3.f703a;
                if (i9 != 1) {
                    C0034a c0034aG2 = null;
                    C0035b c0035b3 = (C0035b) gVar.b;
                    if (i9 == 2) {
                        int i10 = c0034a2.b;
                        int i11 = c0034a2.f704c;
                        if (i10 < i11) {
                            if (c0034a3.b == i10 && c0034a3.f704c == i11 - i10) {
                                z5 = false;
                                z6 = true;
                            } else {
                                z5 = false;
                                z6 = false;
                            }
                        } else if (c0034a3.b == i11 + 1 && c0034a3.f704c == i10 - i11) {
                            z5 = true;
                            z6 = true;
                        } else {
                            z5 = true;
                            z6 = false;
                        }
                        int i12 = c0034a3.b;
                        if (i11 < i12) {
                            c0034a3.b = i12 - 1;
                        } else {
                            int i13 = c0034a3.f704c;
                            if (i11 < i12 + i13) {
                                c0034a3.f704c = i13 - 1;
                                c0034a2.f703a = 2;
                                c0034a2.f704c = 1;
                                if (c0034a3.f704c == 0) {
                                    arrayList.remove(i8);
                                    c0035b3.getClass();
                                    c0035b3.f721a.c(c0034a3);
                                }
                            }
                        }
                        int i14 = c0034a2.b;
                        int i15 = c0034a3.b;
                        if (i14 <= i15) {
                            c0034a3.b = i15 + 1;
                        } else {
                            int i16 = i15 + c0034a3.f704c;
                            if (i14 < i16) {
                                c0034aG2 = c0035b3.g(2, i14 + 1, i16 - i14);
                                c0034a3.f704c = c0034a2.b - c0034a3.b;
                            }
                        }
                        C0034a c0034a4 = c0034aG2;
                        if (z6) {
                            arrayList.set(size, c0034a3);
                            arrayList.remove(i8);
                            c0035b3.getClass();
                            c0035b3.f721a.c(c0034a2);
                        } else {
                            if (z5) {
                                if (c0034a4 != null) {
                                    int i17 = c0034a2.b;
                                    if (i17 > c0034a4.b) {
                                        c0034a2.b = i17 - c0034a4.f704c;
                                    }
                                    int i18 = c0034a2.f704c;
                                    if (i18 > c0034a4.b) {
                                        c0034a2.f704c = i18 - c0034a4.f704c;
                                    }
                                }
                                int i19 = c0034a2.b;
                                if (i19 > c0034a3.b) {
                                    c0034a2.b = i19 - c0034a3.f704c;
                                }
                                int i20 = c0034a2.f704c;
                                if (i20 > c0034a3.b) {
                                    c0034a2.f704c = i20 - c0034a3.f704c;
                                }
                            } else {
                                if (c0034a4 != null) {
                                    int i21 = c0034a2.b;
                                    if (i21 >= c0034a4.b) {
                                        c0034a2.b = i21 - c0034a4.f704c;
                                    }
                                    int i22 = c0034a2.f704c;
                                    if (i22 >= c0034a4.b) {
                                        c0034a2.f704c = i22 - c0034a4.f704c;
                                    }
                                }
                                int i23 = c0034a2.b;
                                if (i23 >= c0034a3.b) {
                                    c0034a2.b = i23 - c0034a3.f704c;
                                }
                                int i24 = c0034a2.f704c;
                                if (i24 >= c0034a3.b) {
                                    c0034a2.f704c = i24 - c0034a3.f704c;
                                }
                            }
                            arrayList.set(size, c0034a3);
                            if (c0034a2.b != c0034a2.f704c) {
                                arrayList.set(i8, c0034a2);
                            } else {
                                arrayList.remove(i8);
                            }
                            if (c0034a4 != null) {
                                arrayList.add(size, c0034a4);
                            }
                        }
                    } else if (i9 == 4) {
                        int i25 = c0034a2.f704c;
                        int i26 = c0034a3.b;
                        if (i25 < i26) {
                            c0034a3.b = i26 - 1;
                        } else {
                            int i27 = c0034a3.f704c;
                            if (i25 < i26 + i27) {
                                c0034a3.f704c = i27 - 1;
                                c0034aG = c0035b3.g(4, c0034a2.b, 1);
                            }
                            i5 = c0034a2.b;
                            i6 = c0034a3.b;
                            if (i5 <= i6) {
                                c0034a3.b = i6 + 1;
                            } else {
                                i7 = i6 + c0034a3.f704c;
                                if (i5 < i7) {
                                    int i28 = i7 - i5;
                                    c0034aG2 = c0035b3.g(4, i5 + 1, i28);
                                    c0034a3.f704c -= i28;
                                }
                            }
                            c0034a = c0034aG2;
                            arrayList.set(i8, c0034a2);
                            if (c0034a3.f704c > 0) {
                                arrayList.set(size, c0034a3);
                            } else {
                                arrayList.remove(size);
                                c0035b3.getClass();
                                c0035b3.f721a.c(c0034a3);
                            }
                            if (c0034aG != null) {
                                arrayList.add(size, c0034aG);
                            }
                            if (c0034a != null) {
                                arrayList.add(size, c0034a);
                            }
                        }
                        c0034aG = null;
                        i5 = c0034a2.b;
                        i6 = c0034a3.b;
                        if (i5 <= i6) {
                            c0034a3.b = i6 + 1;
                        } else {
                            i7 = i6 + c0034a3.f704c;
                            if (i5 < i7) {
                                int i29 = i7 - i5;
                                c0034aG2 = c0035b3.g(4, i5 + 1, i29);
                                c0034a3.f704c -= i29;
                            }
                        }
                        c0034a = c0034aG2;
                        arrayList.set(i8, c0034a2);
                        if (c0034a3.f704c > 0) {
                            arrayList.set(size, c0034a3);
                        } else {
                            arrayList.remove(size);
                            c0035b3.getClass();
                            c0035b3.f721a.c(c0034a3);
                        }
                        if (c0034aG != null) {
                            arrayList.add(size, c0034aG);
                        }
                        if (c0034a != null) {
                            arrayList.add(size, c0034a);
                        }
                    }
                } else {
                    int i30 = c0034a2.f704c;
                    int i31 = c0034a3.b;
                    int i32 = i30 < i31 ? -1 : 0;
                    int i33 = c0034a2.b;
                    if (i33 < i31) {
                        i32++;
                    }
                    if (i31 <= i33) {
                        c0034a2.b = i33 + c0034a3.f704c;
                    }
                    int i34 = c0034a3.b;
                    if (i34 <= i30) {
                        c0034a2.f704c = i30 + c0034a3.f704c;
                    }
                    c0034a3.b = i34 + i32;
                    arrayList.set(size, c0034a3);
                    arrayList.set(i8, c0034a2);
                }
            }
            int size2 = arrayList.size();
            int i35 = 0;
            while (i35 < size2) {
                C0034a c0034aG3 = (C0034a) arrayList.get(i35);
                int i36 = c0034aG3.f703a;
                if (i36 != 1) {
                    J.b bVar = c0035b2.f721a;
                    C c2 = c0035b2.f723d;
                    if (i36 == 2) {
                        i3 = size2;
                        int i37 = c0034aG3.b;
                        int i38 = c0034aG3.f704c + i37;
                        int i39 = i37;
                        int i40 = 0;
                        byte b2 = -1;
                        while (i39 < i38) {
                            if (c2.b(i39) != null || c0035b2.a(i39)) {
                                if (b2 == 0) {
                                    c0035b2.c(c0035b2.g(2, i37, i40));
                                    z3 = true;
                                } else {
                                    z3 = false;
                                }
                                z4 = z3;
                                b = 1;
                            } else {
                                if (b2 == 1) {
                                    c0035b2.h(c0035b2.g(2, i37, i40));
                                    z4 = true;
                                } else {
                                    z4 = false;
                                }
                                b = 0;
                            }
                            if (z4) {
                                i39 -= i40;
                                i38 -= i40;
                                i40 = 1;
                            } else {
                                i40++;
                            }
                            i39++;
                            b2 = b;
                        }
                        if (i40 != c0034aG3.f704c) {
                            bVar.c(c0034aG3);
                            c0034aG3 = c0035b2.g(2, i37, i40);
                        }
                        if (b2 == 0) {
                            c0035b2.c(c0034aG3);
                        } else {
                            c0035b2.h(c0034aG3);
                        }
                    } else if (i36 != 4) {
                        if (i36 == i2) {
                            c0035b2.h(c0034aG3);
                        }
                        i3 = size2;
                    } else {
                        int i41 = c0034aG3.b;
                        int i42 = c0034aG3.f704c + i41;
                        int i43 = i41;
                        byte b3 = -1;
                        int i44 = 0;
                        while (i41 < i42) {
                            if (c2.b(i41) != null || c0035b2.a(i41)) {
                                if (b3 == 0) {
                                    c0035b2.c(c0035b2.g(4, i43, i44));
                                    i43 = i41;
                                    i44 = 0;
                                }
                                i4 = 1;
                                b3 = 1;
                            } else {
                                if (b3 == 1) {
                                    c0035b2.h(c0035b2.g(4, i43, i44));
                                    i43 = i41;
                                    i44 = 0;
                                }
                                i4 = 1;
                                b3 = 0;
                            }
                            i44 += i4;
                            i41++;
                            size2 = size2;
                        }
                        i3 = size2;
                        if (i44 != c0034aG3.f704c) {
                            bVar.c(c0034aG3);
                            c0034aG3 = c0035b2.g(4, i43, i44);
                        }
                        if (b3 == 0) {
                            c0035b2.c(c0034aG3);
                        } else {
                            c0035b2.h(c0034aG3);
                        }
                    }
                } else {
                    i3 = size2;
                    c0035b2.h(c0034aG3);
                }
                i35++;
                size2 = i3;
                i2 = 8;
            }
            arrayList.clear();
        }
        boolean z8 = this.f1549f0 || this.g0;
        boolean z9 = this.f1570r && this.f1524H != null && ((z2 = this.f1578y) || z8 || this.f1558l.f) && (!z2 || this.f1556k.b);
        X x3 = this.f1544c0;
        x3.f694j = z9;
        x3.f695k = z9 && z8 && !this.f1578y && this.f1524H != null && this.f1558l.z0();
        a0 a0VarH = null;
        View focusedChild = (this.f1538V && hasFocus() && this.f1556k != null) ? getFocusedChild() : null;
        if (focusedChild != null && (viewA = A(focusedChild)) != null) {
            a0VarH = H(viewA);
        }
        if (a0VarH == null) {
            x2.f697m = -1L;
            x2.f696l = -1;
            x2.f698n = -1;
        } else {
            x2.f697m = this.f1556k.b ? a0VarH.f709e : -1L;
            if (this.f1578y) {
                iF = -1;
            } else if (a0VarH.i()) {
                iF = a0VarH.f708d;
            } else {
                RecyclerView recyclerView = a0VarH.f720r;
                if (recyclerView == null) {
                    iF = -1;
                } else {
                    iF = recyclerView.F(a0VarH);
                }
            }
            x2.f696l = iF;
            View focusedChild2 = a0VarH.f706a;
            int id = focusedChild2.getId();
            while (!focusedChild2.isFocused() && (focusedChild2 instanceof ViewGroup) && focusedChild2.hasFocus()) {
                focusedChild2 = ((ViewGroup) focusedChild2).getFocusedChild();
                if (focusedChild2.getId() != -1) {
                    id = focusedChild2.getId();
                }
            }
            x2.f698n = id;
        }
        x2.f692h = x2.f694j && this.g0;
        this.g0 = false;
        this.f1549f0 = false;
        x2.g = x2.f695k;
        x2.f691e = this.f1556k.a();
        C(this.f1557k0);
        boolean z10 = x2.f694j;
        j jVar = (j) iVar.b;
        if (z10) {
            int iF2 = this.f1547e.f();
            for (int i45 = 0; i45 < iF2; i45++) {
                a0 a0VarI = I(this.f1547e.e(i45));
                if (!a0VarI.p() && (!a0VarI.g() || this.f1556k.b)) {
                    H h2 = this.f1524H;
                    H.b(a0VarI);
                    a0VarI.c();
                    h2.getClass();
                    C0022n c0022n = new C0022n();
                    c0022n.a(a0VarI);
                    k0 k0VarA = (k0) jVar.get(a0VarI);
                    if (k0VarA == null) {
                        k0VarA = k0.a();
                        jVar.put(a0VarI, k0VarA);
                    }
                    k0VarA.b = c0022n;
                    k0VarA.f792a |= 4;
                    if (x2.f692h && a0VarI.l() && !a0VarI.i() && !a0VarI.p() && !a0VarI.g()) {
                        hVar.d(G(a0VarI), a0VarI);
                    }
                }
            }
        }
        if (x2.f695k) {
            int iM = this.f1547e.m();
            for (int i46 = 0; i46 < iM; i46++) {
                a0 a0VarI2 = I(this.f1547e.l(i46));
                if (!a0VarI2.p() && a0VarI2.f708d == -1) {
                    a0VarI2.f708d = a0VarI2.f707c;
                }
            }
            boolean z11 = x2.f;
            x2.f = false;
            this.f1558l.b0(this.b, x2);
            x2.f = z11;
            for (int i47 = 0; i47 < this.f1547e.f(); i47++) {
                a0 a0VarI3 = I(this.f1547e.e(i47));
                if (!a0VarI3.p() && ((k0Var = (k0) jVar.get(a0VarI3)) == null || (k0Var.f792a & 4) == 0)) {
                    H.b(a0VarI3);
                    boolean zD = a0VarI3.d(8192);
                    H h3 = this.f1524H;
                    a0VarI3.c();
                    h3.getClass();
                    C0022n c0022n2 = new C0022n();
                    c0022n2.a(a0VarI3);
                    if (zD) {
                        T(a0VarI3, c0022n2);
                    } else {
                        k0 k0VarA2 = (k0) jVar.get(a0VarI3);
                        if (k0VarA2 == null) {
                            k0VarA2 = k0.a();
                            jVar.put(a0VarI3, k0VarA2);
                        }
                        k0VarA2.f792a |= 2;
                        k0VarA2.b = c0022n2;
                    }
                }
            }
            k();
        } else {
            k();
        }
        Q(true);
        b0(false);
        x2.f690d = 2;
    }

    public final void q() {
        a0();
        P();
        X x2 = this.f1544c0;
        x2.a(6);
        this.f1545d.b();
        x2.f691e = this.f1556k.a();
        x2.f689c = 0;
        x2.g = false;
        this.f1558l.b0(this.b, x2);
        x2.f = false;
        this.f1543c = null;
        x2.f694j = x2.f694j && this.f1524H != null;
        x2.f690d = 4;
        Q(true);
        b0(false);
    }

    public final boolean r(int i2, int i3, int i4, int[] iArr, int[] iArr2) {
        return getScrollingChildHelper().c(i2, i3, i4, iArr, iArr2);
    }

    @Override // android.view.ViewGroup
    public final void removeDetachedView(View view, boolean z2) {
        a0 a0VarI = I(view);
        if (a0VarI != null) {
            if (a0VarI.k()) {
                a0VarI.f712j &= -257;
            } else if (!a0VarI.p()) {
                throw new IllegalArgumentException("Called removeDetachedView with a view which is not flagged as tmp detached." + a0VarI + y());
            }
        }
        view.clearAnimation();
        I(view);
        super.removeDetachedView(view, z2);
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void requestChildFocus(View view, View view2) {
        C0056x c0056x = this.f1558l.f662e;
        if ((c0056x == null || !c0056x.f862e) && !L() && view2 != null) {
            U(view, view2);
        }
        super.requestChildFocus(view, view2);
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final boolean requestChildRectangleOnScreen(View view, Rect rect, boolean z2) {
        return this.f1558l.k0(this, view, rect, z2, false);
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void requestDisallowInterceptTouchEvent(boolean z2) {
        ArrayList arrayList = this.f1562n;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((C0046m) arrayList.get(i2)).getClass();
        }
        super.requestDisallowInterceptTouchEvent(z2);
    }

    @Override // android.view.View, android.view.ViewParent
    public final void requestLayout() {
        if (this.f1572s != 0 || this.f1574u) {
            this.f1573t = true;
        } else {
            super.requestLayout();
        }
    }

    public final void s(int i2, int i3, int i4, int i5, int[] iArr, int i6, int[] iArr2) {
        getScrollingChildHelper().d(i2, i3, i4, i5, iArr, i6, iArr2);
    }

    @Override // android.view.View
    public final void scrollBy(int i2, int i3) {
        L l2 = this.f1558l;
        if (l2 == null) {
            Log.e("RecyclerView", "Cannot scroll without a LayoutManager set. Call setLayoutManager with a non-null argument.");
            return;
        }
        if (this.f1574u) {
            return;
        }
        boolean zD = l2.d();
        boolean zE = this.f1558l.e();
        if (zD || zE) {
            if (!zD) {
                i2 = 0;
            }
            if (!zE) {
                i3 = 0;
            }
            W(i2, i3, null);
        }
    }

    @Override // android.view.View
    public final void scrollTo(int i2, int i3) {
        Log.w("RecyclerView", "RecyclerView does not support scrolling to an absolute position. Use scrollToPosition instead");
    }

    @Override // android.view.View, android.view.accessibility.AccessibilityEventSource
    public final void sendAccessibilityEventUnchecked(AccessibilityEvent accessibilityEvent) {
        if (!L()) {
            super.sendAccessibilityEventUnchecked(accessibilityEvent);
        } else {
            int contentChangeTypes = accessibilityEvent != null ? accessibilityEvent.getContentChangeTypes() : 0;
            this.f1576w |= contentChangeTypes != 0 ? contentChangeTypes : 0;
        }
    }

    public void setAccessibilityDelegateCompat(c0 c0Var) {
        this.f1555j0 = c0Var;
        J.l(this, c0Var);
    }

    public void setAdapter(D d2) {
        setLayoutFrozen(false);
        D d3 = this.f1556k;
        e eVar = this.f1540a;
        if (d3 != null) {
            d3.f650a.unregisterObserver(eVar);
            this.f1556k.getClass();
        }
        H h2 = this.f1524H;
        if (h2 != null) {
            h2.e();
        }
        L l2 = this.f1558l;
        S s2 = this.b;
        if (l2 != null) {
            l2.g0(s2);
            this.f1558l.h0(s2);
        }
        s2.f678a.clear();
        s2.d();
        C0035b c0035b = this.f1545d;
        c0035b.i(c0035b.b);
        c0035b.i(c0035b.f722c);
        D d4 = this.f1556k;
        this.f1556k = d2;
        if (d2 != null) {
            d2.f650a.registerObserver(eVar);
        }
        D d5 = this.f1556k;
        s2.f678a.clear();
        s2.d();
        Q qC = s2.c();
        if (d4 != null) {
            qC.b--;
        }
        if (qC.b == 0) {
            int i2 = 0;
            while (true) {
                SparseArray sparseArray = qC.f677a;
                if (i2 >= sparseArray.size()) {
                    break;
                }
                ((P) sparseArray.valueAt(i2)).f674a.clear();
                i2++;
            }
        }
        if (d5 != null) {
            qC.b++;
        }
        this.f1544c0.f = true;
        this.f1579z |= false;
        this.f1578y = true;
        int iM = this.f1547e.m();
        for (int i3 = 0; i3 < iM; i3++) {
            a0 a0VarI = I(this.f1547e.l(i3));
            if (a0VarI != null && !a0VarI.p()) {
                a0VarI.a(6);
            }
        }
        N();
        S s3 = this.b;
        ArrayList arrayList = s3.f679c;
        int size = arrayList.size();
        for (int i4 = 0; i4 < size; i4++) {
            a0 a0Var = (a0) arrayList.get(i4);
            if (a0Var != null) {
                a0Var.a(6);
                a0Var.a(1024);
            }
        }
        D d6 = s3.f682h.f1556k;
        if (d6 == null || !d6.b) {
            s3.d();
        }
        requestLayout();
    }

    public void setChildDrawingOrderCallback(F f) {
        if (f == null) {
            return;
        }
        setChildrenDrawingOrderEnabled(false);
    }

    @Override // android.view.ViewGroup
    public void setClipToPadding(boolean z2) {
        if (z2 != this.g) {
            this.f1523G = null;
            this.f1522E = null;
            this.F = null;
            this.f1521D = null;
        }
        this.g = z2;
        super.setClipToPadding(z2);
        if (this.f1570r) {
            requestLayout();
        }
    }

    public void setEdgeEffectFactory(G g) {
        g.getClass();
        this.f1520C = g;
        this.f1523G = null;
        this.f1522E = null;
        this.F = null;
        this.f1521D = null;
    }

    public void setHasFixedSize(boolean z2) {
        this.f1568q = z2;
    }

    public void setItemAnimator(H h2) {
        H h3 = this.f1524H;
        if (h3 != null) {
            h3.e();
            this.f1524H.f651a = null;
        }
        this.f1524H = h2;
        if (h2 != null) {
            h2.f651a = this.f1551h0;
        }
    }

    public void setItemViewCacheSize(int i2) {
        S s2 = this.b;
        s2.f681e = i2;
        s2.k();
    }

    @Deprecated
    public void setLayoutFrozen(boolean z2) {
        suppressLayout(z2);
    }

    public void setLayoutManager(L l2) {
        RecyclerView recyclerView;
        C0056x c0056x;
        if (l2 == this.f1558l) {
            return;
        }
        setScrollState(0);
        Z z2 = this.f1539W;
        z2.g.removeCallbacks(z2);
        z2.f700c.abortAnimation();
        L l3 = this.f1558l;
        if (l3 != null && (c0056x = l3.f662e) != null) {
            c0056x.i();
        }
        L l4 = this.f1558l;
        S s2 = this.b;
        if (l4 != null) {
            H h2 = this.f1524H;
            if (h2 != null) {
                h2.e();
            }
            this.f1558l.g0(s2);
            this.f1558l.h0(s2);
            s2.f678a.clear();
            s2.d();
            if (this.f1566p) {
                L l5 = this.f1558l;
                l5.g = false;
                l5.R(this);
            }
            this.f1558l.t0(null);
            this.f1558l = null;
        } else {
            s2.f678a.clear();
            s2.d();
        }
        C0018j c0018j = this.f1547e;
        ((C0036c) c0018j.f460c).g();
        ArrayList arrayList = (ArrayList) c0018j.f461d;
        int size = arrayList.size() - 1;
        while (true) {
            recyclerView = ((C) c0018j.b).f649a;
            if (size < 0) {
                break;
            }
            a0 a0VarI = I((View) arrayList.get(size));
            if (a0VarI != null) {
                int i2 = a0VarI.f718p;
                if (recyclerView.L()) {
                    a0VarI.f719q = i2;
                    recyclerView.f1567p0.add(a0VarI);
                } else {
                    WeakHashMap weakHashMap = J.f401a;
                    a0VarI.f706a.setImportantForAccessibility(i2);
                }
                a0VarI.f718p = 0;
            }
            arrayList.remove(size);
            size--;
        }
        int childCount = recyclerView.getChildCount();
        for (int i3 = 0; i3 < childCount; i3++) {
            View childAt = recyclerView.getChildAt(i3);
            I(childAt);
            childAt.clearAnimation();
        }
        recyclerView.removeAllViews();
        this.f1558l = l2;
        if (l2 != null) {
            if (l2.b != null) {
                throw new IllegalArgumentException("LayoutManager " + l2 + " is already attached to a RecyclerView:" + l2.b.y());
            }
            l2.t0(this);
            if (this.f1566p) {
                L l6 = this.f1558l;
                l6.g = true;
                l6.Q(this);
            }
        }
        s2.k();
        requestLayout();
    }

    @Override // android.view.ViewGroup
    @Deprecated
    public void setLayoutTransition(LayoutTransition layoutTransition) {
        if (layoutTransition != null) {
            throw new IllegalArgumentException("Providing a LayoutTransition into RecyclerView is not supported. Please use setItemAnimator() instead for animating changes to the items in this RecyclerView");
        }
        super.setLayoutTransition(null);
    }

    @Override // android.view.View
    public void setNestedScrollingEnabled(boolean z2) {
        C0019k scrollingChildHelper = getScrollingChildHelper();
        if (scrollingChildHelper.f465d) {
            WeakHashMap weakHashMap = J.f401a;
            K.B.m(scrollingChildHelper.f464c);
        }
        scrollingChildHelper.f465d = z2;
    }

    public void setOnFlingListener(N n2) {
        this.f1533Q = n2;
    }

    @Deprecated
    public void setOnScrollListener(O o2) {
        this.f1546d0 = o2;
    }

    public void setPreserveFocusAfterLayout(boolean z2) {
        this.f1538V = z2;
    }

    public void setRecycledViewPool(Q q2) {
        S s2 = this.b;
        Q q3 = s2.g;
        if (q3 != null) {
            q3.b--;
        }
        s2.g = q2;
        if (q2 == null || s2.f682h.getAdapter() == null) {
            return;
        }
        s2.g.b++;
    }

    public void setRecyclerListener(T t2) {
    }

    public void setScrollState(int i2) {
        C0056x c0056x;
        if (i2 == this.f1525I) {
            return;
        }
        this.f1525I = i2;
        if (i2 != 2) {
            Z z2 = this.f1539W;
            z2.g.removeCallbacks(z2);
            z2.f700c.abortAnimation();
            L l2 = this.f1558l;
            if (l2 != null && (c0056x = l2.f662e) != null) {
                c0056x.i();
            }
        }
        L l3 = this.f1558l;
        if (l3 != null) {
            l3.f0(i2);
        }
        O o2 = this.f1546d0;
        if (o2 != null) {
            o2.a(this, i2);
        }
        ArrayList arrayList = this.f1548e0;
        if (arrayList != null) {
            for (int size = arrayList.size() - 1; size >= 0; size--) {
                ((O) this.f1548e0.get(size)).a(this, i2);
            }
        }
    }

    public void setScrollingTouchSlop(int i2) {
        ViewConfiguration viewConfiguration = ViewConfiguration.get(getContext());
        if (i2 != 0) {
            if (i2 == 1) {
                this.f1532P = viewConfiguration.getScaledPagingTouchSlop();
                return;
            }
            Log.w("RecyclerView", "setScrollingTouchSlop(): bad argument constant " + i2 + "; using default value");
        }
        this.f1532P = viewConfiguration.getScaledTouchSlop();
    }

    public void setViewCacheExtension(Y y2) {
        this.b.getClass();
    }

    @Override // android.view.View
    public final boolean startNestedScroll(int i2) {
        return getScrollingChildHelper().g(i2, 0);
    }

    @Override // android.view.View
    public final void stopNestedScroll() {
        getScrollingChildHelper().h(0);
    }

    @Override // android.view.ViewGroup
    public final void suppressLayout(boolean z2) {
        C0056x c0056x;
        if (z2 != this.f1574u) {
            i("Do not suppressLayout in layout or scroll");
            if (!z2) {
                this.f1574u = false;
                if (this.f1573t && this.f1558l != null && this.f1556k != null) {
                    requestLayout();
                }
                this.f1573t = false;
                return;
            }
            long jUptimeMillis = SystemClock.uptimeMillis();
            onTouchEvent(MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 3, 0.0f, 0.0f, 0));
            this.f1574u = true;
            this.f1575v = true;
            setScrollState(0);
            Z z3 = this.f1539W;
            z3.g.removeCallbacks(z3);
            z3.f700c.abortAnimation();
            L l2 = this.f1558l;
            if (l2 == null || (c0056x = l2.f662e) == null) {
                return;
            }
            c0056x.i();
        }
    }

    public final void t(int i2, int i3) {
        this.f1519B++;
        int scrollX = getScrollX();
        int scrollY = getScrollY();
        onScrollChanged(scrollX, scrollY, scrollX - i2, scrollY - i3);
        O o2 = this.f1546d0;
        if (o2 != null) {
            o2.b(this, i2, i3);
        }
        ArrayList arrayList = this.f1548e0;
        if (arrayList != null) {
            for (int size = arrayList.size() - 1; size >= 0; size--) {
                ((O) this.f1548e0.get(size)).b(this, i2, i3);
            }
        }
        this.f1519B--;
    }

    public final void u() {
        if (this.f1523G != null) {
            return;
        }
        this.f1520C.getClass();
        EdgeEffect edgeEffect = new EdgeEffect(getContext());
        this.f1523G = edgeEffect;
        if (this.g) {
            edgeEffect.setSize((getMeasuredWidth() - getPaddingLeft()) - getPaddingRight(), (getMeasuredHeight() - getPaddingTop()) - getPaddingBottom());
        } else {
            edgeEffect.setSize(getMeasuredWidth(), getMeasuredHeight());
        }
    }

    public final void v() {
        if (this.f1521D != null) {
            return;
        }
        this.f1520C.getClass();
        EdgeEffect edgeEffect = new EdgeEffect(getContext());
        this.f1521D = edgeEffect;
        if (this.g) {
            edgeEffect.setSize((getMeasuredHeight() - getPaddingTop()) - getPaddingBottom(), (getMeasuredWidth() - getPaddingLeft()) - getPaddingRight());
        } else {
            edgeEffect.setSize(getMeasuredHeight(), getMeasuredWidth());
        }
    }

    public final void w() {
        if (this.F != null) {
            return;
        }
        this.f1520C.getClass();
        EdgeEffect edgeEffect = new EdgeEffect(getContext());
        this.F = edgeEffect;
        if (this.g) {
            edgeEffect.setSize((getMeasuredHeight() - getPaddingTop()) - getPaddingBottom(), (getMeasuredWidth() - getPaddingLeft()) - getPaddingRight());
        } else {
            edgeEffect.setSize(getMeasuredHeight(), getMeasuredWidth());
        }
    }

    public final void x() {
        if (this.f1522E != null) {
            return;
        }
        this.f1520C.getClass();
        EdgeEffect edgeEffect = new EdgeEffect(getContext());
        this.f1522E = edgeEffect;
        if (this.g) {
            edgeEffect.setSize((getMeasuredWidth() - getPaddingLeft()) - getPaddingRight(), (getMeasuredHeight() - getPaddingTop()) - getPaddingBottom());
        } else {
            edgeEffect.setSize(getMeasuredWidth(), getMeasuredHeight());
        }
    }

    public final String y() {
        return " " + super.toString() + ", adapter:" + this.f1556k + ", layout:" + this.f1558l + ", context:" + getContext();
    }

    public final void z(X x2) {
        if (getScrollState() != 2) {
            x2.getClass();
            return;
        }
        OverScroller overScroller = this.f1539W.f700c;
        overScroller.getFinalX();
        overScroller.getCurrX();
        x2.getClass();
        overScroller.getFinalY();
        overScroller.getCurrY();
    }

    /* JADX WARN: Code duplicated, block: B:80:0x03bb  */
    public RecyclerView(Context context, AttributeSet attributeSet, int i2) throws NoSuchMethodException {
        TypedArray typedArray;
        char c2;
        boolean z2;
        Object[] objArr;
        Constructor constructor;
        super(context, attributeSet, i2);
        this.f1540a = new e(this, 14);
        this.b = new S(this);
        this.f = new i(8);
        this.f1550h = new Rect();
        this.f1552i = new Rect();
        this.f1554j = new RectF();
        this.f1560m = new ArrayList();
        this.f1562n = new ArrayList();
        this.f1572s = 0;
        this.f1578y = false;
        this.f1579z = false;
        this.f1518A = 0;
        this.f1519B = 0;
        this.f1520C = new G();
        C0043j c0043j = new C0043j();
        c0043j.f651a = null;
        c0043j.b = new ArrayList();
        c0043j.f652c = 120L;
        c0043j.f653d = 120L;
        c0043j.f654e = 250L;
        c0043j.f = 250L;
        c0043j.g = true;
        c0043j.f775h = new ArrayList();
        c0043j.f776i = new ArrayList();
        c0043j.f777j = new ArrayList();
        c0043j.f778k = new ArrayList();
        c0043j.f779l = new ArrayList();
        c0043j.f780m = new ArrayList();
        c0043j.f781n = new ArrayList();
        c0043j.f782o = new ArrayList();
        c0043j.f783p = new ArrayList();
        c0043j.f784q = new ArrayList();
        c0043j.f785r = new ArrayList();
        this.f1524H = c0043j;
        this.f1525I = 0;
        this.f1526J = -1;
        this.f1536T = Float.MIN_VALUE;
        this.f1537U = Float.MIN_VALUE;
        this.f1538V = true;
        this.f1539W = new Z(this);
        this.f1542b0 = new C0048o();
        X x2 = new X();
        x2.f688a = -1;
        x2.b = 0;
        x2.f689c = 0;
        x2.f690d = 1;
        x2.f691e = 0;
        x2.f = false;
        x2.g = false;
        x2.f692h = false;
        x2.f693i = false;
        x2.f694j = false;
        x2.f695k = false;
        this.f1544c0 = x2;
        this.f1549f0 = false;
        this.g0 = false;
        C c3 = new C(this);
        this.f1551h0 = c3;
        this.f1553i0 = false;
        this.f1557k0 = new int[2];
        this.f1561m0 = new int[2];
        this.f1563n0 = new int[2];
        this.f1565o0 = new int[2];
        this.f1567p0 = new ArrayList();
        this.f1569q0 = new E(4, this);
        this.f1571r0 = new C(this);
        setScrollContainer(true);
        setFocusableInTouchMode(true);
        ViewConfiguration viewConfiguration = ViewConfiguration.get(context);
        this.f1532P = viewConfiguration.getScaledTouchSlop();
        this.f1536T = viewConfiguration.getScaledHorizontalScrollFactor();
        this.f1537U = viewConfiguration.getScaledVerticalScrollFactor();
        this.f1534R = viewConfiguration.getScaledMinimumFlingVelocity();
        this.f1535S = viewConfiguration.getScaledMaximumFlingVelocity();
        setWillNotDraw(getOverScrollMode() == 2);
        this.f1524H.f651a = c3;
        this.f1545d = new C0035b(new C(this));
        this.f1547e = new C0018j(new C(this));
        WeakHashMap weakHashMap = J.f401a;
        if (K.D.a(this) == 0) {
            K.D.b(this, 8);
        }
        if (getImportantForAccessibility() == 0) {
            setImportantForAccessibility(1);
        }
        this.f1577x = (AccessibilityManager) getContext().getSystemService("accessibility");
        setAccessibilityDelegateCompat(new c0(this));
        int[] iArr = a.f642a;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, iArr, i2, 0);
        if (Build.VERSION.SDK_INT >= 29) {
            saveAttributeDataForStyleable(context, iArr, attributeSet, typedArrayObtainStyledAttributes, i2, 0);
            typedArray = typedArrayObtainStyledAttributes;
        } else {
            typedArray = typedArrayObtainStyledAttributes;
        }
        String string = typedArray.getString(8);
        if (typedArray.getInt(2, -1) == -1) {
            setDescendantFocusability(262144);
        }
        this.g = typedArray.getBoolean(1, true);
        if (typedArray.getBoolean(3, false)) {
            StateListDrawable stateListDrawable = (StateListDrawable) typedArray.getDrawable(6);
            Drawable drawable = typedArray.getDrawable(7);
            StateListDrawable stateListDrawable2 = (StateListDrawable) typedArray.getDrawable(4);
            Drawable drawable2 = typedArray.getDrawable(5);
            if (stateListDrawable == null || drawable == null || stateListDrawable2 == null || drawable2 == null) {
                throw new IllegalArgumentException("Trying to set fast scroller without both required drawables." + y());
            }
            Resources resources = getContext().getResources();
            c2 = 3;
            new C0046m(this, stateListDrawable, drawable, stateListDrawable2, drawable2, resources.getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.fastscroll_default_thickness), resources.getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.fastscroll_minimum_range), resources.getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.fastscroll_margin));
        } else {
            c2 = 3;
        }
        typedArray.recycle();
        if (string != null) {
            String strTrim = string.trim();
            if (strTrim.isEmpty()) {
                z2 = true;
            } else {
                if (strTrim.charAt(0) == '.') {
                    strTrim = context.getPackageName() + strTrim;
                } else if (!strTrim.contains(".")) {
                    strTrim = RecyclerView.class.getPackage().getName() + '.' + strTrim;
                }
                try {
                    Class<? extends U> clsAsSubclass = Class.forName(strTrim, false, isInEditMode() ? getClass().getClassLoader() : context.getClassLoader()).asSubclass(L.class);
                    try {
                        constructor = clsAsSubclass.getConstructor(f1516t0);
                        Object[] objArr2 = new Object[4];
                        objArr2[0] = context;
                        z2 = true;
                        try {
                            objArr2[1] = attributeSet;
                            objArr2[2] = Integer.valueOf(i2);
                            objArr2[c2] = 0;
                            objArr = objArr2;
                        } catch (NoSuchMethodException e2) {
                            e = e2;
                            NoSuchMethodException noSuchMethodException = e;
                            try {
                                objArr = null;
                                constructor = clsAsSubclass.getConstructor(null);
                            } catch (NoSuchMethodException e3) {
                                e3.initCause(noSuchMethodException);
                                throw new IllegalStateException(attributeSet.getPositionDescription() + ": Error creating LayoutManager " + strTrim, e3);
                            }
                        }
                    } catch (NoSuchMethodException e4) {
                        e = e4;
                        z2 = true;
                    }
                    constructor.setAccessible(z2);
                    setLayoutManager((L) constructor.newInstance(objArr));
                } catch (ClassCastException e5) {
                    throw new IllegalStateException(attributeSet.getPositionDescription() + ": Class is not a LayoutManager " + strTrim, e5);
                } catch (ClassNotFoundException e6) {
                    throw new IllegalStateException(attributeSet.getPositionDescription() + ": Unable to find LayoutManager " + strTrim, e6);
                } catch (IllegalAccessException e7) {
                    throw new IllegalStateException(attributeSet.getPositionDescription() + ": Cannot access non-public constructor " + strTrim, e7);
                } catch (InstantiationException e8) {
                    throw new IllegalStateException(attributeSet.getPositionDescription() + ": Could not instantiate the LayoutManager: " + strTrim, e8);
                } catch (InvocationTargetException e9) {
                    throw new IllegalStateException(attributeSet.getPositionDescription() + ": Could not instantiate the LayoutManager: " + strTrim, e9);
                }
            }
        } else {
            z2 = true;
        }
        int i3 = Build.VERSION.SDK_INT;
        int[] iArr2 = f1515s0;
        TypedArray typedArrayObtainStyledAttributes2 = context.obtainStyledAttributes(attributeSet, iArr2, i2, 0);
        if (i3 >= 29) {
            saveAttributeDataForStyleable(context, iArr2, attributeSet, typedArrayObtainStyledAttributes2, i2, 0);
        }
        boolean z3 = typedArrayObtainStyledAttributes2.getBoolean(0, z2);
        typedArrayObtainStyledAttributes2.recycle();
        setNestedScrollingEnabled(z3);
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        L l2 = this.f1558l;
        if (l2 != null) {
            return l2.t(layoutParams);
        }
        throw new IllegalStateException("RecyclerView has no LayoutManager" + y());
    }
}
