package com.google.android.material.sidesheet;

import B.m;
import F0.g;
import F0.j;
import F0.k;
import G0.c;
import G0.e;
import K.B;
import K.J;
import L.p;
import P.f;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.MotionEvent;
import android.view.VelocityTracker;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewGroup;
import android.view.ViewParent;
import android.view.animation.PathInterpolator;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import com.fortid.cryptowallet.R;
import com.google.android.material.sidesheet.SideSheetBehavior;
import java.lang.ref.WeakReference;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.WeakHashMap;
import p039x.a;
import p039x.d;

/* JADX INFO: loaded from: classes.dex */
public class SideSheetBehavior<V extends View> extends a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public A.a f1845a;
    public final g b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ColorStateList f1846c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final k f1847d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final G0.g f1848e;
    public final float f;
    public final boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f1849h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public f f1850i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f1851j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final float f1852k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1853l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f1854m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f1855n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f1856o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public WeakReference f1857p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public WeakReference f1858q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final int f1859r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public VelocityTracker f1860s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public int f1861t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final LinkedHashSet f1862u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final c f1863v;

    public SideSheetBehavior() {
        this.f1848e = new G0.g(this);
        this.g = true;
        this.f1849h = 5;
        this.f1852k = 0.1f;
        this.f1859r = -1;
        this.f1862u = new LinkedHashSet();
        this.f1863v = new c(this, 0);
    }

    @Override // p039x.a
    public final void c(d dVar) {
        this.f1857p = null;
        this.f1850i = null;
    }

    @Override // p039x.a
    public final void e() {
        this.f1857p = null;
        this.f1850i = null;
    }

    @Override // p039x.a
    public final boolean f(CoordinatorLayout coordinatorLayout, View view, MotionEvent motionEvent) {
        f fVar;
        VelocityTracker velocityTracker;
        if ((!view.isShown() && J.d(view) == null) || !this.g) {
            this.f1851j = true;
            return false;
        }
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 0 && (velocityTracker = this.f1860s) != null) {
            velocityTracker.recycle();
            this.f1860s = null;
        }
        if (this.f1860s == null) {
            this.f1860s = VelocityTracker.obtain();
        }
        this.f1860s.addMovement(motionEvent);
        if (actionMasked == 0) {
            this.f1861t = (int) motionEvent.getX();
        } else if ((actionMasked == 1 || actionMasked == 3) && this.f1851j) {
            this.f1851j = false;
            return false;
        }
        return (this.f1851j || (fVar = this.f1850i) == null || !fVar.p(motionEvent)) ? false : true;
    }

    @Override // p039x.a
    public final boolean g(CoordinatorLayout coordinatorLayout, View view, int i2) {
        View view2;
        View view3;
        int i3;
        View viewFindViewById;
        int iO = 0;
        int i4 = 1;
        g gVar = this.b;
        WeakHashMap weakHashMap = J.f401a;
        if (coordinatorLayout.getFitsSystemWindows() && !view.getFitsSystemWindows()) {
            view.setFitsSystemWindows(true);
        }
        if (this.f1857p == null) {
            this.f1857p = new WeakReference(view);
            Context context = view.getContext();
            A.a.m0(context, R.attr.motionEasingStandardDecelerateInterpolator, new PathInterpolator(0.0f, 0.0f, 0.0f, 1.0f));
            A.a.l0(context, R.attr.motionDurationMedium2, 300);
            A.a.l0(context, R.attr.motionDurationShort3, 150);
            A.a.l0(context, R.attr.motionDurationShort2, 100);
            Resources resources = view.getResources();
            resources.getDimension(R.dimen.m3_back_progress_side_container_max_scale_x_distance_shrink);
            resources.getDimension(R.dimen.m3_back_progress_side_container_max_scale_x_distance_grow);
            resources.getDimension(R.dimen.m3_back_progress_side_container_max_scale_y_distance);
            if (gVar != null) {
                view.setBackground(gVar);
                float fE = this.f;
                if (fE == -1.0f) {
                    fE = B.e(view);
                }
                gVar.k(fE);
            } else {
                ColorStateList colorStateList = this.f1846c;
                if (colorStateList != null) {
                    B.i(view, colorStateList);
                }
            }
            int i5 = this.f1849h == 5 ? 4 : 0;
            if (view.getVisibility() != i5) {
                view.setVisibility(i5);
            }
            u();
            if (view.getImportantForAccessibility() == 0) {
                view.setImportantForAccessibility(1);
            }
            if (J.d(view) == null) {
                J.m(view, view.getResources().getString(R.string.side_sheet_accessibility_pane_title));
            }
        }
        int i6 = Gravity.getAbsoluteGravity(((d) view.getLayoutParams()).f3470c, i2) == 3 ? 1 : 0;
        A.a aVar = this.f1845a;
        if (aVar == null || aVar.Q() != i6) {
            k kVar = this.f1847d;
            d dVar = null;
            if (i6 == 0) {
                this.f1845a = new G0.a(this, i4);
                if (kVar != null) {
                    WeakReference weakReference = this.f1857p;
                    if (weakReference != null && (view3 = (View) weakReference.get()) != null && (view3.getLayoutParams() instanceof d)) {
                        dVar = (d) view3.getLayoutParams();
                    }
                    if (dVar == null || ((ViewGroup.MarginLayoutParams) dVar).rightMargin <= 0) {
                        j jVarE = kVar.e();
                        jVarE.f = new F0.a(0.0f);
                        jVarE.g = new F0.a(0.0f);
                        k kVarA = jVarE.a();
                        if (gVar != null) {
                            gVar.setShapeAppearanceModel(kVarA);
                        }
                    }
                }
            } else {
                if (i6 != 1) {
                    throw new IllegalArgumentException("Invalid sheet edge position value: " + i6 + ". Must be 0 or 1.");
                }
                this.f1845a = new G0.a(this, iO);
                if (kVar != null) {
                    WeakReference weakReference2 = this.f1857p;
                    if (weakReference2 != null && (view2 = (View) weakReference2.get()) != null && (view2.getLayoutParams() instanceof d)) {
                        dVar = (d) view2.getLayoutParams();
                    }
                    if (dVar == null || ((ViewGroup.MarginLayoutParams) dVar).leftMargin <= 0) {
                        j jVarE2 = kVar.e();
                        jVarE2.f128e = new F0.a(0.0f);
                        jVarE2.f129h = new F0.a(0.0f);
                        k kVarA2 = jVarE2.a();
                        if (gVar != null) {
                            gVar.setShapeAppearanceModel(kVarA2);
                        }
                    }
                }
            }
        }
        if (this.f1850i == null) {
            this.f1850i = new f(coordinatorLayout.getContext(), coordinatorLayout, this.f1863v);
        }
        int iO2 = this.f1845a.O(view);
        coordinatorLayout.q(view, i2);
        this.f1854m = coordinatorLayout.getWidth();
        this.f1855n = this.f1845a.P(coordinatorLayout);
        this.f1853l = view.getWidth();
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        this.f1856o = marginLayoutParams != null ? this.f1845a.g(marginLayoutParams) : 0;
        int i7 = this.f1849h;
        if (i7 == 1 || i7 == 2) {
            iO = iO2 - this.f1845a.O(view);
        } else if (i7 != 3) {
            if (i7 != 5) {
                throw new IllegalStateException("Unexpected value: " + this.f1849h);
            }
            iO = this.f1845a.K();
        }
        view.offsetLeftAndRight(iO);
        if (this.f1858q == null && (i3 = this.f1859r) != -1 && (viewFindViewById = coordinatorLayout.findViewById(i3)) != null) {
            this.f1858q = new WeakReference(viewFindViewById);
        }
        Iterator it = this.f1862u.iterator();
        while (it.hasNext()) {
            if (it.next() != null) {
                throw new ClassCastException();
            }
        }
        return true;
    }

    @Override // p039x.a
    public final boolean h(CoordinatorLayout coordinatorLayout, View view, int i2, int i3, int i4) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        view.measure(ViewGroup.getChildMeasureSpec(i2, coordinatorLayout.getPaddingRight() + coordinatorLayout.getPaddingLeft() + marginLayoutParams.leftMargin + marginLayoutParams.rightMargin + i3, marginLayoutParams.width), ViewGroup.getChildMeasureSpec(i4, coordinatorLayout.getPaddingBottom() + coordinatorLayout.getPaddingTop() + marginLayoutParams.topMargin + marginLayoutParams.bottomMargin, marginLayoutParams.height));
        return true;
    }

    @Override // p039x.a
    public final void m(View view, Parcelable parcelable) {
        int i2 = ((e) parcelable).f180i;
        if (i2 == 1 || i2 == 2) {
            i2 = 5;
        }
        this.f1849h = i2;
    }

    @Override // p039x.a
    public final Parcelable n(View view) {
        return new e(View.BaseSavedState.EMPTY_STATE, this);
    }

    @Override // p039x.a
    public final boolean q(View view, MotionEvent motionEvent) {
        VelocityTracker velocityTracker;
        if (!view.isShown()) {
            return false;
        }
        int actionMasked = motionEvent.getActionMasked();
        if (this.f1849h == 1 && actionMasked == 0) {
            return true;
        }
        if (s()) {
            this.f1850i.j(motionEvent);
        }
        if (actionMasked == 0 && (velocityTracker = this.f1860s) != null) {
            velocityTracker.recycle();
            this.f1860s = null;
        }
        if (this.f1860s == null) {
            this.f1860s = VelocityTracker.obtain();
        }
        this.f1860s.addMovement(motionEvent);
        if (s() && actionMasked == 2 && !this.f1851j && s()) {
            float fAbs = Math.abs(this.f1861t - motionEvent.getX());
            f fVar = this.f1850i;
            if (fAbs > fVar.b) {
                fVar.b(view, motionEvent.getPointerId(motionEvent.getActionIndex()));
            }
        }
        return !this.f1851j;
    }

    public final void r(int i2) {
        View view;
        if (this.f1849h == i2) {
            return;
        }
        this.f1849h = i2;
        WeakReference weakReference = this.f1857p;
        if (weakReference == null || (view = (View) weakReference.get()) == null) {
            return;
        }
        int i3 = this.f1849h == 5 ? 4 : 0;
        if (view.getVisibility() != i3) {
            view.setVisibility(i3);
        }
        Iterator it = this.f1862u.iterator();
        if (it.hasNext()) {
            it.next().getClass();
            throw new ClassCastException();
        }
        u();
    }

    public final boolean s() {
        return this.f1850i != null && (this.g || this.f1849h == 1);
    }

    /* JADX WARN: Code restructure failed: missing block: B:14:0x002d, code lost:
    
        if (r1.o(r0, r3.getTop()) != false) goto L24;
     */
    /* JADX WARN: Code restructure failed: missing block: B:23:0x004b, code lost:
    
        if (r3 != false) goto L24;
     */
    /* JADX WARN: Code restructure failed: missing block: B:24:0x004d, code lost:
    
        r(2);
        r2.f1848e.a(r4);
     */
    /* JADX WARN: Code restructure failed: missing block: B:27:?, code lost:
    
        return;
     */
    /*
        Code decompiled incorrectly, please refer to instructions dump.
        To view partially-correct add '--show-bad-code' argument
    */
    public final void t(android.view.View r3, int r4, boolean r5) {
        /*
            r2 = this;
            r0 = 3
            if (r4 == r0) goto L19
            r0 = 5
            if (r4 != r0) goto Ld
            A.a r0 = r2.f1845a
            int r0 = r0.K()
            goto L1f
        Ld:
            java.lang.IllegalArgumentException r3 = new java.lang.IllegalArgumentException
            java.lang.String r5 = "Invalid state to get outer edge offset: "
            java.lang.String r4 = X.d.d(r5, r4)
            r3.<init>(r4)
            throw r3
        L19:
            A.a r0 = r2.f1845a
            int r0 = r0.J()
        L1f:
            P.f r1 = r2.f1850i
            if (r1 == 0) goto L57
            if (r5 == 0) goto L30
            int r3 = r3.getTop()
            boolean r3 = r1.o(r0, r3)
            if (r3 == 0) goto L57
            goto L4d
        L30:
            int r5 = r3.getTop()
            r1.f574r = r3
            r3 = -1
            r1.f561c = r3
            r3 = 0
            boolean r3 = r1.h(r0, r5, r3, r3)
            if (r3 != 0) goto L4b
            int r5 = r1.f560a
            if (r5 != 0) goto L4b
            android.view.View r5 = r1.f574r
            if (r5 == 0) goto L4b
            r5 = 0
            r1.f574r = r5
        L4b:
            if (r3 == 0) goto L57
        L4d:
            r3 = 2
            r2.r(r3)
            G0.g r3 = r2.f1848e
            r3.a(r4)
            goto L5a
        L57:
            r2.r(r4)
        L5a:
            return
        */
        throw new UnsupportedOperationException("Method not decompiled: com.google.android.material.sidesheet.SideSheetBehavior.t(android.view.View, int, boolean):void");
    }

    public final void u() {
        View view;
        WeakReference weakReference = this.f1857p;
        if (weakReference == null || (view = (View) weakReference.get()) == null) {
            return;
        }
        J.i(view, 262144);
        J.g(view, 0);
        J.i(view, 1048576);
        J.g(view, 0);
        final int i2 = 5;
        if (this.f1849h != 5) {
            J.j(view, L.e.f487j, new p() { // from class: G0.b
                /* JADX WARN: Code duplicated, block: B:19:0x003e  */
                @Override // L.p
                public final boolean k(View view2) {
                    int i3 = 1;
                    SideSheetBehavior sideSheetBehavior = this.f177a;
                    sideSheetBehavior.getClass();
                    int i4 = i2;
                    if (i4 == 1 || i4 == 2) {
                        StringBuilder sb = new StringBuilder("STATE_");
                        sb.append(i4 == 1 ? "DRAGGING" : "SETTLING");
                        sb.append(" should not be set externally.");
                        throw new IllegalArgumentException(sb.toString());
                    }
                    WeakReference weakReference2 = sideSheetBehavior.f1857p;
                    if (weakReference2 == null || weakReference2.get() == null) {
                        sideSheetBehavior.r(i4);
                    } else {
                        View view3 = (View) sideSheetBehavior.f1857p.get();
                        m mVar = new m(sideSheetBehavior, i4, i3);
                        ViewParent parent = view3.getParent();
                        if (parent == null || !parent.isLayoutRequested()) {
                            mVar.run();
                        } else {
                            WeakHashMap weakHashMap = J.f401a;
                            if (view3.isAttachedToWindow()) {
                                view3.post(mVar);
                            } else {
                                mVar.run();
                            }
                        }
                    }
                    return true;
                }
            });
        }
        final int i3 = 3;
        if (this.f1849h != 3) {
            J.j(view, L.e.f485h, new p() { // from class: G0.b
                /* JADX WARN: Code duplicated, block: B:19:0x003e  */
                @Override // L.p
                public final boolean k(View view2) {
                    int i4 = 1;
                    SideSheetBehavior sideSheetBehavior = this.f177a;
                    sideSheetBehavior.getClass();
                    int i5 = i3;
                    if (i5 == 1 || i5 == 2) {
                        StringBuilder sb = new StringBuilder("STATE_");
                        sb.append(i5 == 1 ? "DRAGGING" : "SETTLING");
                        sb.append(" should not be set externally.");
                        throw new IllegalArgumentException(sb.toString());
                    }
                    WeakReference weakReference2 = sideSheetBehavior.f1857p;
                    if (weakReference2 == null || weakReference2.get() == null) {
                        sideSheetBehavior.r(i5);
                    } else {
                        View view3 = (View) sideSheetBehavior.f1857p.get();
                        m mVar = new m(sideSheetBehavior, i5, i4);
                        ViewParent parent = view3.getParent();
                        if (parent == null || !parent.isLayoutRequested()) {
                            mVar.run();
                        } else {
                            WeakHashMap weakHashMap = J.f401a;
                            if (view3.isAttachedToWindow()) {
                                view3.post(mVar);
                            } else {
                                mVar.run();
                            }
                        }
                    }
                    return true;
                }
            });
        }
    }

    public SideSheetBehavior(Context context, AttributeSet attributeSet) {
        this.f1848e = new G0.g(this);
        this.g = true;
        this.f1849h = 5;
        this.f1852k = 0.1f;
        this.f1859r = -1;
        this.f1862u = new LinkedHashSet();
        this.f1863v = new c(this, 0);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f2859y);
        if (typedArrayObtainStyledAttributes.hasValue(3)) {
            this.f1846c = A.a.F(context, typedArrayObtainStyledAttributes, 3);
        }
        if (typedArrayObtainStyledAttributes.hasValue(6)) {
            this.f1847d = k.b(context, attributeSet, 0, R.style.Widget_Material3_SideSheet).a();
        }
        if (typedArrayObtainStyledAttributes.hasValue(5)) {
            int resourceId = typedArrayObtainStyledAttributes.getResourceId(5, -1);
            this.f1859r = resourceId;
            WeakReference weakReference = this.f1858q;
            if (weakReference != null) {
                weakReference.clear();
            }
            this.f1858q = null;
            WeakReference weakReference2 = this.f1857p;
            if (weakReference2 != null) {
                View view = (View) weakReference2.get();
                if (resourceId != -1) {
                    WeakHashMap weakHashMap = J.f401a;
                    if (view.isLaidOut()) {
                        view.requestLayout();
                    }
                }
            }
        }
        k kVar = this.f1847d;
        if (kVar != null) {
            g gVar = new g(kVar);
            this.b = gVar;
            gVar.i(context);
            ColorStateList colorStateList = this.f1846c;
            if (colorStateList != null) {
                this.b.l(colorStateList);
            } else {
                TypedValue typedValue = new TypedValue();
                context.getTheme().resolveAttribute(android.R.attr.colorBackground, typedValue, true);
                this.b.setTint(typedValue.data);
            }
        }
        this.f = typedArrayObtainStyledAttributes.getDimension(2, -1.0f);
        this.g = typedArrayObtainStyledAttributes.getBoolean(4, true);
        typedArrayObtainStyledAttributes.recycle();
        ViewConfiguration.get(context).getScaledMaximumFlingVelocity();
    }
}
