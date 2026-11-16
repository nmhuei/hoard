package com.google.android.material.bottomsheet;

import B.i;
import F0.k;
import G0.c;
import G0.g;
import I0.F;
import K.AbstractC0033z;
import K.B;
import K.C0009a;
import K.C0010b;
import K.C0012d;
import K.J;
import K.O;
import K.P;
import K.S;
import L.e;
import P.f;
import android.animation.ValueAnimator;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.os.Build;
import android.os.Parcelable;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseIntArray;
import android.util.TypedValue;
import android.view.MotionEvent;
import android.view.RoundedCorner;
import android.view.VelocityTracker;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.WindowInsets;
import android.view.accessibility.AccessibilityNodeInfo;
import android.view.animation.PathInterpolator;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import com.fortid.cryptowallet.R;
import java.lang.ref.WeakReference;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.WeakHashMap;
import p013j.U;
import p039x.a;
import p039x.d;
import p044z0.l;
import p044z0.m;

/* JADX INFO: loaded from: classes.dex */
public class BottomSheetBehavior<V extends View> extends a {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final g f1653A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final ValueAnimator f1654B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public final int f1655C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public int f1656D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public int f1657E;
    public final float F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public int f1658G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public final float f1659H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public boolean f1660I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public boolean f1661J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public final boolean f1662K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public int f1663L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public f f1664M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public boolean f1665N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public int f1666O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public boolean f1667P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public final float f1668Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public int f1669R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public int f1670S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public int f1671T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public WeakReference f1672U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public WeakReference f1673V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public final ArrayList f1674W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public VelocityTracker f1675X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public int f1676Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public int f1677Z;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f1678a;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public boolean f1679a0;
    public boolean b;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public HashMap f1680b0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final float f1681c;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public final SparseIntArray f1682c0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f1683d;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public final c f1684d0;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1685e;
    public boolean f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f1686h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final F0.g f1687i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final ColorStateList f1688j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f1689k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final int f1690l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f1691m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final boolean f1692n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final boolean f1693o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final boolean f1694p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final boolean f1695q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final boolean f1696r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final boolean f1697s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final boolean f1698t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final boolean f1699u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f1700v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f1701w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final boolean f1702x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final k f1703y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public boolean f1704z;

    public BottomSheetBehavior() {
        this.f1678a = 0;
        this.b = true;
        this.f1689k = -1;
        this.f1690l = -1;
        this.f1653A = new g(this);
        this.F = 0.5f;
        this.f1659H = -1.0f;
        this.f1662K = true;
        this.f1663L = 4;
        this.f1668Q = 0.1f;
        this.f1674W = new ArrayList();
        this.f1677Z = -1;
        this.f1682c0 = new SparseIntArray();
        this.f1684d0 = new c(this, 1);
    }

    public static View v(View view) {
        if (view.getVisibility() != 0) {
            return null;
        }
        WeakHashMap weakHashMap = J.f401a;
        if (B.h(view)) {
            return view;
        }
        if (view instanceof ViewGroup) {
            ViewGroup viewGroup = (ViewGroup) view;
            int childCount = viewGroup.getChildCount();
            for (int i2 = 0; i2 < childCount; i2++) {
                View viewV = v(viewGroup.getChildAt(i2));
                if (viewV != null) {
                    return viewV;
                }
            }
        }
        return null;
    }

    public static int w(int i2, int i3, int i4, int i5) {
        int childMeasureSpec = ViewGroup.getChildMeasureSpec(i2, i3, i5);
        if (i4 == -1) {
            return childMeasureSpec;
        }
        int mode = View.MeasureSpec.getMode(childMeasureSpec);
        int size = View.MeasureSpec.getSize(childMeasureSpec);
        if (mode == 1073741824) {
            return View.MeasureSpec.makeMeasureSpec(Math.min(size, i4), 1073741824);
        }
        if (size != 0) {
            i4 = Math.min(size, i4);
        }
        return View.MeasureSpec.makeMeasureSpec(i4, Integer.MIN_VALUE);
    }

    public final void A(int i2) {
        if (i2 == -1) {
            if (this.f) {
                return;
            } else {
                this.f = true;
            }
        } else {
            if (!this.f && this.f1685e == i2) {
                return;
            }
            this.f = false;
            this.f1685e = Math.max(0, i2);
        }
        I();
    }

    public final void B(int i2) {
        if (i2 == 1 || i2 == 2) {
            StringBuilder sb = new StringBuilder("STATE_");
            sb.append(i2 == 1 ? "DRAGGING" : "SETTLING");
            sb.append(" should not be set externally.");
            throw new IllegalArgumentException(sb.toString());
        }
        if (!this.f1660I && i2 == 5) {
            Log.w("BottomSheetBehavior", "Cannot set state: " + i2);
            return;
        }
        int i3 = (i2 == 6 && this.b && y(i2) <= this.f1656D) ? 3 : i2;
        WeakReference weakReference = this.f1672U;
        if (weakReference == null || weakReference.get() == null) {
            C(i2);
            return;
        }
        View view = (View) this.f1672U.get();
        U u2 = new U(this, view, i3);
        ViewParent parent = view.getParent();
        if (parent != null && parent.isLayoutRequested()) {
            WeakHashMap weakHashMap = J.f401a;
            if (view.isAttachedToWindow()) {
                view.post(u2);
                return;
            }
        }
        u2.run();
    }

    public final void C(int i2) {
        if (this.f1663L == i2) {
            return;
        }
        this.f1663L = i2;
        if (i2 != 4 && i2 != 3 && i2 != 6) {
            boolean z2 = this.f1660I;
        }
        WeakReference weakReference = this.f1672U;
        if (weakReference == null || ((View) weakReference.get()) == null) {
            return;
        }
        if (i2 == 3) {
            H(true);
        } else if (i2 == 6 || i2 == 5 || i2 == 4) {
            H(false);
        }
        G(i2, true);
        ArrayList arrayList = this.f1674W;
        if (arrayList.size() <= 0) {
            F();
        } else {
            arrayList.get(0).getClass();
            throw new ClassCastException();
        }
    }

    public final boolean D(View view, float f) {
        if (this.f1661J) {
            return true;
        }
        if (view.getTop() < this.f1658G) {
            return false;
        }
        return Math.abs(((f * this.f1668Q) + ((float) view.getTop())) - ((float) this.f1658G)) / ((float) t()) > 0.5f;
    }

    /* JADX WARN: Code restructure failed: missing block: B:15:0x0030, code lost:
    
        if (r3 != false) goto L16;
     */
    /* JADX WARN: Code restructure failed: missing block: B:16:0x0032, code lost:
    
        C(2);
        G(r4, true);
        r2.f1653A.a(r4);
     */
    /* JADX WARN: Code restructure failed: missing block: B:19:?, code lost:
    
        return;
     */
    /* JADX WARN: Code restructure failed: missing block: B:6:0x0012, code lost:
    
        if (r1.o(r3.getLeft(), r0) != false) goto L16;
     */
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final void E(android.view.View r3, int r4, boolean r5) {
        /*
            r2 = this;
            int r0 = r2.y(r4)
            P.f r1 = r2.f1664M
            if (r1 == 0) goto L40
            if (r5 == 0) goto L15
            int r3 = r3.getLeft()
            boolean r3 = r1.o(r3, r0)
            if (r3 == 0) goto L40
            goto L32
        L15:
            int r5 = r3.getLeft()
            r1.f574r = r3
            r3 = -1
            r1.f561c = r3
            r3 = 0
            boolean r3 = r1.h(r5, r0, r3, r3)
            if (r3 != 0) goto L30
            int r5 = r1.f560a
            if (r5 != 0) goto L30
            android.view.View r5 = r1.f574r
            if (r5 == 0) goto L30
            r5 = 0
            r1.f574r = r5
        L30:
            if (r3 == 0) goto L40
        L32:
            r3 = 2
            r2.C(r3)
            r3 = 1
            r2.G(r4, r3)
            G0.g r3 = r2.f1653A
            r3.a(r4)
            goto L43
        L40:
            r2.C(r4)
        L43:
            return
        */
        throw new UnsupportedOperationException("Method not decompiled: com.google.android.material.bottomsheet.BottomSheetBehavior.E(android.view.View, int, boolean):void");
    }

    public final void F() {
        View view;
        int iA;
        WeakReference weakReference = this.f1672U;
        if (weakReference == null || (view = (View) weakReference.get()) == null) {
            return;
        }
        J.i(view, 524288);
        J.g(view, 0);
        J.i(view, 262144);
        J.g(view, 0);
        J.i(view, 1048576);
        J.g(view, 0);
        SparseIntArray sparseIntArray = this.f1682c0;
        int i2 = sparseIntArray.get(0, -1);
        if (i2 != -1) {
            J.i(view, i2);
            J.g(view, 0);
            sparseIntArray.delete(0);
        }
        if (!this.b && this.f1663L != 6) {
            String string = view.getResources().getString(R.string.bottomsheet_action_expand_halfway);
            H.k kVar = new H.k(this, 6);
            ArrayList arrayListE = J.e(view);
            int i3 = 0;
            while (true) {
                if (i3 >= arrayListE.size()) {
                    int i4 = -1;
                    for (int i5 = 0; i5 < 32 && i4 == -1; i5++) {
                        int i6 = J.f403d[i5];
                        boolean z2 = true;
                        for (int i7 = 0; i7 < arrayListE.size(); i7++) {
                            z2 &= ((e) arrayListE.get(i7)).a() != i6;
                        }
                        if (z2) {
                            i4 = i6;
                        }
                    }
                    iA = i4;
                    break;
                }
                if (TextUtils.equals(string, ((AccessibilityNodeInfo.AccessibilityAction) ((e) arrayListE.get(i3)).f490a).getLabel())) {
                    iA = ((e) arrayListE.get(i3)).a();
                    break;
                }
                i3++;
            }
            if (iA != -1) {
                e eVar = new e(null, iA, string, kVar, null);
                View.AccessibilityDelegate accessibilityDelegateC = J.c(view);
                C0010b c0010b = accessibilityDelegateC == null ? null : accessibilityDelegateC instanceof C0009a ? ((C0009a) accessibilityDelegateC).f428a : new C0010b(accessibilityDelegateC);
                if (c0010b == null) {
                    c0010b = new C0010b();
                }
                J.l(view, c0010b);
                J.i(view, eVar.a());
                J.e(view).add(eVar);
                J.g(view, 0);
            }
            sparseIntArray.put(0, iA);
        }
        if (this.f1660I && this.f1663L != 5) {
            J.j(view, e.f487j, new H.k(this, 5));
        }
        int i8 = this.f1663L;
        if (i8 == 3) {
            J.j(view, e.f486i, new H.k(this, this.b ? 4 : 6));
            return;
        }
        if (i8 == 4) {
            J.j(view, e.f485h, new H.k(this, this.b ? 3 : 6));
        } else {
            if (i8 != 6) {
                return;
            }
            J.j(view, e.f486i, new H.k(this, 4));
            J.j(view, e.f485h, new H.k(this, 3));
        }
    }

    public final void G(int i2, boolean z2) {
        F0.g gVar = this.f1687i;
        ValueAnimator valueAnimator = this.f1654B;
        if (i2 == 2) {
            return;
        }
        boolean z3 = this.f1663L == 3 && (this.f1702x || z());
        if (this.f1704z == z3 || gVar == null) {
            return;
        }
        this.f1704z = z3;
        if (!z2 || valueAnimator == null) {
            if (valueAnimator != null && valueAnimator.isRunning()) {
                valueAnimator.cancel();
            }
            gVar.m(this.f1704z ? s() : 1.0f);
            return;
        }
        if (valueAnimator.isRunning()) {
            valueAnimator.reverse();
        } else {
            valueAnimator.setFloatValues(gVar.f105a.f96i, z3 ? s() : 1.0f);
            valueAnimator.start();
        }
    }

    public final void H(boolean z2) {
        WeakReference weakReference = this.f1672U;
        if (weakReference == null) {
            return;
        }
        ViewParent parent = ((View) weakReference.get()).getParent();
        if (parent instanceof CoordinatorLayout) {
            CoordinatorLayout coordinatorLayout = (CoordinatorLayout) parent;
            int childCount = coordinatorLayout.getChildCount();
            if (z2) {
                if (this.f1680b0 != null) {
                    return;
                } else {
                    this.f1680b0 = new HashMap(childCount);
                }
            }
            for (int i2 = 0; i2 < childCount; i2++) {
                View childAt = coordinatorLayout.getChildAt(i2);
                if (childAt != this.f1672U.get() && z2) {
                    this.f1680b0.put(childAt, Integer.valueOf(childAt.getImportantForAccessibility()));
                }
            }
            if (z2) {
                return;
            }
            this.f1680b0 = null;
        }
    }

    public final void I() {
        View view;
        if (this.f1672U != null) {
            r();
            if (this.f1663L != 4 || (view = (View) this.f1672U.get()) == null) {
                return;
            }
            view.requestLayout();
        }
    }

    @Override // p039x.a
    public final void c(d dVar) {
        this.f1672U = null;
        this.f1664M = null;
    }

    @Override // p039x.a
    public final void e() {
        this.f1672U = null;
        this.f1664M = null;
    }

    @Override // p039x.a
    public final boolean f(CoordinatorLayout coordinatorLayout, View view, MotionEvent motionEvent) {
        int i2;
        f fVar;
        if (!view.isShown() || !this.f1662K) {
            this.f1665N = true;
            return false;
        }
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 0) {
            this.f1676Y = -1;
            this.f1677Z = -1;
            VelocityTracker velocityTracker = this.f1675X;
            if (velocityTracker != null) {
                velocityTracker.recycle();
                this.f1675X = null;
            }
        }
        if (this.f1675X == null) {
            this.f1675X = VelocityTracker.obtain();
        }
        this.f1675X.addMovement(motionEvent);
        if (actionMasked == 0) {
            int x2 = (int) motionEvent.getX();
            this.f1677Z = (int) motionEvent.getY();
            if (this.f1663L != 2) {
                WeakReference weakReference = this.f1673V;
                View view2 = weakReference != null ? (View) weakReference.get() : null;
                if (view2 != null && coordinatorLayout.o(view2, x2, this.f1677Z)) {
                    this.f1676Y = motionEvent.getPointerId(motionEvent.getActionIndex());
                    this.f1679a0 = true;
                }
            }
            this.f1665N = this.f1676Y == -1 && !coordinatorLayout.o(view, x2, this.f1677Z);
        } else if (actionMasked == 1 || actionMasked == 3) {
            this.f1679a0 = false;
            this.f1676Y = -1;
            if (this.f1665N) {
                this.f1665N = false;
                return false;
            }
        }
        if (!this.f1665N && (fVar = this.f1664M) != null && fVar.p(motionEvent)) {
            return true;
        }
        WeakReference weakReference2 = this.f1673V;
        View view3 = weakReference2 != null ? (View) weakReference2.get() : null;
        return (actionMasked != 2 || view3 == null || this.f1665N || this.f1663L == 1 || coordinatorLayout.o(view3, (int) motionEvent.getX(), (int) motionEvent.getY()) || this.f1664M == null || (i2 = this.f1677Z) == -1 || Math.abs(((float) i2) - motionEvent.getY()) <= ((float) this.f1664M.b)) ? false : true;
    }

    @Override // p039x.a
    public final boolean g(CoordinatorLayout coordinatorLayout, View view, int i2) {
        int i3 = this.f1690l;
        F0.g gVar = this.f1687i;
        WeakHashMap weakHashMap = J.f401a;
        if (coordinatorLayout.getFitsSystemWindows() && !view.getFitsSystemWindows()) {
            view.setFitsSystemWindows(true);
        }
        if (this.f1672U == null) {
            this.g = coordinatorLayout.getResources().getDimensionPixelSize(R.dimen.design_bottom_sheet_peek_height_min);
            int i4 = Build.VERSION.SDK_INT;
            boolean z2 = (i4 < 29 || this.f1692n || this.f) ? false : true;
            if (this.f1693o || this.f1694p || this.f1695q || this.f1697s || this.f1698t || this.f1699u || z2) {
                I.f fVar = new I.f(this, z2);
                int paddingStart = view.getPaddingStart();
                view.getPaddingTop();
                int paddingEnd = view.getPaddingEnd();
                int paddingBottom = view.getPaddingBottom();
                m mVar = new m();
                mVar.f3580a = paddingStart;
                mVar.b = paddingEnd;
                mVar.f3581c = paddingBottom;
                B.l(view, new i(fVar, 23, mVar));
                if (view.isAttachedToWindow()) {
                    AbstractC0033z.c(view);
                } else {
                    view.addOnAttachStateChangeListener(new l());
                }
            }
            C0012d c0012d = new C0012d(view);
            if (i4 >= 30) {
                view.setWindowInsetsAnimationCallback(new S(c0012d));
            } else {
                PathInterpolator pathInterpolator = P.f413e;
                Object tag = view.getTag(R.id.tag_on_apply_window_listener);
                View.OnApplyWindowInsetsListener o2 = new O(view, c0012d);
                view.setTag(R.id.tag_window_insets_animation_callback, o2);
                if (tag == null) {
                    view.setOnApplyWindowInsetsListener(o2);
                }
            }
            this.f1672U = new WeakReference(view);
            Context context = view.getContext();
            A.a.m0(context, R.attr.motionEasingStandardDecelerateInterpolator, new PathInterpolator(0.0f, 0.0f, 0.0f, 1.0f));
            A.a.l0(context, R.attr.motionDurationMedium2, 300);
            A.a.l0(context, R.attr.motionDurationShort3, 150);
            A.a.l0(context, R.attr.motionDurationShort2, 100);
            Resources resources = view.getResources();
            resources.getDimension(R.dimen.m3_back_progress_bottom_container_max_scale_x_distance);
            resources.getDimension(R.dimen.m3_back_progress_bottom_container_max_scale_y_distance);
            if (gVar != null) {
                view.setBackground(gVar);
                float fE = this.f1659H;
                if (fE == -1.0f) {
                    fE = B.e(view);
                }
                gVar.k(fE);
            } else {
                ColorStateList colorStateList = this.f1688j;
                if (colorStateList != null) {
                    B.i(view, colorStateList);
                }
            }
            F();
            if (view.getImportantForAccessibility() == 0) {
                view.setImportantForAccessibility(1);
            }
        }
        if (this.f1664M == null) {
            this.f1664M = new f(coordinatorLayout.getContext(), coordinatorLayout, this.f1684d0);
        }
        int top = view.getTop();
        coordinatorLayout.q(view, i2);
        this.f1670S = coordinatorLayout.getWidth();
        this.f1671T = coordinatorLayout.getHeight();
        int height = view.getHeight();
        this.f1669R = height;
        int iMin = this.f1671T;
        int i5 = iMin - height;
        int i6 = this.f1701w;
        if (i5 < i6) {
            if (this.f1696r) {
                if (i3 != -1) {
                    iMin = Math.min(iMin, i3);
                }
                this.f1669R = iMin;
            } else {
                int iMin2 = iMin - i6;
                if (i3 != -1) {
                    iMin2 = Math.min(iMin2, i3);
                }
                this.f1669R = iMin2;
            }
        }
        this.f1656D = Math.max(0, this.f1671T - this.f1669R);
        this.f1657E = (int) ((1.0f - this.F) * this.f1671T);
        r();
        int i7 = this.f1663L;
        if (i7 == 3) {
            view.offsetTopAndBottom(x());
        } else if (i7 == 6) {
            view.offsetTopAndBottom(this.f1657E);
        } else if (this.f1660I && i7 == 5) {
            view.offsetTopAndBottom(this.f1671T);
        } else if (i7 == 4) {
            view.offsetTopAndBottom(this.f1658G);
        } else if (i7 == 1 || i7 == 2) {
            view.offsetTopAndBottom(top - view.getTop());
        }
        G(this.f1663L, false);
        this.f1673V = new WeakReference(v(view));
        ArrayList arrayList = this.f1674W;
        if (arrayList.size() <= 0) {
            return true;
        }
        arrayList.get(0).getClass();
        throw new ClassCastException();
    }

    @Override // p039x.a
    public final boolean h(CoordinatorLayout coordinatorLayout, View view, int i2, int i3, int i4) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        view.measure(w(i2, coordinatorLayout.getPaddingRight() + coordinatorLayout.getPaddingLeft() + marginLayoutParams.leftMargin + marginLayoutParams.rightMargin + i3, this.f1689k, marginLayoutParams.width), w(i4, coordinatorLayout.getPaddingBottom() + coordinatorLayout.getPaddingTop() + marginLayoutParams.topMargin + marginLayoutParams.bottomMargin, this.f1690l, marginLayoutParams.height));
        return true;
    }

    @Override // p039x.a
    public final boolean i(View view) {
        WeakReference weakReference = this.f1673V;
        return (weakReference == null || view != weakReference.get() || this.f1663L == 3) ? false : true;
    }

    @Override // p039x.a
    public final void j(CoordinatorLayout coordinatorLayout, View view, View view2, int i2, int i3, int[] iArr, int i4) {
        boolean z2 = this.f1662K;
        if (i4 == 1) {
            return;
        }
        WeakReference weakReference = this.f1673V;
        if (view2 != (weakReference != null ? (View) weakReference.get() : null)) {
            return;
        }
        int top = view.getTop();
        int i5 = top - i3;
        if (i3 > 0) {
            if (i5 < x()) {
                int iX = top - x();
                iArr[1] = iX;
                WeakHashMap weakHashMap = J.f401a;
                view.offsetTopAndBottom(-iX);
                C(3);
            } else {
                if (!z2) {
                    return;
                }
                iArr[1] = i3;
                WeakHashMap weakHashMap2 = J.f401a;
                view.offsetTopAndBottom(-i3);
                C(1);
            }
        } else if (i3 < 0 && !view2.canScrollVertically(-1)) {
            int i6 = this.f1658G;
            if (i5 > i6 && !this.f1660I) {
                int i7 = top - i6;
                iArr[1] = i7;
                WeakHashMap weakHashMap3 = J.f401a;
                view.offsetTopAndBottom(-i7);
                C(4);
            } else {
                if (!z2) {
                    return;
                }
                iArr[1] = i3;
                WeakHashMap weakHashMap4 = J.f401a;
                view.offsetTopAndBottom(-i3);
                C(1);
            }
        }
        u(view.getTop());
        this.f1666O = i3;
        this.f1667P = true;
    }

    @Override // p039x.a
    public final void k(CoordinatorLayout coordinatorLayout, View view, int i2, int i3, int i4, int[] iArr) {
    }

    @Override // p039x.a
    public final void m(View view, Parcelable parcelable) {
        p026p0.a aVar = (p026p0.a) parcelable;
        int i2 = this.f1678a;
        if (i2 != 0) {
            if (i2 == -1 || (i2 & 1) == 1) {
                this.f1685e = aVar.f2925j;
            }
            if (i2 == -1 || (i2 & 2) == 2) {
                this.b = aVar.f2926k;
            }
            if (i2 == -1 || (i2 & 4) == 4) {
                this.f1660I = aVar.f2927l;
            }
            if (i2 == -1 || (i2 & 8) == 8) {
                this.f1661J = aVar.f2928m;
            }
        }
        int i3 = aVar.f2924i;
        if (i3 == 1 || i3 == 2) {
            this.f1663L = 4;
        } else {
            this.f1663L = i3;
        }
    }

    @Override // p039x.a
    public final Parcelable n(View view) {
        return new p026p0.a(View.BaseSavedState.EMPTY_STATE, this);
    }

    @Override // p039x.a
    public final boolean o(View view, int i2, int i3) {
        this.f1666O = 0;
        this.f1667P = false;
        return (i2 & 2) != 0;
    }

    /* JADX WARN: Code duplicated, block: B:30:0x0055  */
    /* JADX WARN: Code duplicated, block: B:32:0x005a  */
    /* JADX WARN: Code duplicated, block: B:34:0x0062  */
    /* JADX WARN: Code duplicated, block: B:37:0x0074  */
    /* JADX WARN: Code duplicated, block: B:39:0x0078  */
    /* JADX WARN: Code duplicated, block: B:42:0x0083  */
    /* JADX WARN: Code duplicated, block: B:45:0x0093  */
    /* JADX WARN: Code duplicated, block: B:47:0x0097  */
    /* JADX WARN: Code duplicated, block: B:48:0x0099  */
    /* JADX WARN: Code duplicated, block: B:50:0x00ae  */
    @Override // p039x.a
    public final void p(View view, View view2, int i2) {
        int top;
        int top2;
        int i3;
        float yVelocity;
        int i4 = 3;
        if (view.getTop() == x()) {
            C(3);
            return;
        }
        WeakReference weakReference = this.f1673V;
        if (weakReference != null && view2 == weakReference.get() && this.f1667P) {
            if (this.f1666O > 0) {
                if (!this.b && view.getTop() > this.f1657E) {
                    i4 = 6;
                }
            } else if (this.f1660I) {
                VelocityTracker velocityTracker = this.f1675X;
                if (velocityTracker == null) {
                    yVelocity = 0.0f;
                } else {
                    velocityTracker.computeCurrentVelocity(1000, this.f1681c);
                    yVelocity = this.f1675X.getYVelocity(this.f1676Y);
                }
                if (D(view, yVelocity)) {
                    i4 = 5;
                } else if (this.f1666O == 0) {
                    top2 = view.getTop();
                    if (this.b) {
                        i3 = this.f1657E;
                        if (top2 < i3) {
                            if (top2 >= Math.abs(top2 - this.f1658G)) {
                            }
                        } else if (Math.abs(top2 - i3) < Math.abs(top2 - this.f1658G)) {
                            i4 = 4;
                        }
                        i4 = 6;
                    } else if (Math.abs(top2 - this.f1656D) >= Math.abs(top2 - this.f1658G)) {
                        i4 = 4;
                    }
                } else {
                    if (!this.b) {
                        top = view.getTop();
                        if (Math.abs(top - this.f1657E) < Math.abs(top - this.f1658G)) {
                            i4 = 6;
                        }
                    }
                    i4 = 4;
                }
            } else if (this.f1666O == 0) {
                top2 = view.getTop();
                if (this.b) {
                    i3 = this.f1657E;
                    if (top2 < i3) {
                        if (top2 >= Math.abs(top2 - this.f1658G)) {
                        }
                    } else if (Math.abs(top2 - i3) < Math.abs(top2 - this.f1658G)) {
                        i4 = 4;
                    }
                    i4 = 6;
                } else if (Math.abs(top2 - this.f1656D) >= Math.abs(top2 - this.f1658G)) {
                    i4 = 4;
                }
            } else {
                if (!this.b) {
                    top = view.getTop();
                    if (Math.abs(top - this.f1657E) < Math.abs(top - this.f1658G)) {
                        i4 = 6;
                    }
                }
                i4 = 4;
            }
            E(view, i4, false);
            this.f1667P = false;
        }
    }

    @Override // p039x.a
    public final boolean q(View view, MotionEvent motionEvent) {
        if (!view.isShown()) {
            return false;
        }
        int actionMasked = motionEvent.getActionMasked();
        int i2 = this.f1663L;
        if (i2 == 1 && actionMasked == 0) {
            return true;
        }
        f fVar = this.f1664M;
        if (fVar != null && (this.f1662K || i2 == 1)) {
            fVar.j(motionEvent);
        }
        if (actionMasked == 0) {
            this.f1676Y = -1;
            this.f1677Z = -1;
            VelocityTracker velocityTracker = this.f1675X;
            if (velocityTracker != null) {
                velocityTracker.recycle();
                this.f1675X = null;
            }
        }
        if (this.f1675X == null) {
            this.f1675X = VelocityTracker.obtain();
        }
        this.f1675X.addMovement(motionEvent);
        if (this.f1664M != null && ((this.f1662K || this.f1663L == 1) && actionMasked == 2 && !this.f1665N)) {
            float fAbs = Math.abs(this.f1677Z - motionEvent.getY());
            f fVar2 = this.f1664M;
            if (fAbs > fVar2.b) {
                fVar2.b(view, motionEvent.getPointerId(motionEvent.getActionIndex()));
            }
        }
        return !this.f1665N;
    }

    public final void r() {
        int iT = t();
        if (this.b) {
            this.f1658G = Math.max(this.f1671T - iT, this.f1656D);
        } else {
            this.f1658G = this.f1671T - iT;
        }
    }

    /* JADX WARN: Code duplicated, block: B:21:0x0044  */
    public final float s() {
        WeakReference weakReference;
        WindowInsets rootWindowInsets;
        float f;
        float f2 = 0.0f;
        if (this.f1687i != null && (weakReference = this.f1672U) != null && weakReference.get() != null && Build.VERSION.SDK_INT >= 31) {
            View view = (View) this.f1672U.get();
            if (z() && (rootWindowInsets = view.getRootWindowInsets()) != null) {
                float fG = this.f1687i.g();
                RoundedCorner roundedCorner = rootWindowInsets.getRoundedCorner(0);
                if (roundedCorner != null) {
                    float radius = roundedCorner.getRadius();
                    if (radius <= 0.0f || fG <= 0.0f) {
                        f = 0.0f;
                    } else {
                        f = radius / fG;
                    }
                } else {
                    f = 0.0f;
                }
                F0.g gVar = this.f1687i;
                float fA = gVar.f105a.f91a.f.a(gVar.f());
                RoundedCorner roundedCorner2 = rootWindowInsets.getRoundedCorner(1);
                if (roundedCorner2 != null) {
                    float radius2 = roundedCorner2.getRadius();
                    if (radius2 > 0.0f && fA > 0.0f) {
                        f2 = radius2 / fA;
                    }
                }
                return Math.max(f, f2);
            }
        }
        return 0.0f;
    }

    public final int t() {
        int i2;
        if (this.f) {
            return Math.min(Math.max(this.g, this.f1671T - ((this.f1670S * 9) / 16)), this.f1669R) + this.f1700v;
        }
        return (this.f1692n || this.f1693o || (i2 = this.f1691m) <= 0) ? this.f1685e + this.f1700v : Math.max(this.f1685e, i2 + this.f1686h);
    }

    public final void u(int i2) {
        if (((View) this.f1672U.get()) != null) {
            ArrayList arrayList = this.f1674W;
            if (arrayList.isEmpty()) {
                return;
            }
            int i3 = this.f1658G;
            if (i2 <= i3 && i3 != x()) {
                x();
            }
            if (arrayList.size() <= 0) {
                return;
            }
            arrayList.get(0).getClass();
            throw new ClassCastException();
        }
    }

    public final int x() {
        if (this.b) {
            return this.f1656D;
        }
        return Math.max(this.f1655C, this.f1696r ? 0 : this.f1701w);
    }

    public final int y(int i2) {
        if (i2 == 3) {
            return x();
        }
        if (i2 == 4) {
            return this.f1658G;
        }
        if (i2 == 5) {
            return this.f1671T;
        }
        if (i2 == 6) {
            return this.f1657E;
        }
        throw new IllegalArgumentException(X.d.d("Invalid state to get top offset: ", i2));
    }

    public final boolean z() {
        WeakReference weakReference = this.f1672U;
        if (weakReference == null || weakReference.get() == null) {
            return false;
        }
        int[] iArr = new int[2];
        ((View) this.f1672U.get()).getLocationOnScreen(iArr);
        return iArr[1] == 0;
    }

    public BottomSheetBehavior(Context context, AttributeSet attributeSet) {
        int i2;
        int i3 = 2;
        this.f1678a = 0;
        this.b = true;
        this.f1689k = -1;
        this.f1690l = -1;
        this.f1653A = new g(this);
        this.F = 0.5f;
        this.f1659H = -1.0f;
        this.f1662K = true;
        this.f1663L = 4;
        this.f1668Q = 0.1f;
        this.f1674W = new ArrayList();
        this.f1677Z = -1;
        this.f1682c0 = new SparseIntArray();
        this.f1684d0 = new c(this, 1);
        this.f1686h = context.getResources().getDimensionPixelSize(R.dimen.mtrl_min_touch_target_size);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f2838a);
        if (typedArrayObtainStyledAttributes.hasValue(3)) {
            this.f1688j = A.a.F(context, typedArrayObtainStyledAttributes, 3);
        }
        if (typedArrayObtainStyledAttributes.hasValue(21)) {
            this.f1703y = k.b(context, attributeSet, R.attr.bottomSheetStyle, R.style.Widget_Design_BottomSheet_Modal).a();
        }
        k kVar = this.f1703y;
        if (kVar != null) {
            F0.g gVar = new F0.g(kVar);
            this.f1687i = gVar;
            gVar.i(context);
            ColorStateList colorStateList = this.f1688j;
            if (colorStateList != null) {
                this.f1687i.l(colorStateList);
            } else {
                TypedValue typedValue = new TypedValue();
                context.getTheme().resolveAttribute(android.R.attr.colorBackground, typedValue, true);
                this.f1687i.setTint(typedValue.data);
            }
        }
        ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(s(), 1.0f);
        this.f1654B = valueAnimatorOfFloat;
        valueAnimatorOfFloat.setDuration(500L);
        this.f1654B.addUpdateListener(new F(i3, this));
        this.f1659H = typedArrayObtainStyledAttributes.getDimension(2, -1.0f);
        if (typedArrayObtainStyledAttributes.hasValue(0)) {
            this.f1689k = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, -1);
        }
        if (typedArrayObtainStyledAttributes.hasValue(1)) {
            this.f1690l = typedArrayObtainStyledAttributes.getDimensionPixelSize(1, -1);
        }
        TypedValue typedValuePeekValue = typedArrayObtainStyledAttributes.peekValue(9);
        if (typedValuePeekValue != null && (i2 = typedValuePeekValue.data) == -1) {
            A(i2);
        } else {
            A(typedArrayObtainStyledAttributes.getDimensionPixelSize(9, -1));
        }
        boolean z2 = typedArrayObtainStyledAttributes.getBoolean(8, false);
        if (this.f1660I != z2) {
            this.f1660I = z2;
            if (!z2 && this.f1663L == 5) {
                B(4);
            }
            F();
        }
        this.f1692n = typedArrayObtainStyledAttributes.getBoolean(13, false);
        boolean z3 = typedArrayObtainStyledAttributes.getBoolean(6, true);
        if (this.b != z3) {
            this.b = z3;
            if (this.f1672U != null) {
                r();
            }
            C((this.b && this.f1663L == 6) ? 3 : this.f1663L);
            G(this.f1663L, true);
            F();
        }
        this.f1661J = typedArrayObtainStyledAttributes.getBoolean(12, false);
        this.f1662K = typedArrayObtainStyledAttributes.getBoolean(4, true);
        this.f1678a = typedArrayObtainStyledAttributes.getInt(10, 0);
        float f = typedArrayObtainStyledAttributes.getFloat(7, 0.5f);
        if (f > 0.0f && f < 1.0f) {
            this.F = f;
            if (this.f1672U != null) {
                this.f1657E = (int) ((1.0f - f) * this.f1671T);
            }
            TypedValue typedValuePeekValue2 = typedArrayObtainStyledAttributes.peekValue(5);
            if (typedValuePeekValue2 != null && typedValuePeekValue2.type == 16) {
                int i4 = typedValuePeekValue2.data;
                if (i4 >= 0) {
                    this.f1655C = i4;
                    G(this.f1663L, true);
                } else {
                    throw new IllegalArgumentException("offset must be greater than or equal to 0");
                }
            } else {
                int dimensionPixelOffset = typedArrayObtainStyledAttributes.getDimensionPixelOffset(5, 0);
                if (dimensionPixelOffset >= 0) {
                    this.f1655C = dimensionPixelOffset;
                    G(this.f1663L, true);
                } else {
                    throw new IllegalArgumentException("offset must be greater than or equal to 0");
                }
            }
            this.f1683d = typedArrayObtainStyledAttributes.getInt(11, 500);
            this.f1693o = typedArrayObtainStyledAttributes.getBoolean(17, false);
            this.f1694p = typedArrayObtainStyledAttributes.getBoolean(18, false);
            this.f1695q = typedArrayObtainStyledAttributes.getBoolean(19, false);
            this.f1696r = typedArrayObtainStyledAttributes.getBoolean(20, true);
            this.f1697s = typedArrayObtainStyledAttributes.getBoolean(14, false);
            this.f1698t = typedArrayObtainStyledAttributes.getBoolean(15, false);
            this.f1699u = typedArrayObtainStyledAttributes.getBoolean(16, false);
            this.f1702x = typedArrayObtainStyledAttributes.getBoolean(23, true);
            typedArrayObtainStyledAttributes.recycle();
            this.f1681c = ViewConfiguration.get(context).getScaledMaximumFlingVelocity();
            return;
        }
        throw new IllegalArgumentException("ratio must be a float value between 0 and 1");
    }
}
