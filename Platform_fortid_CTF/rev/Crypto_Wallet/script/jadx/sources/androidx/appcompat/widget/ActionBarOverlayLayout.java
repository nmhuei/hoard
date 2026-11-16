package androidx.appcompat.widget;

import C.d;
import I0.m;
import K.AbstractC0033z;
import K.B;
import K.C0022n;
import K.InterfaceC0020l;
import K.InterfaceC0021m;
import K.J;
import K.W;
import K.X;
import K.Y;
import K.Z;
import K.f0;
import K.h0;
import P.e;
import android.annotation.SuppressLint;
import android.content.Context;
import android.content.res.Configuration;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.util.AttributeSet;
import android.util.Log;
import android.view.KeyEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewPropertyAnimator;
import android.view.Window;
import android.view.WindowInsets;
import android.widget.OverScroller;
import com.fortid.cryptowallet.R;
import java.util.WeakHashMap;
import p009h.j;
import p011i.x;
import p013j.C0120e;
import p013j.C0122f;
import p013j.C0132k;
import p013j.InterfaceC0118d;
import p013j.InterfaceC0133k0;
import p013j.InterfaceC0135l0;
import p013j.RunnableC0116c;
import p013j.Y0;
import p013j.d1;

/* JADX INFO: loaded from: classes.dex */
@SuppressLint({"UnknownNullness"})
public class ActionBarOverlayLayout extends ViewGroup implements InterfaceC0133k0, InterfaceC0020l, InterfaceC0021m {

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public static final int[] f1029C = {R.attr.actionBarSize, android.R.attr.windowContentOverlay};

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public static final h0 f1030D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public static final Rect f1031E;

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public final C0022n f1032A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final C0122f f1033B;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f1034a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ContentFrameLayout f1035c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ActionBarContainer f1036d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public InterfaceC0135l0 f1037e;
    public Drawable f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f1038h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f1039i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f1040j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f1041k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1042l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final Rect f1043m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final Rect f1044n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final Rect f1045o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final Rect f1046p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public h0 f1047q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public h0 f1048r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public h0 f1049s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public h0 f1050t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public InterfaceC0118d f1051u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public OverScroller f1052v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public ViewPropertyAnimator f1053w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final m f1054x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final RunnableC0116c f1055y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final RunnableC0116c f1056z;

    static {
        Z x2;
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 30) {
            x2 = new Y();
        } else {
            x2 = i2 >= 29 ? new X() : new W();
        }
        x2.g(d.b(0, 1, 0, 1));
        f1030D = x2.b();
        f1031E = new Rect();
    }

    public ActionBarOverlayLayout(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.b = 0;
        this.f1043m = new Rect();
        this.f1044n = new Rect();
        this.f1045o = new Rect();
        this.f1046p = new Rect();
        new Rect();
        new Rect();
        new Rect();
        new Rect();
        h0 h0Var = h0.b;
        this.f1047q = h0Var;
        this.f1048r = h0Var;
        this.f1049s = h0Var;
        this.f1050t = h0Var;
        this.f1054x = new m(4, this);
        this.f1055y = new RunnableC0116c(this, 0);
        this.f1056z = new RunnableC0116c(this, 1);
        i(context);
        this.f1032A = new C0022n();
        C0122f c0122f = new C0122f(context);
        c0122f.setWillNotDraw(true);
        this.f1033B = c0122f;
        addView(c0122f);
    }

    public static boolean g(View view, Rect rect, boolean z2) {
        boolean z3;
        C0120e c0120e = (C0120e) view.getLayoutParams();
        int i2 = ((ViewGroup.MarginLayoutParams) c0120e).leftMargin;
        int i3 = rect.left;
        if (i2 != i3) {
            ((ViewGroup.MarginLayoutParams) c0120e).leftMargin = i3;
            z3 = true;
        } else {
            z3 = false;
        }
        int i4 = ((ViewGroup.MarginLayoutParams) c0120e).topMargin;
        int i5 = rect.top;
        if (i4 != i5) {
            ((ViewGroup.MarginLayoutParams) c0120e).topMargin = i5;
            z3 = true;
        }
        int i6 = ((ViewGroup.MarginLayoutParams) c0120e).rightMargin;
        int i7 = rect.right;
        if (i6 != i7) {
            ((ViewGroup.MarginLayoutParams) c0120e).rightMargin = i7;
            z3 = true;
        }
        if (z2) {
            int i8 = ((ViewGroup.MarginLayoutParams) c0120e).bottomMargin;
            int i9 = rect.bottom;
            if (i8 != i9) {
                ((ViewGroup.MarginLayoutParams) c0120e).bottomMargin = i9;
                return true;
            }
        }
        return z3;
    }

    @Override // K.InterfaceC0020l
    public final void a(View view, View view2, int i2, int i3) {
        if (i3 == 0) {
            onNestedScrollAccepted(view, view2, i2);
        }
    }

    @Override // K.InterfaceC0021m
    public final void b(View view, int i2, int i3, int i4, int i5, int i6, int[] iArr) {
        c(view, i2, i3, i4, i5, i6);
    }

    @Override // K.InterfaceC0020l
    public final void c(View view, int i2, int i3, int i4, int i5, int i6) {
        if (i6 == 0) {
            onNestedScroll(view, i2, i3, i4, i5);
        }
    }

    @Override // android.view.ViewGroup
    public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return layoutParams instanceof C0120e;
    }

    @Override // K.InterfaceC0020l
    public final void d(View view, int i2) {
        if (i2 == 0) {
            onStopNestedScroll(view);
        }
    }

    @Override // android.view.View
    public final void draw(Canvas canvas) {
        int translationY;
        super.draw(canvas);
        if (this.f != null) {
            if (this.f1036d.getVisibility() == 0) {
                translationY = (int) (this.f1036d.getTranslationY() + this.f1036d.getBottom() + 0.5f);
            } else {
                translationY = 0;
            }
            this.f.setBounds(0, translationY, getWidth(), this.f.getIntrinsicHeight() + translationY);
            this.f.draw(canvas);
        }
    }

    @Override // K.InterfaceC0020l
    public final void e(View view, int i2, int i3, int[] iArr, int i4) {
    }

    @Override // K.InterfaceC0020l
    public final boolean f(View view, View view2, int i2, int i3) {
        return i3 == 0 && onStartNestedScroll(view, view2, i2);
    }

    @Override // android.view.View
    public final boolean fitSystemWindows(Rect rect) {
        return super.fitSystemWindows(rect);
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateDefaultLayoutParams() {
        return new C0120e(-1, -1);
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        return new C0120e(getContext(), attributeSet);
    }

    public int getActionBarHideOffset() {
        ActionBarContainer actionBarContainer = this.f1036d;
        if (actionBarContainer != null) {
            return -((int) actionBarContainer.getTranslationY());
        }
        return 0;
    }

    @Override // android.view.ViewGroup
    public int getNestedScrollAxes() {
        C0022n c0022n = this.f1032A;
        return c0022n.b | c0022n.f467a;
    }

    public CharSequence getTitle() {
        k();
        return ((d1) this.f1037e).f2703a.getTitle();
    }

    public final void h() {
        removeCallbacks(this.f1055y);
        removeCallbacks(this.f1056z);
        ViewPropertyAnimator viewPropertyAnimator = this.f1053w;
        if (viewPropertyAnimator != null) {
            viewPropertyAnimator.cancel();
        }
    }

    public final void i(Context context) {
        TypedArray typedArrayObtainStyledAttributes = getContext().getTheme().obtainStyledAttributes(f1029C);
        this.f1034a = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, 0);
        Drawable drawable = typedArrayObtainStyledAttributes.getDrawable(1);
        this.f = drawable;
        setWillNotDraw(drawable == null);
        typedArrayObtainStyledAttributes.recycle();
        this.f1052v = new OverScroller(context);
    }

    public final void j(int i2) {
        k();
        if (i2 == 2) {
            ((d1) this.f1037e).getClass();
            Log.i("ToolbarWidgetWrapper", "Progress display unsupported");
        } else if (i2 == 5) {
            ((d1) this.f1037e).getClass();
            Log.i("ToolbarWidgetWrapper", "Progress display unsupported");
        } else {
            if (i2 != 109) {
                return;
            }
            setOverlayMode(true);
        }
    }

    public final void k() {
        InterfaceC0135l0 wrapper;
        if (this.f1035c == null) {
            this.f1035c = (ContentFrameLayout) findViewById(R.id.action_bar_activity_content);
            this.f1036d = (ActionBarContainer) findViewById(R.id.action_bar_container);
            KeyEvent.Callback callbackFindViewById = findViewById(R.id.action_bar);
            if (callbackFindViewById instanceof InterfaceC0135l0) {
                wrapper = (InterfaceC0135l0) callbackFindViewById;
            } else {
                if (!(callbackFindViewById instanceof Toolbar)) {
                    throw new IllegalStateException("Can't make a decor toolbar out of ".concat(callbackFindViewById.getClass().getSimpleName()));
                }
                wrapper = ((Toolbar) callbackFindViewById).getWrapper();
            }
            this.f1037e = wrapper;
        }
    }

    public final void l(p011i.m mVar, x xVar) {
        k();
        d1 d1Var = (d1) this.f1037e;
        C0132k c0132k = d1Var.f2712m;
        Toolbar toolbar = d1Var.f2703a;
        if (c0132k == null) {
            d1Var.f2712m = new C0132k(toolbar.getContext());
        }
        C0132k c0132k2 = d1Var.f2712m;
        c0132k2.f2738e = xVar;
        if (mVar == null && toolbar.f1093a == null) {
            return;
        }
        toolbar.f();
        p011i.m mVar2 = toolbar.f1093a.f1057p;
        if (mVar2 == mVar) {
            return;
        }
        if (mVar2 != null) {
            mVar2.r(toolbar.f1086K);
            mVar2.r(toolbar.f1087L);
        }
        if (toolbar.f1087L == null) {
            toolbar.f1087L = new Y0(toolbar);
        }
        c0132k2.f2748q = true;
        if (mVar != null) {
            mVar.b(c0132k2, toolbar.f1099j);
            mVar.b(toolbar.f1087L, toolbar.f1099j);
        } else {
            c0132k2.g(toolbar.f1099j, null);
            toolbar.f1087L.g(toolbar.f1099j, null);
            c0132k2.c();
            toolbar.f1087L.c();
        }
        toolbar.f1093a.setPopupTheme(toolbar.f1100k);
        toolbar.f1093a.setPresenter(c0132k2);
        toolbar.f1086K = c0132k2;
        toolbar.u();
    }

    @Override // android.view.View
    public final WindowInsets onApplyWindowInsets(WindowInsets windowInsets) {
        k();
        h0 h0VarG = h0.g(this, windowInsets);
        boolean zG = g(this.f1036d, new Rect(h0VarG.b(), h0VarG.d(), h0VarG.c(), h0VarG.a()), false);
        WeakHashMap weakHashMap = J.f401a;
        Rect rect = this.f1043m;
        B.b(this, h0VarG, rect);
        int i2 = rect.left;
        int i3 = rect.top;
        int i4 = rect.right;
        int i5 = rect.bottom;
        f0 f0Var = h0VarG.f456a;
        h0 h0VarL = f0Var.l(i2, i3, i4, i5);
        this.f1047q = h0VarL;
        boolean z2 = true;
        if (!this.f1048r.equals(h0VarL)) {
            this.f1048r = this.f1047q;
            zG = true;
        }
        Rect rect2 = this.f1044n;
        if (rect2.equals(rect)) {
            z2 = zG;
        } else {
            rect2.set(rect);
        }
        if (z2) {
            requestLayout();
        }
        return f0Var.a().f456a.c().f456a.b().f();
    }

    @Override // android.view.View
    public final void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        i(getContext());
        WeakHashMap weakHashMap = J.f401a;
        AbstractC0033z.c(this);
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        h();
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        int childCount = getChildCount();
        int paddingLeft = getPaddingLeft();
        int paddingTop = getPaddingTop();
        for (int i6 = 0; i6 < childCount; i6++) {
            View childAt = getChildAt(i6);
            if (childAt.getVisibility() != 8) {
                C0120e c0120e = (C0120e) childAt.getLayoutParams();
                int measuredWidth = childAt.getMeasuredWidth();
                int measuredHeight = childAt.getMeasuredHeight();
                int i7 = ((ViewGroup.MarginLayoutParams) c0120e).leftMargin + paddingLeft;
                int i8 = ((ViewGroup.MarginLayoutParams) c0120e).topMargin + paddingTop;
                childAt.layout(i7, i8, measuredWidth + i7, measuredHeight + i8);
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:22:0x00aa  */
    /* JADX WARN: Code duplicated, block: B:24:0x00cf  */
    /* JADX WARN: Code duplicated, block: B:25:0x00d5  */
    /* JADX WARN: Code duplicated, block: B:27:0x00d9  */
    /* JADX WARN: Code duplicated, block: B:28:0x00df  */
    @Override // android.view.View
    public final void onMeasure(int i2, int i3) {
        int measuredHeight;
        h0 h0Var;
        int i4;
        Z w2;
        k();
        measureChildWithMargins(this.f1036d, i2, 0, i3, 0);
        C0120e c0120e = (C0120e) this.f1036d.getLayoutParams();
        int iMax = Math.max(0, this.f1036d.getMeasuredWidth() + ((ViewGroup.MarginLayoutParams) c0120e).leftMargin + ((ViewGroup.MarginLayoutParams) c0120e).rightMargin);
        int iMax2 = Math.max(0, this.f1036d.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) c0120e).topMargin + ((ViewGroup.MarginLayoutParams) c0120e).bottomMargin);
        int iCombineMeasuredStates = View.combineMeasuredStates(0, this.f1036d.getMeasuredState());
        WeakHashMap weakHashMap = J.f401a;
        boolean z2 = (getWindowSystemUiVisibility() & 256) != 0;
        if (z2) {
            measuredHeight = this.f1034a;
            if (this.f1038h && this.f1036d.getTabContainer() != null) {
                measuredHeight += this.f1034a;
            }
        } else {
            measuredHeight = this.f1036d.getVisibility() != 8 ? this.f1036d.getMeasuredHeight() : 0;
        }
        Rect rect = this.f1043m;
        Rect rect2 = this.f1045o;
        rect2.set(rect);
        this.f1049s = this.f1047q;
        if (this.g || z2) {
            d dVarB = d.b(this.f1049s.b(), this.f1049s.d() + measuredHeight, this.f1049s.c(), this.f1049s.a());
            h0Var = this.f1049s;
            i4 = Build.VERSION.SDK_INT;
            if (i4 >= 30) {
                w2 = new Y(h0Var);
            } else if (i4 >= 29) {
                w2 = new X(h0Var);
            } else {
                w2 = new W(h0Var);
            }
            w2.g(dVarB);
            this.f1049s = w2.b();
        } else {
            C0122f c0122f = this.f1033B;
            h0 h0Var2 = f1030D;
            Rect rect3 = this.f1046p;
            B.b(c0122f, h0Var2, rect3);
            if (rect3.equals(f1031E)) {
                d dVarB2 = d.b(this.f1049s.b(), this.f1049s.d() + measuredHeight, this.f1049s.c(), this.f1049s.a());
                h0Var = this.f1049s;
                i4 = Build.VERSION.SDK_INT;
                if (i4 >= 30) {
                    w2 = new Y(h0Var);
                } else if (i4 >= 29) {
                    w2 = new X(h0Var);
                } else {
                    w2 = new W(h0Var);
                }
                w2.g(dVarB2);
                this.f1049s = w2.b();
            } else {
                rect2.top += measuredHeight;
                rect2.bottom = rect2.bottom;
                this.f1049s = this.f1049s.f456a.l(0, measuredHeight, 0, 0);
            }
        }
        g(this.f1035c, rect2, true);
        if (!this.f1050t.equals(this.f1049s)) {
            h0 h0Var3 = this.f1049s;
            this.f1050t = h0Var3;
            ContentFrameLayout contentFrameLayout = this.f1035c;
            WindowInsets windowInsetsF = h0Var3.f();
            if (windowInsetsF != null) {
                WindowInsets windowInsetsA = AbstractC0033z.a(contentFrameLayout, windowInsetsF);
                if (!windowInsetsA.equals(windowInsetsF)) {
                    h0.g(contentFrameLayout, windowInsetsA);
                }
            }
        }
        measureChildWithMargins(this.f1035c, i2, 0, i3, 0);
        C0120e c0120e2 = (C0120e) this.f1035c.getLayoutParams();
        int iMax3 = Math.max(iMax, this.f1035c.getMeasuredWidth() + ((ViewGroup.MarginLayoutParams) c0120e2).leftMargin + ((ViewGroup.MarginLayoutParams) c0120e2).rightMargin);
        int iMax4 = Math.max(iMax2, this.f1035c.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) c0120e2).topMargin + ((ViewGroup.MarginLayoutParams) c0120e2).bottomMargin);
        int iCombineMeasuredStates2 = View.combineMeasuredStates(iCombineMeasuredStates, this.f1035c.getMeasuredState());
        setMeasuredDimension(View.resolveSizeAndState(Math.max(getPaddingRight() + getPaddingLeft() + iMax3, getSuggestedMinimumWidth()), i2, iCombineMeasuredStates2), View.resolveSizeAndState(Math.max(getPaddingBottom() + getPaddingTop() + iMax4, getSuggestedMinimumHeight()), i3, iCombineMeasuredStates2 << 16));
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final boolean onNestedFling(View view, float f, float f2, boolean z2) {
        if (!this.f1039i || !z2) {
            return false;
        }
        this.f1052v.fling(0, 0, 0, (int) f2, 0, 0, Integer.MIN_VALUE, Integer.MAX_VALUE);
        if (this.f1052v.getFinalY() > this.f1036d.getHeight()) {
            h();
            this.f1056z.run();
        } else {
            h();
            this.f1055y.run();
        }
        this.f1040j = true;
        return true;
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final boolean onNestedPreFling(View view, float f, float f2) {
        return false;
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void onNestedPreScroll(View view, int i2, int i3, int[] iArr) {
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void onNestedScroll(View view, int i2, int i3, int i4, int i5) {
        int i6 = this.f1041k + i3;
        this.f1041k = i6;
        setActionBarHideOffset(i6);
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void onNestedScrollAccepted(View view, View view2, int i2) {
        p006e.J j2;
        j jVar;
        this.f1032A.f467a = i2;
        this.f1041k = getActionBarHideOffset();
        h();
        InterfaceC0118d interfaceC0118d = this.f1051u;
        if (interfaceC0118d == null || (jVar = (j2 = (p006e.J) interfaceC0118d).f2118y) == null) {
            return;
        }
        jVar.a();
        j2.f2118y = null;
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final boolean onStartNestedScroll(View view, View view2, int i2) {
        if ((i2 & 2) == 0 || this.f1036d.getVisibility() != 0) {
            return false;
        }
        return this.f1039i;
    }

    @Override // android.view.ViewGroup, android.view.ViewParent
    public final void onStopNestedScroll(View view) {
        if (!this.f1039i || this.f1040j) {
            return;
        }
        if (this.f1041k <= this.f1036d.getHeight()) {
            h();
            postDelayed(this.f1055y, 600L);
        } else {
            h();
            postDelayed(this.f1056z, 600L);
        }
    }

    @Override // android.view.View
    public final void onWindowSystemUiVisibilityChanged(int i2) {
        super.onWindowSystemUiVisibilityChanged(i2);
        k();
        int i3 = this.f1042l ^ i2;
        this.f1042l = i2;
        boolean z2 = (i2 & 4) == 0;
        boolean z3 = (i2 & 256) != 0;
        InterfaceC0118d interfaceC0118d = this.f1051u;
        if (interfaceC0118d != null) {
            p006e.J j2 = (p006e.J) interfaceC0118d;
            j2.f2114u = !z3;
            if (z2 || !z3) {
                if (j2.f2115v) {
                    j2.f2115v = false;
                    j2.e0(true);
                }
            } else if (!j2.f2115v) {
                j2.f2115v = true;
                j2.e0(true);
            }
        }
        if ((i3 & 256) == 0 || this.f1051u == null) {
            return;
        }
        WeakHashMap weakHashMap = J.f401a;
        AbstractC0033z.c(this);
    }

    @Override // android.view.View
    public final void onWindowVisibilityChanged(int i2) {
        super.onWindowVisibilityChanged(i2);
        this.b = i2;
        InterfaceC0118d interfaceC0118d = this.f1051u;
        if (interfaceC0118d != null) {
            ((p006e.J) interfaceC0118d).f2113t = i2;
        }
    }

    public void setActionBarHideOffset(int i2) {
        h();
        this.f1036d.setTranslationY(-Math.max(0, Math.min(i2, this.f1036d.getHeight())));
    }

    public void setActionBarVisibilityCallback(InterfaceC0118d interfaceC0118d) {
        this.f1051u = interfaceC0118d;
        if (getWindowToken() != null) {
            ((p006e.J) this.f1051u).f2113t = this.b;
            int i2 = this.f1042l;
            if (i2 != 0) {
                onWindowSystemUiVisibilityChanged(i2);
                WeakHashMap weakHashMap = J.f401a;
                AbstractC0033z.c(this);
            }
        }
    }

    public void setHasNonEmbeddedTabs(boolean z2) {
        this.f1038h = z2;
    }

    public void setHideOnContentScrollEnabled(boolean z2) {
        if (z2 != this.f1039i) {
            this.f1039i = z2;
            if (z2) {
                return;
            }
            h();
            setActionBarHideOffset(0);
        }
    }

    public void setIcon(int i2) {
        k();
        d1 d1Var = (d1) this.f1037e;
        d1Var.f2705d = i2 != 0 ? e.s(d1Var.f2703a.getContext(), i2) : null;
        d1Var.c();
    }

    public void setLogo(int i2) {
        k();
        d1 d1Var = (d1) this.f1037e;
        d1Var.f2706e = i2 != 0 ? e.s(d1Var.f2703a.getContext(), i2) : null;
        d1Var.c();
    }

    public void setOverlayMode(boolean z2) {
        this.g = z2;
    }

    public void setShowingForActionMode(boolean z2) {
    }

    public void setUiOptions(int i2) {
    }

    @Override // p013j.InterfaceC0133k0
    public void setWindowCallback(Window.Callback callback) {
        k();
        ((d1) this.f1037e).f2710k = callback;
    }

    @Override // p013j.InterfaceC0133k0
    public void setWindowTitle(CharSequence charSequence) {
        k();
        d1 d1Var = (d1) this.f1037e;
        if (d1Var.g) {
            return;
        }
        d1Var.f2707h = charSequence;
        if ((d1Var.b & 8) != 0) {
            Toolbar toolbar = d1Var.f2703a;
            toolbar.setTitle(charSequence);
            if (d1Var.g) {
                J.m(toolbar.getRootView(), charSequence);
            }
        }
    }

    @Override // android.view.ViewGroup
    public final boolean shouldDelayChildPressedState() {
        return false;
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return new C0120e(layoutParams);
    }

    public void setIcon(Drawable drawable) {
        k();
        d1 d1Var = (d1) this.f1037e;
        d1Var.f2705d = drawable;
        d1Var.c();
    }
}
