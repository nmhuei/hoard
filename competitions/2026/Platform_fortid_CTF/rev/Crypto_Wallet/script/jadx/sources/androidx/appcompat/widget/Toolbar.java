package androidx.appcompat.widget;

import I0.E;
import K.C0018j;
import K.J;
import P.e;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.Parcelable;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.view.ContextThemeWrapper;
import android.view.Gravity;
import android.view.LayoutInflater;
import android.view.Menu;
import android.view.MenuInflater;
import android.view.MenuItem;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;
import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;
import androidx.fragment.app.z;
import com.fortid.cryptowallet.R;
import com.google.android.material.datepicker.j;
import java.util.ArrayList;
import java.util.Iterator;
import java.util.WeakHashMap;
import java.util.concurrent.CopyOnWriteArrayList;
import p004d.a;
import p009h.h;
import p011i.m;
import p011i.o;
import p013j.C0117c0;
import p013j.C0132k;
import p013j.C0159y;
import p013j.C0161z;
import p013j.InterfaceC0135l0;
import p013j.O0;
import p013j.V0;
import p013j.W0;
import p013j.X0;
import p013j.Y0;
import p013j.Z0;
import p013j.a1;
import p013j.b1;
import p013j.c1;
import p013j.d1;
import p013j.e1;
import p013j.i1;

/* JADX INFO: loaded from: classes.dex */
public class Toolbar extends ViewGroup {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public ColorStateList f1077A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public boolean f1078B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public boolean f1079C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public final ArrayList f1080D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public final ArrayList f1081E;
    public final int[] F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public final C0018j f1082G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public ArrayList f1083H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public final W0 f1084I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public d1 f1085J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public C0132k f1086K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public Y0 f1087L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public boolean f1088M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public OnBackInvokedCallback f1089N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public OnBackInvokedDispatcher f1090O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public boolean f1091P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public final E f1092Q;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public ActionMenuView f1093a;
    public C0117c0 b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public C0117c0 f1094c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C0159y f1095d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public C0161z f1096e;
    public final Drawable f;
    public final CharSequence g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public C0159y f1097h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public View f1098i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Context f1099j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f1100k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1101l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f1102m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final int f1103n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final int f1104o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f1105p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f1106q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f1107r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int f1108s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public O0 f1109t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public int f1110u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f1111v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final int f1112w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public CharSequence f1113x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public CharSequence f1114y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public ColorStateList f1115z;

    public Toolbar(Context context, AttributeSet attributeSet) {
        this(context, attributeSet, 0);
    }

    private ArrayList<MenuItem> getCurrentMenuItems() {
        ArrayList<MenuItem> arrayList = new ArrayList<>();
        Menu menu = getMenu();
        for (int i2 = 0; i2 < menu.size(); i2++) {
            arrayList.add(menu.getItem(i2));
        }
        return arrayList;
    }

    private MenuInflater getMenuInflater() {
        return new h(getContext());
    }

    public static Z0 h() {
        Z0 z1 = new Z0(-2, -2);
        z1.b = 0;
        z1.f2689a = 8388627;
        return z1;
    }

    public static Z0 i(ViewGroup.LayoutParams layoutParams) {
        boolean z2 = layoutParams instanceof Z0;
        if (z2) {
            Z0 z1 = (Z0) layoutParams;
            Z0 z3 = new Z0(z1);
            z3.b = 0;
            z3.b = z1.b;
            return z3;
        }
        if (z2) {
            Z0 z4 = new Z0((Z0) layoutParams);
            z4.b = 0;
            return z4;
        }
        if (!(layoutParams instanceof ViewGroup.MarginLayoutParams)) {
            Z0 z5 = new Z0(layoutParams);
            z5.b = 0;
            return z5;
        }
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) layoutParams;
        Z0 z6 = new Z0(marginLayoutParams);
        z6.b = 0;
        ((ViewGroup.MarginLayoutParams) z6).leftMargin = marginLayoutParams.leftMargin;
        ((ViewGroup.MarginLayoutParams) z6).topMargin = marginLayoutParams.topMargin;
        ((ViewGroup.MarginLayoutParams) z6).rightMargin = marginLayoutParams.rightMargin;
        ((ViewGroup.MarginLayoutParams) z6).bottomMargin = marginLayoutParams.bottomMargin;
        return z6;
    }

    public static int k(View view) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        return marginLayoutParams.getMarginEnd() + marginLayoutParams.getMarginStart();
    }

    public static int l(View view) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        return marginLayoutParams.topMargin + marginLayoutParams.bottomMargin;
    }

    public final void a(ArrayList arrayList, int i2) {
        boolean z2 = getLayoutDirection() == 1;
        int childCount = getChildCount();
        int absoluteGravity = Gravity.getAbsoluteGravity(i2, getLayoutDirection());
        arrayList.clear();
        if (!z2) {
            for (int i3 = 0; i3 < childCount; i3++) {
                View childAt = getChildAt(i3);
                Z0 z1 = (Z0) childAt.getLayoutParams();
                if (z1.b == 0 && t(childAt)) {
                    int i4 = z1.f2689a;
                    int layoutDirection = getLayoutDirection();
                    int absoluteGravity2 = Gravity.getAbsoluteGravity(i4, layoutDirection) & 7;
                    if (absoluteGravity2 != 1 && absoluteGravity2 != 3 && absoluteGravity2 != 5) {
                        absoluteGravity2 = layoutDirection == 1 ? 5 : 3;
                    }
                    if (absoluteGravity2 == absoluteGravity) {
                        arrayList.add(childAt);
                    }
                }
            }
            return;
        }
        for (int i5 = childCount - 1; i5 >= 0; i5--) {
            View childAt2 = getChildAt(i5);
            Z0 z3 = (Z0) childAt2.getLayoutParams();
            if (z3.b == 0 && t(childAt2)) {
                int i6 = z3.f2689a;
                int layoutDirection2 = getLayoutDirection();
                int absoluteGravity3 = Gravity.getAbsoluteGravity(i6, layoutDirection2) & 7;
                if (absoluteGravity3 != 1 && absoluteGravity3 != 3 && absoluteGravity3 != 5) {
                    absoluteGravity3 = layoutDirection2 == 1 ? 5 : 3;
                }
                if (absoluteGravity3 == absoluteGravity) {
                    arrayList.add(childAt2);
                }
            }
        }
    }

    public final void b(View view, boolean z2) {
        Z0 z0I;
        ViewGroup.LayoutParams layoutParams = view.getLayoutParams();
        if (layoutParams == null) {
            z0I = h();
        } else {
            z0I = !checkLayoutParams(layoutParams) ? i(layoutParams) : (Z0) layoutParams;
        }
        z0I.b = 1;
        if (!z2 || this.f1098i == null) {
            addView(view, z0I);
        } else {
            view.setLayoutParams(z0I);
            this.f1081E.add(view);
        }
    }

    public final void c() {
        if (this.f1097h == null) {
            C0159y c0159y = new C0159y(getContext(), null, R.attr.toolbarNavigationButtonStyle);
            this.f1097h = c0159y;
            c0159y.setImageDrawable(this.f);
            this.f1097h.setContentDescription(this.g);
            Z0 z0H = h();
            z0H.f2689a = (this.f1103n & 112) | 8388611;
            z0H.b = 2;
            this.f1097h.setLayoutParams(z0H);
            this.f1097h.setOnClickListener(new j(3, this));
        }
    }

    @Override // android.view.ViewGroup
    public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return super.checkLayoutParams(layoutParams) && (layoutParams instanceof Z0);
    }

    public final void d() {
        if (this.f1109t == null) {
            O0 o1 = new O0();
            o1.f2649a = 0;
            o1.b = 0;
            o1.f2650c = Integer.MIN_VALUE;
            o1.f2651d = Integer.MIN_VALUE;
            o1.f2652e = 0;
            o1.f = 0;
            o1.g = false;
            o1.f2653h = false;
            this.f1109t = o1;
        }
    }

    public final void e() {
        f();
        ActionMenuView actionMenuView = this.f1093a;
        if (actionMenuView.f1057p == null) {
            m mVar = (m) actionMenuView.getMenu();
            if (this.f1087L == null) {
                this.f1087L = new Y0(this);
            }
            this.f1093a.setExpandedActionViewsExclusive(true);
            mVar.b(this.f1087L, this.f1099j);
            u();
        }
    }

    public final void f() {
        if (this.f1093a == null) {
            ActionMenuView actionMenuView = new ActionMenuView(getContext(), null);
            this.f1093a = actionMenuView;
            actionMenuView.setPopupTheme(this.f1100k);
            this.f1093a.setOnMenuItemClickListener(this.f1084I);
            ActionMenuView actionMenuView2 = this.f1093a;
            W0 w1 = new W0(this);
            actionMenuView2.getClass();
            actionMenuView2.f1062u = w1;
            Z0 z0H = h();
            z0H.f2689a = (this.f1103n & 112) | 8388613;
            this.f1093a.setLayoutParams(z0H);
            b(this.f1093a, false);
        }
    }

    public final void g() {
        if (this.f1095d == null) {
            this.f1095d = new C0159y(getContext(), null, R.attr.toolbarNavigationButtonStyle);
            Z0 z0H = h();
            z0H.f2689a = (this.f1103n & 112) | 8388611;
            this.f1095d.setLayoutParams(z0H);
        }
    }

    @Override // android.view.ViewGroup
    public final /* bridge */ /* synthetic */ ViewGroup.LayoutParams generateDefaultLayoutParams() {
        return h();
    }

    @Override // android.view.ViewGroup
    public final /* bridge */ /* synthetic */ ViewGroup.LayoutParams generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return i(layoutParams);
    }

    public CharSequence getCollapseContentDescription() {
        C0159y c0159y = this.f1097h;
        if (c0159y != null) {
            return c0159y.getContentDescription();
        }
        return null;
    }

    public Drawable getCollapseIcon() {
        C0159y c0159y = this.f1097h;
        if (c0159y != null) {
            return c0159y.getDrawable();
        }
        return null;
    }

    public int getContentInsetEnd() {
        O0 o1 = this.f1109t;
        if (o1 != null) {
            return o1.g ? o1.f2649a : o1.b;
        }
        return 0;
    }

    public int getContentInsetEndWithActions() {
        int i2 = this.f1111v;
        return i2 != Integer.MIN_VALUE ? i2 : getContentInsetEnd();
    }

    public int getContentInsetLeft() {
        O0 o1 = this.f1109t;
        if (o1 != null) {
            return o1.f2649a;
        }
        return 0;
    }

    public int getContentInsetRight() {
        O0 o1 = this.f1109t;
        if (o1 != null) {
            return o1.b;
        }
        return 0;
    }

    public int getContentInsetStart() {
        O0 o1 = this.f1109t;
        if (o1 != null) {
            return o1.g ? o1.b : o1.f2649a;
        }
        return 0;
    }

    public int getContentInsetStartWithNavigation() {
        int i2 = this.f1110u;
        return i2 != Integer.MIN_VALUE ? i2 : getContentInsetStart();
    }

    public int getCurrentContentInsetEnd() {
        m mVar;
        ActionMenuView actionMenuView = this.f1093a;
        return (actionMenuView == null || (mVar = actionMenuView.f1057p) == null || !mVar.hasVisibleItems()) ? getContentInsetEnd() : Math.max(getContentInsetEnd(), Math.max(this.f1111v, 0));
    }

    public int getCurrentContentInsetLeft() {
        return getLayoutDirection() == 1 ? getCurrentContentInsetEnd() : getCurrentContentInsetStart();
    }

    public int getCurrentContentInsetRight() {
        return getLayoutDirection() == 1 ? getCurrentContentInsetStart() : getCurrentContentInsetEnd();
    }

    public int getCurrentContentInsetStart() {
        return getNavigationIcon() != null ? Math.max(getContentInsetStart(), Math.max(this.f1110u, 0)) : getContentInsetStart();
    }

    public Drawable getLogo() {
        C0161z c0161z = this.f1096e;
        if (c0161z != null) {
            return c0161z.getDrawable();
        }
        return null;
    }

    public CharSequence getLogoDescription() {
        C0161z c0161z = this.f1096e;
        if (c0161z != null) {
            return c0161z.getContentDescription();
        }
        return null;
    }

    public Menu getMenu() {
        e();
        return this.f1093a.getMenu();
    }

    public View getNavButtonView() {
        return this.f1095d;
    }

    public CharSequence getNavigationContentDescription() {
        C0159y c0159y = this.f1095d;
        if (c0159y != null) {
            return c0159y.getContentDescription();
        }
        return null;
    }

    public Drawable getNavigationIcon() {
        C0159y c0159y = this.f1095d;
        if (c0159y != null) {
            return c0159y.getDrawable();
        }
        return null;
    }

    public C0132k getOuterActionMenuPresenter() {
        return this.f1086K;
    }

    public Drawable getOverflowIcon() {
        e();
        return this.f1093a.getOverflowIcon();
    }

    public Context getPopupContext() {
        return this.f1099j;
    }

    public int getPopupTheme() {
        return this.f1100k;
    }

    public CharSequence getSubtitle() {
        return this.f1114y;
    }

    public final TextView getSubtitleTextView() {
        return this.f1094c;
    }

    public CharSequence getTitle() {
        return this.f1113x;
    }

    public int getTitleMarginBottom() {
        return this.f1108s;
    }

    public int getTitleMarginEnd() {
        return this.f1106q;
    }

    public int getTitleMarginStart() {
        return this.f1105p;
    }

    public int getTitleMarginTop() {
        return this.f1107r;
    }

    public final TextView getTitleTextView() {
        return this.b;
    }

    public InterfaceC0135l0 getWrapper() {
        Drawable drawable;
        if (this.f1085J == null) {
            d1 d1Var = new d1();
            d1Var.f2713n = 0;
            d1Var.f2703a = this;
            d1Var.f2707h = getTitle();
            d1Var.f2708i = getSubtitle();
            d1Var.g = d1Var.f2707h != null;
            d1Var.f = getNavigationIcon();
            C0018j c0018jQ = C0018j.q(getContext(), null, a.f1977a, R.attr.actionBarStyle);
            d1Var.f2714o = c0018jQ.h(15);
            TypedArray typedArray = (TypedArray) c0018jQ.f460c;
            CharSequence text = typedArray.getText(27);
            if (!TextUtils.isEmpty(text)) {
                d1Var.g = true;
                d1Var.f2707h = text;
                if ((d1Var.b & 8) != 0) {
                    Toolbar toolbar = d1Var.f2703a;
                    toolbar.setTitle(text);
                    if (d1Var.g) {
                        J.m(toolbar.getRootView(), text);
                    }
                }
            }
            CharSequence text2 = typedArray.getText(25);
            if (!TextUtils.isEmpty(text2)) {
                d1Var.f2708i = text2;
                if ((d1Var.b & 8) != 0) {
                    setSubtitle(text2);
                }
            }
            Drawable drawableH = c0018jQ.h(20);
            if (drawableH != null) {
                d1Var.f2706e = drawableH;
                d1Var.c();
            }
            Drawable drawableH2 = c0018jQ.h(17);
            if (drawableH2 != null) {
                d1Var.f2705d = drawableH2;
                d1Var.c();
            }
            if (d1Var.f == null && (drawable = d1Var.f2714o) != null) {
                d1Var.f = drawable;
                int i2 = d1Var.b & 4;
                Toolbar toolbar2 = d1Var.f2703a;
                if (i2 != 0) {
                    toolbar2.setNavigationIcon(drawable);
                } else {
                    toolbar2.setNavigationIcon((Drawable) null);
                }
            }
            d1Var.a(typedArray.getInt(10, 0));
            int resourceId = typedArray.getResourceId(9, 0);
            if (resourceId != 0) {
                View viewInflate = LayoutInflater.from(getContext()).inflate(resourceId, (ViewGroup) this, false);
                View view = d1Var.f2704c;
                if (view != null && (d1Var.b & 16) != 0) {
                    removeView(view);
                }
                d1Var.f2704c = viewInflate;
                if (viewInflate != null && (d1Var.b & 16) != 0) {
                    addView(viewInflate);
                }
                d1Var.a(d1Var.b | 16);
            }
            int layoutDimension = typedArray.getLayoutDimension(13, 0);
            if (layoutDimension > 0) {
                ViewGroup.LayoutParams layoutParams = getLayoutParams();
                layoutParams.height = layoutDimension;
                setLayoutParams(layoutParams);
            }
            int dimensionPixelOffset = typedArray.getDimensionPixelOffset(7, -1);
            int dimensionPixelOffset2 = typedArray.getDimensionPixelOffset(3, -1);
            if (dimensionPixelOffset >= 0 || dimensionPixelOffset2 >= 0) {
                int iMax = Math.max(dimensionPixelOffset, 0);
                int iMax2 = Math.max(dimensionPixelOffset2, 0);
                d();
                this.f1109t.a(iMax, iMax2);
            }
            int resourceId2 = typedArray.getResourceId(28, 0);
            if (resourceId2 != 0) {
                Context context = getContext();
                this.f1101l = resourceId2;
                C0117c0 c0117c0 = this.b;
                if (c0117c0 != null) {
                    c0117c0.setTextAppearance(context, resourceId2);
                }
            }
            int resourceId3 = typedArray.getResourceId(26, 0);
            if (resourceId3 != 0) {
                Context context2 = getContext();
                this.f1102m = resourceId3;
                C0117c0 c0117c1 = this.f1094c;
                if (c0117c1 != null) {
                    c0117c1.setTextAppearance(context2, resourceId3);
                }
            }
            int resourceId4 = typedArray.getResourceId(22, 0);
            if (resourceId4 != 0) {
                setPopupTheme(resourceId4);
            }
            c0018jQ.s();
            if (R.string.abc_action_bar_up_description != d1Var.f2713n) {
                d1Var.f2713n = R.string.abc_action_bar_up_description;
                if (TextUtils.isEmpty(getNavigationContentDescription())) {
                    int i3 = d1Var.f2713n;
                    d1Var.f2709j = i3 != 0 ? getContext().getString(i3) : null;
                    d1Var.b();
                }
            }
            d1Var.f2709j = getNavigationContentDescription();
            setNavigationOnClickListener(new c1(d1Var));
            this.f1085J = d1Var;
        }
        return this.f1085J;
    }

    public final int j(View view, int i2) {
        Z0 z1 = (Z0) view.getLayoutParams();
        int measuredHeight = view.getMeasuredHeight();
        int i3 = i2 > 0 ? (measuredHeight - i2) / 2 : 0;
        int i4 = z1.f2689a & 112;
        if (i4 != 16 && i4 != 48 && i4 != 80) {
            i4 = this.f1112w & 112;
        }
        if (i4 == 48) {
            return getPaddingTop() - i3;
        }
        if (i4 == 80) {
            return (((getHeight() - getPaddingBottom()) - measuredHeight) - ((ViewGroup.MarginLayoutParams) z1).bottomMargin) - i3;
        }
        int paddingTop = getPaddingTop();
        int paddingBottom = getPaddingBottom();
        int height = getHeight();
        int iMax = (((height - paddingTop) - paddingBottom) - measuredHeight) / 2;
        int i5 = ((ViewGroup.MarginLayoutParams) z1).topMargin;
        if (iMax < i5) {
            iMax = i5;
        } else {
            int i6 = (((height - paddingBottom) - measuredHeight) - iMax) - paddingTop;
            int i7 = ((ViewGroup.MarginLayoutParams) z1).bottomMargin;
            if (i6 < i7) {
                iMax = Math.max(0, iMax - (i7 - i6));
            }
        }
        return paddingTop + iMax;
    }

    public void m(int i2) {
        getMenuInflater().inflate(i2, getMenu());
    }

    public final void n() {
        Iterator it = this.f1083H.iterator();
        while (it.hasNext()) {
            getMenu().removeItem(((MenuItem) it.next()).getItemId());
        }
        getMenu();
        ArrayList<MenuItem> currentMenuItems = getCurrentMenuItems();
        getMenuInflater();
        Iterator it2 = ((CopyOnWriteArrayList) this.f1082G.f460c).iterator();
        while (it2.hasNext()) {
            ((z) it2.next()).f1442a.j();
        }
        ArrayList<MenuItem> currentMenuItems2 = getCurrentMenuItems();
        currentMenuItems2.removeAll(currentMenuItems);
        this.f1083H = currentMenuItems2;
    }

    public final boolean o(View view) {
        return view.getParent() == this || this.f1081E.contains(view);
    }

    @Override // android.view.ViewGroup, android.view.View
    public void onAttachedToWindow() {
        super.onAttachedToWindow();
        u();
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        removeCallbacks(this.f1092Q);
        u();
    }

    @Override // android.view.View
    public final boolean onHoverEvent(MotionEvent motionEvent) {
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 9) {
            this.f1079C = false;
        }
        if (!this.f1079C) {
            boolean zOnHoverEvent = super.onHoverEvent(motionEvent);
            if (actionMasked == 9 && !zOnHoverEvent) {
                this.f1079C = true;
            }
        }
        if (actionMasked == 10 || actionMasked == 3) {
            this.f1079C = false;
        }
        return true;
    }

    /* JADX WARN: Code duplicated, block: B:100:0x0261  */
    /* JADX WARN: Code duplicated, block: B:101:0x0283  */
    /* JADX WARN: Code duplicated, block: B:103:0x0286  */
    /* JADX WARN: Code duplicated, block: B:106:0x0298 A[LOOP:0: B:105:0x0296->B:106:0x0298, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:109:0x02b5 A[LOOP:1: B:108:0x02b3->B:109:0x02b5, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:112:0x02d3 A[LOOP:2: B:111:0x02d1->B:112:0x02d3, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:116:0x0314 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:117:0x0316  */
    /* JADX WARN: Code duplicated, block: B:118:0x031a  */
    /* JADX WARN: Code duplicated, block: B:121:0x0321 A[LOOP:3: B:120:0x031f->B:121:0x0321, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:19:0x0062 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:20:0x0064  */
    /* JADX WARN: Code duplicated, block: B:21:0x006b  */
    /* JADX WARN: Code duplicated, block: B:24:0x0079 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:25:0x007b  */
    /* JADX WARN: Code duplicated, block: B:26:0x0082  */
    /* JADX WARN: Code duplicated, block: B:29:0x00b6 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:30:0x00b8  */
    /* JADX WARN: Code duplicated, block: B:31:0x00bf  */
    /* JADX WARN: Code duplicated, block: B:34:0x00cd A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:35:0x00cf  */
    /* JADX WARN: Code duplicated, block: B:36:0x00d6  */
    /* JADX WARN: Code duplicated, block: B:39:0x00ea  */
    /* JADX WARN: Code duplicated, block: B:40:0x0101  */
    /* JADX WARN: Code duplicated, block: B:42:0x0106  */
    /* JADX WARN: Code duplicated, block: B:43:0x011e  */
    /* JADX WARN: Code duplicated, block: B:48:0x012b A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:49:0x012d  */
    /* JADX WARN: Code duplicated, block: B:50:0x0130  */
    /* JADX WARN: Code duplicated, block: B:52:0x0134  */
    /* JADX WARN: Code duplicated, block: B:53:0x0137  */
    /* JADX WARN: Code duplicated, block: B:56:0x0147  */
    /* JADX WARN: Code duplicated, block: B:58:0x014f A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:65:0x016a  */
    /* JADX WARN: Code duplicated, block: B:67:0x016e  */
    /* JADX WARN: Code duplicated, block: B:69:0x017d  */
    /* JADX WARN: Code duplicated, block: B:70:0x017f  */
    /* JADX WARN: Code duplicated, block: B:72:0x018a  */
    /* JADX WARN: Code duplicated, block: B:74:0x0196  */
    /* JADX WARN: Code duplicated, block: B:75:0x01a2  */
    /* JADX WARN: Code duplicated, block: B:77:0x01b1 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:78:0x01b3  */
    /* JADX WARN: Code duplicated, block: B:80:0x01b7  */
    /* JADX WARN: Code duplicated, block: B:83:0x01cb  */
    /* JADX WARN: Code duplicated, block: B:84:0x01ef  */
    /* JADX WARN: Code duplicated, block: B:86:0x01f2  */
    /* JADX WARN: Code duplicated, block: B:87:0x0216  */
    /* JADX WARN: Code duplicated, block: B:89:0x0219  */
    /* JADX WARN: Code duplicated, block: B:91:0x0221 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:92:0x0223  */
    /* JADX WARN: Code duplicated, block: B:94:0x0227  */
    /* JADX WARN: Code duplicated, block: B:97:0x023b  */
    /* JADX WARN: Code duplicated, block: B:98:0x025e  */
    @Override // android.view.ViewGroup, android.view.View
    public void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        int iP;
        int iQ;
        int iMax;
        int iMin;
        boolean zT;
        boolean zT2;
        int measuredHeight;
        C0117c0 c0117c0;
        C0117c0 c0117c1;
        Z0 z1;
        Z0 z3;
        boolean z4;
        int i6;
        int i7;
        int paddingTop;
        int i8;
        int i9;
        int i10;
        int i11;
        int i12;
        int i13;
        int iMax2;
        int i14;
        int i15;
        int i16;
        int i17;
        ArrayList arrayList;
        int size;
        int iP2;
        int i18;
        int i19;
        int size2;
        int i20;
        int size3;
        int i21;
        int i22;
        int i23;
        int measuredWidth;
        int i24;
        int i25;
        int i26;
        int size4;
        boolean z5 = getLayoutDirection() == 1;
        int width = getWidth();
        int height = getHeight();
        int paddingLeft = getPaddingLeft();
        int paddingRight = getPaddingRight();
        int paddingTop2 = getPaddingTop();
        int paddingBottom = getPaddingBottom();
        int i27 = width - paddingRight;
        int[] iArr = this.F;
        iArr[1] = 0;
        iArr[0] = 0;
        WeakHashMap weakHashMap = J.f401a;
        int minimumHeight = getMinimumHeight();
        int iMin2 = minimumHeight >= 0 ? Math.min(minimumHeight, i5 - i3) : 0;
        if (t(this.f1095d)) {
            if (z5) {
                iQ = q(this.f1095d, i27, iMin2, iArr);
                iP = paddingLeft;
            } else {
                iP = p(this.f1095d, paddingLeft, iMin2, iArr);
            }
            if (t(this.f1097h)) {
                if (z5) {
                    iQ = q(this.f1097h, iQ, iMin2, iArr);
                } else {
                    iP = p(this.f1097h, iP, iMin2, iArr);
                }
            }
            if (t(this.f1093a)) {
                if (z5) {
                    iP = p(this.f1093a, iP, iMin2, iArr);
                } else {
                    iQ = q(this.f1093a, iQ, iMin2, iArr);
                }
            }
            int currentContentInsetLeft = getCurrentContentInsetLeft();
            int currentContentInsetRight = getCurrentContentInsetRight();
            iArr[0] = Math.max(0, currentContentInsetLeft - iP);
            iArr[1] = Math.max(0, currentContentInsetRight - (i27 - iQ));
            iMax = Math.max(iP, currentContentInsetLeft);
            iMin = Math.min(iQ, i27 - currentContentInsetRight);
            if (t(this.f1098i)) {
                if (z5) {
                    iMin = q(this.f1098i, iMin, iMin2, iArr);
                } else {
                    iMax = p(this.f1098i, iMax, iMin2, iArr);
                }
            }
            if (t(this.f1096e)) {
                if (z5) {
                    iMin = q(this.f1096e, iMin, iMin2, iArr);
                } else {
                    iMax = p(this.f1096e, iMax, iMin2, iArr);
                }
            }
            zT = t(this.b);
            zT2 = t(this.f1094c);
            if (zT) {
                Z0 z6 = (Z0) this.b.getLayoutParams();
                measuredHeight = ((ViewGroup.MarginLayoutParams) z6).bottomMargin + this.b.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) z6).topMargin;
            } else {
                measuredHeight = 0;
            }
            if (zT2) {
                Z0 z7 = (Z0) this.f1094c.getLayoutParams();
                measuredHeight += this.f1094c.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) z7).topMargin + ((ViewGroup.MarginLayoutParams) z7).bottomMargin;
            }
            if (!zT || zT2) {
                if (zT) {
                    c0117c0 = this.b;
                } else {
                    c0117c0 = this.f1094c;
                }
                if (zT2) {
                    c0117c1 = this.f1094c;
                } else {
                    c0117c1 = this.b;
                }
                z1 = (Z0) c0117c0.getLayoutParams();
                z3 = (Z0) c0117c1.getLayoutParams();
                z4 = (!zT && this.b.getMeasuredWidth() > 0) || (zT2 && this.f1094c.getMeasuredWidth() > 0);
                i6 = this.f1112w & 112;
                i7 = iMin2;
                if (i6 == 48) {
                    paddingTop = getPaddingTop() + ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
                } else if (i6 != 80) {
                    iMax2 = (((height - paddingTop2) - paddingBottom) - measuredHeight) / 2;
                    i14 = ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
                    if (iMax2 < i14) {
                        iMax2 = i14;
                    } else {
                        i15 = (((height - paddingBottom) - measuredHeight) - iMax2) - paddingTop2;
                        i16 = ((ViewGroup.MarginLayoutParams) z1).bottomMargin;
                        i17 = this.f1108s;
                        if (i15 < i16 + i17) {
                            iMax2 = Math.max(0, iMax2 - ((((ViewGroup.MarginLayoutParams) z3).bottomMargin + i17) - i15));
                        }
                    }
                    paddingTop = paddingTop2 + iMax2;
                } else {
                    paddingTop = (((height - paddingBottom) - ((ViewGroup.MarginLayoutParams) z3).bottomMargin) - this.f1108s) - measuredHeight;
                }
                if (z5) {
                    if (z4) {
                        i11 = this.f1105p;
                    } else {
                        i11 = 0;
                    }
                    int i28 = i11 - iArr[1];
                    iMin -= Math.max(0, i28);
                    iArr[1] = Math.max(0, -i28);
                    if (zT) {
                        Z0 z8 = (Z0) this.b.getLayoutParams();
                        int measuredWidth2 = iMin - this.b.getMeasuredWidth();
                        int measuredHeight2 = this.b.getMeasuredHeight() + paddingTop;
                        this.b.layout(measuredWidth2, paddingTop, iMin, measuredHeight2);
                        i12 = measuredWidth2 - this.f1106q;
                        paddingTop = measuredHeight2 + ((ViewGroup.MarginLayoutParams) z8).bottomMargin;
                    } else {
                        i12 = iMin;
                    }
                    if (zT2) {
                        int i29 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                        this.f1094c.layout(iMin - this.f1094c.getMeasuredWidth(), i29, iMin, this.f1094c.getMeasuredHeight() + i29);
                        i13 = iMin - this.f1106q;
                    } else {
                        i13 = iMin;
                    }
                    if (z4) {
                        iMin = Math.min(i12, i13);
                    }
                    iMax = iMax;
                } else {
                    if (z4) {
                        i8 = this.f1105p;
                    } else {
                        i8 = 0;
                    }
                    int i30 = i8 - iArr[0];
                    iMax = Math.max(0, i30) + iMax;
                    iArr[0] = Math.max(0, -i30);
                    if (zT) {
                        Z0 z9 = (Z0) this.b.getLayoutParams();
                        int measuredWidth3 = this.b.getMeasuredWidth() + iMax;
                        int measuredHeight3 = this.b.getMeasuredHeight() + paddingTop;
                        this.b.layout(iMax, paddingTop, measuredWidth3, measuredHeight3);
                        i9 = measuredWidth3 + this.f1106q;
                        paddingTop = measuredHeight3 + ((ViewGroup.MarginLayoutParams) z9).bottomMargin;
                    } else {
                        i9 = iMax;
                    }
                    if (zT2) {
                        int i31 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                        int measuredWidth4 = this.f1094c.getMeasuredWidth() + iMax;
                        this.f1094c.layout(iMax, i31, measuredWidth4, this.f1094c.getMeasuredHeight() + i31);
                        i10 = measuredWidth4 + this.f1106q;
                    } else {
                        i10 = iMax;
                    }
                    if (z4) {
                        iMax = Math.max(i9, i10);
                    }
                }
            } else {
                paddingLeft = paddingLeft;
                i7 = iMin2;
            }
            arrayList = this.f1080D;
            a(arrayList, 3);
            size = arrayList.size();
            iP2 = iMax;
            for (i18 = 0; i18 < size; i18++) {
                iP2 = p((View) arrayList.get(i18), iP2, i7, iArr);
            }
            i19 = i7;
            a(arrayList, 5);
            size2 = arrayList.size();
            for (i20 = 0; i20 < size2; i20++) {
                iMin = q((View) arrayList.get(i20), iMin, i19, iArr);
            }
            a(arrayList, 1);
            int i32 = iArr[0];
            int i33 = iArr[1];
            size3 = arrayList.size();
            i21 = i33;
            i22 = i32;
            i23 = 0;
            measuredWidth = 0;
            while (i23 < size3) {
                View view = (View) arrayList.get(i23);
                Z0 z10 = (Z0) view.getLayoutParams();
                int i34 = ((ViewGroup.MarginLayoutParams) z10).leftMargin - i22;
                int i35 = ((ViewGroup.MarginLayoutParams) z10).rightMargin - i21;
                int iMax3 = Math.max(0, i34);
                int iMax4 = Math.max(0, i35);
                int iMax5 = Math.max(0, -i34);
                int iMax6 = Math.max(0, -i35);
                measuredWidth += view.getMeasuredWidth() + iMax3 + iMax4;
                i23++;
                i21 = iMax6;
                i22 = iMax5;
            }
            i25 = ((((width - paddingLeft) - paddingRight) / 2) + paddingLeft) - (measuredWidth / 2);
            i26 = measuredWidth + i25;
            if (i25 >= iP2) {
                if (i26 > iMin) {
                    iP2 = i25 - (i26 - iMin);
                } else {
                    iP2 = i25;
                }
            }
            size4 = arrayList.size();
            for (i24 = 0; i24 < size4; i24++) {
                iP2 = p((View) arrayList.get(i24), iP2, i19, iArr);
            }
            arrayList.clear();
        }
        iP = paddingLeft;
        iQ = i27;
        if (t(this.f1097h)) {
            if (z5) {
                iQ = q(this.f1097h, iQ, iMin2, iArr);
            } else {
                iP = p(this.f1097h, iP, iMin2, iArr);
            }
        }
        if (t(this.f1093a)) {
            if (z5) {
                iP = p(this.f1093a, iP, iMin2, iArr);
            } else {
                iQ = q(this.f1093a, iQ, iMin2, iArr);
            }
        }
        int currentContentInsetLeft2 = getCurrentContentInsetLeft();
        int currentContentInsetRight2 = getCurrentContentInsetRight();
        iArr[0] = Math.max(0, currentContentInsetLeft2 - iP);
        iArr[1] = Math.max(0, currentContentInsetRight2 - (i27 - iQ));
        iMax = Math.max(iP, currentContentInsetLeft2);
        iMin = Math.min(iQ, i27 - currentContentInsetRight2);
        if (t(this.f1098i)) {
            if (z5) {
                iMin = q(this.f1098i, iMin, iMin2, iArr);
            } else {
                iMax = p(this.f1098i, iMax, iMin2, iArr);
            }
        }
        if (t(this.f1096e)) {
            if (z5) {
                iMin = q(this.f1096e, iMin, iMin2, iArr);
            } else {
                iMax = p(this.f1096e, iMax, iMin2, iArr);
            }
        }
        zT = t(this.b);
        zT2 = t(this.f1094c);
        if (zT) {
            Z0 z11 = (Z0) this.b.getLayoutParams();
            measuredHeight = ((ViewGroup.MarginLayoutParams) z11).bottomMargin + this.b.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) z11).topMargin;
        } else {
            measuredHeight = 0;
        }
        if (zT2) {
            Z0 z12 = (Z0) this.f1094c.getLayoutParams();
            measuredHeight += this.f1094c.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) z12).topMargin + ((ViewGroup.MarginLayoutParams) z12).bottomMargin;
        }
        if (zT) {
            if (zT) {
                c0117c0 = this.b;
            } else {
                c0117c0 = this.f1094c;
            }
            if (zT2) {
                c0117c1 = this.f1094c;
            } else {
                c0117c1 = this.b;
            }
            z1 = (Z0) c0117c0.getLayoutParams();
            z3 = (Z0) c0117c1.getLayoutParams();
            if (zT) {
            }
            i6 = this.f1112w & 112;
            i7 = iMin2;
            if (i6 == 48) {
                paddingTop = getPaddingTop() + ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
            } else if (i6 != 80) {
                iMax2 = (((height - paddingTop2) - paddingBottom) - measuredHeight) / 2;
                i14 = ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
                if (iMax2 < i14) {
                    iMax2 = i14;
                } else {
                    i15 = (((height - paddingBottom) - measuredHeight) - iMax2) - paddingTop2;
                    i16 = ((ViewGroup.MarginLayoutParams) z1).bottomMargin;
                    i17 = this.f1108s;
                    if (i15 < i16 + i17) {
                        iMax2 = Math.max(0, iMax2 - ((((ViewGroup.MarginLayoutParams) z3).bottomMargin + i17) - i15));
                    }
                }
                paddingTop = paddingTop2 + iMax2;
            } else {
                paddingTop = (((height - paddingBottom) - ((ViewGroup.MarginLayoutParams) z3).bottomMargin) - this.f1108s) - measuredHeight;
            }
            if (z5) {
                if (z4) {
                    i11 = this.f1105p;
                } else {
                    i11 = 0;
                }
                int i210 = i11 - iArr[1];
                iMin -= Math.max(0, i210);
                iArr[1] = Math.max(0, -i210);
                if (zT) {
                    Z0 z13 = (Z0) this.b.getLayoutParams();
                    int measuredWidth5 = iMin - this.b.getMeasuredWidth();
                    int measuredHeight4 = this.b.getMeasuredHeight() + paddingTop;
                    this.b.layout(measuredWidth5, paddingTop, iMin, measuredHeight4);
                    i12 = measuredWidth5 - this.f1106q;
                    paddingTop = measuredHeight4 + ((ViewGroup.MarginLayoutParams) z13).bottomMargin;
                } else {
                    i12 = iMin;
                }
                if (zT2) {
                    int i211 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                    this.f1094c.layout(iMin - this.f1094c.getMeasuredWidth(), i211, iMin, this.f1094c.getMeasuredHeight() + i211);
                    i13 = iMin - this.f1106q;
                } else {
                    i13 = iMin;
                }
                if (z4) {
                    iMin = Math.min(i12, i13);
                }
                iMax = iMax;
            } else {
                if (z4) {
                    i8 = this.f1105p;
                } else {
                    i8 = 0;
                }
                int i36 = i8 - iArr[0];
                iMax = Math.max(0, i36) + iMax;
                iArr[0] = Math.max(0, -i36);
                if (zT) {
                    Z0 z14 = (Z0) this.b.getLayoutParams();
                    int measuredWidth6 = this.b.getMeasuredWidth() + iMax;
                    int measuredHeight5 = this.b.getMeasuredHeight() + paddingTop;
                    this.b.layout(iMax, paddingTop, measuredWidth6, measuredHeight5);
                    i9 = measuredWidth6 + this.f1106q;
                    paddingTop = measuredHeight5 + ((ViewGroup.MarginLayoutParams) z14).bottomMargin;
                } else {
                    i9 = iMax;
                }
                if (zT2) {
                    int i37 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                    int measuredWidth7 = this.f1094c.getMeasuredWidth() + iMax;
                    this.f1094c.layout(iMax, i37, measuredWidth7, this.f1094c.getMeasuredHeight() + i37);
                    i10 = measuredWidth7 + this.f1106q;
                } else {
                    i10 = iMax;
                }
                if (z4) {
                    iMax = Math.max(i9, i10);
                }
            }
        } else {
            if (zT) {
                c0117c0 = this.b;
            } else {
                c0117c0 = this.f1094c;
            }
            if (zT2) {
                c0117c1 = this.f1094c;
            } else {
                c0117c1 = this.b;
            }
            z1 = (Z0) c0117c0.getLayoutParams();
            z3 = (Z0) c0117c1.getLayoutParams();
            if (zT) {
            }
            i6 = this.f1112w & 112;
            i7 = iMin2;
            if (i6 == 48) {
                paddingTop = getPaddingTop() + ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
            } else if (i6 != 80) {
                iMax2 = (((height - paddingTop2) - paddingBottom) - measuredHeight) / 2;
                i14 = ((ViewGroup.MarginLayoutParams) z1).topMargin + this.f1107r;
                if (iMax2 < i14) {
                    iMax2 = i14;
                } else {
                    i15 = (((height - paddingBottom) - measuredHeight) - iMax2) - paddingTop2;
                    i16 = ((ViewGroup.MarginLayoutParams) z1).bottomMargin;
                    i17 = this.f1108s;
                    if (i15 < i16 + i17) {
                        iMax2 = Math.max(0, iMax2 - ((((ViewGroup.MarginLayoutParams) z3).bottomMargin + i17) - i15));
                    }
                }
                paddingTop = paddingTop2 + iMax2;
            } else {
                paddingTop = (((height - paddingBottom) - ((ViewGroup.MarginLayoutParams) z3).bottomMargin) - this.f1108s) - measuredHeight;
            }
            if (z5) {
                if (z4) {
                    i11 = this.f1105p;
                } else {
                    i11 = 0;
                }
                int i212 = i11 - iArr[1];
                iMin -= Math.max(0, i212);
                iArr[1] = Math.max(0, -i212);
                if (zT) {
                    Z0 z15 = (Z0) this.b.getLayoutParams();
                    int measuredWidth8 = iMin - this.b.getMeasuredWidth();
                    int measuredHeight6 = this.b.getMeasuredHeight() + paddingTop;
                    this.b.layout(measuredWidth8, paddingTop, iMin, measuredHeight6);
                    i12 = measuredWidth8 - this.f1106q;
                    paddingTop = measuredHeight6 + ((ViewGroup.MarginLayoutParams) z15).bottomMargin;
                } else {
                    i12 = iMin;
                }
                if (zT2) {
                    int i213 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                    this.f1094c.layout(iMin - this.f1094c.getMeasuredWidth(), i213, iMin, this.f1094c.getMeasuredHeight() + i213);
                    i13 = iMin - this.f1106q;
                } else {
                    i13 = iMin;
                }
                if (z4) {
                    iMin = Math.min(i12, i13);
                }
                iMax = iMax;
            } else {
                if (z4) {
                    i8 = this.f1105p;
                } else {
                    i8 = 0;
                }
                int i38 = i8 - iArr[0];
                iMax = Math.max(0, i38) + iMax;
                iArr[0] = Math.max(0, -i38);
                if (zT) {
                    Z0 z16 = (Z0) this.b.getLayoutParams();
                    int measuredWidth9 = this.b.getMeasuredWidth() + iMax;
                    int measuredHeight7 = this.b.getMeasuredHeight() + paddingTop;
                    this.b.layout(iMax, paddingTop, measuredWidth9, measuredHeight7);
                    i9 = measuredWidth9 + this.f1106q;
                    paddingTop = measuredHeight7 + ((ViewGroup.MarginLayoutParams) z16).bottomMargin;
                } else {
                    i9 = iMax;
                }
                if (zT2) {
                    int i39 = paddingTop + ((ViewGroup.MarginLayoutParams) ((Z0) this.f1094c.getLayoutParams())).topMargin;
                    int measuredWidth10 = this.f1094c.getMeasuredWidth() + iMax;
                    this.f1094c.layout(iMax, i39, measuredWidth10, this.f1094c.getMeasuredHeight() + i39);
                    i10 = measuredWidth10 + this.f1106q;
                } else {
                    i10 = iMax;
                }
                if (z4) {
                    iMax = Math.max(i9, i10);
                }
            }
        }
        arrayList = this.f1080D;
        a(arrayList, 3);
        size = arrayList.size();
        iP2 = iMax;
        while (i18 < size) {
            iP2 = p((View) arrayList.get(i18), iP2, i7, iArr);
        }
        i19 = i7;
        a(arrayList, 5);
        size2 = arrayList.size();
        while (i20 < size2) {
            iMin = q((View) arrayList.get(i20), iMin, i19, iArr);
        }
        a(arrayList, 1);
        int i310 = iArr[0];
        int i311 = iArr[1];
        size3 = arrayList.size();
        i21 = i311;
        i22 = i310;
        i23 = 0;
        measuredWidth = 0;
        while (i23 < size3) {
            View view2 = (View) arrayList.get(i23);
            Z0 z17 = (Z0) view2.getLayoutParams();
            int i312 = ((ViewGroup.MarginLayoutParams) z17).leftMargin - i22;
            int i313 = ((ViewGroup.MarginLayoutParams) z17).rightMargin - i21;
            int iMax7 = Math.max(0, i312);
            int iMax8 = Math.max(0, i313);
            int iMax9 = Math.max(0, -i312);
            int iMax10 = Math.max(0, -i313);
            measuredWidth += view2.getMeasuredWidth() + iMax7 + iMax8;
            i23++;
            i21 = iMax10;
            i22 = iMax9;
        }
        i25 = ((((width - paddingLeft) - paddingRight) / 2) + paddingLeft) - (measuredWidth / 2);
        i26 = measuredWidth + i25;
        if (i25 >= iP2) {
            if (i26 > iMin) {
                iP2 = i25 - (i26 - iMin);
            } else {
                iP2 = i25;
            }
        }
        size4 = arrayList.size();
        while (i24 < size4) {
            iP2 = p((View) arrayList.get(i24), iP2, i19, iArr);
        }
        arrayList.clear();
    }

    @Override // android.view.View
    public final void onMeasure(int i2, int i3) {
        char c2;
        char c3;
        int iK;
        int iMax;
        int iCombineMeasuredStates;
        int iK2;
        int iL;
        int iCombineMeasuredStates2;
        int iMax2;
        boolean z2 = i1.f2732a;
        int i4 = 0;
        if (getLayoutDirection() == 1) {
            c3 = 1;
            c2 = 0;
        } else {
            c2 = 1;
            c3 = 0;
        }
        if (t(this.f1095d)) {
            s(this.f1095d, i2, 0, i3, this.f1104o);
            iK = k(this.f1095d) + this.f1095d.getMeasuredWidth();
            iMax = Math.max(0, l(this.f1095d) + this.f1095d.getMeasuredHeight());
            iCombineMeasuredStates = View.combineMeasuredStates(0, this.f1095d.getMeasuredState());
        } else {
            iK = 0;
            iMax = 0;
            iCombineMeasuredStates = 0;
        }
        if (t(this.f1097h)) {
            s(this.f1097h, i2, 0, i3, this.f1104o);
            iK = k(this.f1097h) + this.f1097h.getMeasuredWidth();
            iMax = Math.max(iMax, l(this.f1097h) + this.f1097h.getMeasuredHeight());
            iCombineMeasuredStates = View.combineMeasuredStates(iCombineMeasuredStates, this.f1097h.getMeasuredState());
        }
        int currentContentInsetStart = getCurrentContentInsetStart();
        int iMax3 = Math.max(currentContentInsetStart, iK);
        int iMax4 = Math.max(0, currentContentInsetStart - iK);
        int[] iArr = this.F;
        iArr[c3] = iMax4;
        if (t(this.f1093a)) {
            s(this.f1093a, i2, iMax3, i3, this.f1104o);
            iK2 = k(this.f1093a) + this.f1093a.getMeasuredWidth();
            iMax = Math.max(iMax, l(this.f1093a) + this.f1093a.getMeasuredHeight());
            iCombineMeasuredStates = View.combineMeasuredStates(iCombineMeasuredStates, this.f1093a.getMeasuredState());
        } else {
            iK2 = 0;
        }
        int currentContentInsetEnd = getCurrentContentInsetEnd();
        int iMax5 = iMax3 + Math.max(currentContentInsetEnd, iK2);
        iArr[c2] = Math.max(0, currentContentInsetEnd - iK2);
        if (t(this.f1098i)) {
            iMax5 += r(this.f1098i, i2, iMax5, i3, 0, iArr);
            iMax = Math.max(iMax, l(this.f1098i) + this.f1098i.getMeasuredHeight());
            iCombineMeasuredStates = View.combineMeasuredStates(iCombineMeasuredStates, this.f1098i.getMeasuredState());
        }
        if (t(this.f1096e)) {
            iMax5 += r(this.f1096e, i2, iMax5, i3, 0, iArr);
            iMax = Math.max(iMax, l(this.f1096e) + this.f1096e.getMeasuredHeight());
            iCombineMeasuredStates = View.combineMeasuredStates(iCombineMeasuredStates, this.f1096e.getMeasuredState());
        }
        int childCount = getChildCount();
        for (int i5 = 0; i5 < childCount; i5++) {
            View childAt = getChildAt(i5);
            if (((Z0) childAt.getLayoutParams()).b == 0 && t(childAt)) {
                iMax5 += r(childAt, i2, iMax5, i3, 0, iArr);
                iMax = Math.max(iMax, l(childAt) + childAt.getMeasuredHeight());
                iCombineMeasuredStates = View.combineMeasuredStates(iCombineMeasuredStates, childAt.getMeasuredState());
            }
        }
        int i6 = this.f1107r + this.f1108s;
        int i7 = this.f1105p + this.f1106q;
        if (t(this.b)) {
            r(this.b, i2, iMax5 + i7, i3, i6, iArr);
            int iK3 = k(this.b) + this.b.getMeasuredWidth();
            iL = l(this.b) + this.b.getMeasuredHeight();
            iCombineMeasuredStates2 = View.combineMeasuredStates(iCombineMeasuredStates, this.b.getMeasuredState());
            iMax2 = iK3;
        } else {
            iL = 0;
            iCombineMeasuredStates2 = iCombineMeasuredStates;
            iMax2 = 0;
        }
        if (t(this.f1094c)) {
            iMax2 = Math.max(iMax2, r(this.f1094c, i2, iMax5 + i7, i3, iL + i6, iArr));
            iL = l(this.f1094c) + this.f1094c.getMeasuredHeight() + iL;
            iCombineMeasuredStates2 = View.combineMeasuredStates(iCombineMeasuredStates2, this.f1094c.getMeasuredState());
        }
        int iMax6 = Math.max(iMax, iL);
        int paddingRight = getPaddingRight() + getPaddingLeft();
        int paddingBottom = getPaddingBottom() + getPaddingTop() + iMax6;
        int iResolveSizeAndState = View.resolveSizeAndState(Math.max(paddingRight + iMax5 + iMax2, getSuggestedMinimumWidth()), i2, (-16777216) & iCombineMeasuredStates2);
        int iResolveSizeAndState2 = View.resolveSizeAndState(Math.max(paddingBottom, getSuggestedMinimumHeight()), i3, iCombineMeasuredStates2 << 16);
        if (!this.f1088M) {
            i4 = iResolveSizeAndState2;
            break;
        }
        int childCount2 = getChildCount();
        for (int i8 = 0; i8 < childCount2; i8++) {
            View childAt2 = getChildAt(i8);
            if (t(childAt2) && childAt2.getMeasuredWidth() > 0 && childAt2.getMeasuredHeight() > 0) {
                i4 = iResolveSizeAndState2;
                break;
            }
        }
        setMeasuredDimension(iResolveSizeAndState, i4);
    }

    @Override // android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        MenuItem menuItemFindItem;
        if (!(parcelable instanceof b1)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        b1 b1Var = (b1) parcelable;
        super.onRestoreInstanceState(b1Var.g);
        ActionMenuView actionMenuView = this.f1093a;
        m mVar = actionMenuView != null ? actionMenuView.f1057p : null;
        int i2 = b1Var.f2695i;
        if (i2 != 0 && this.f1087L != null && mVar != null && (menuItemFindItem = mVar.findItem(i2)) != null) {
            menuItemFindItem.expandActionView();
        }
        if (b1Var.f2696j) {
            E e2 = this.f1092Q;
            removeCallbacks(e2);
            post(e2);
        }
    }

    @Override // android.view.View
    public final void onRtlPropertiesChanged(int i2) {
        super.onRtlPropertiesChanged(i2);
        d();
        O0 o1 = this.f1109t;
        boolean z2 = i2 == 1;
        if (z2 == o1.g) {
            return;
        }
        o1.g = z2;
        if (!o1.f2653h) {
            o1.f2649a = o1.f2652e;
            o1.b = o1.f;
            return;
        }
        if (z2) {
            int i3 = o1.f2651d;
            if (i3 == Integer.MIN_VALUE) {
                i3 = o1.f2652e;
            }
            o1.f2649a = i3;
            int i4 = o1.f2650c;
            if (i4 == Integer.MIN_VALUE) {
                i4 = o1.f;
            }
            o1.b = i4;
            return;
        }
        int i5 = o1.f2650c;
        if (i5 == Integer.MIN_VALUE) {
            i5 = o1.f2652e;
        }
        o1.f2649a = i5;
        int i6 = o1.f2651d;
        if (i6 == Integer.MIN_VALUE) {
            i6 = o1.f;
        }
        o1.b = i6;
    }

    @Override // android.view.View
    public final Parcelable onSaveInstanceState() {
        C0132k c0132k;
        o oVar;
        b1 b1Var = new b1(super.onSaveInstanceState());
        Y0 y1 = this.f1087L;
        if (y1 != null && (oVar = y1.b) != null) {
            b1Var.f2695i = oVar.f2535a;
        }
        ActionMenuView actionMenuView = this.f1093a;
        b1Var.f2696j = (actionMenuView == null || (c0132k = actionMenuView.f1061t) == null || !c0132k.h()) ? false : true;
        return b1Var;
    }

    @Override // android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 0) {
            this.f1078B = false;
        }
        if (!this.f1078B) {
            boolean zOnTouchEvent = super.onTouchEvent(motionEvent);
            if (actionMasked == 0 && !zOnTouchEvent) {
                this.f1078B = true;
            }
        }
        if (actionMasked == 1 || actionMasked == 3) {
            this.f1078B = false;
        }
        return true;
    }

    public final int p(View view, int i2, int i3, int[] iArr) {
        Z0 z1 = (Z0) view.getLayoutParams();
        int i4 = ((ViewGroup.MarginLayoutParams) z1).leftMargin - iArr[0];
        int iMax = Math.max(0, i4) + i2;
        iArr[0] = Math.max(0, -i4);
        int iJ = j(view, i3);
        int measuredWidth = view.getMeasuredWidth();
        view.layout(iMax, iJ, iMax + measuredWidth, view.getMeasuredHeight() + iJ);
        return measuredWidth + ((ViewGroup.MarginLayoutParams) z1).rightMargin + iMax;
    }

    public final int q(View view, int i2, int i3, int[] iArr) {
        Z0 z1 = (Z0) view.getLayoutParams();
        int i4 = ((ViewGroup.MarginLayoutParams) z1).rightMargin - iArr[1];
        int iMax = i2 - Math.max(0, i4);
        iArr[1] = Math.max(0, -i4);
        int iJ = j(view, i3);
        int measuredWidth = view.getMeasuredWidth();
        view.layout(iMax - measuredWidth, iJ, iMax, view.getMeasuredHeight() + iJ);
        return iMax - (measuredWidth + ((ViewGroup.MarginLayoutParams) z1).leftMargin);
    }

    public final int r(View view, int i2, int i3, int i4, int i5, int[] iArr) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        int i6 = marginLayoutParams.leftMargin - iArr[0];
        int i7 = marginLayoutParams.rightMargin - iArr[1];
        int iMax = Math.max(0, i7) + Math.max(0, i6);
        iArr[0] = Math.max(0, -i6);
        iArr[1] = Math.max(0, -i7);
        view.measure(ViewGroup.getChildMeasureSpec(i2, getPaddingRight() + getPaddingLeft() + iMax + i3, marginLayoutParams.width), ViewGroup.getChildMeasureSpec(i4, getPaddingBottom() + getPaddingTop() + marginLayoutParams.topMargin + marginLayoutParams.bottomMargin + i5, marginLayoutParams.height));
        return view.getMeasuredWidth() + iMax;
    }

    public final void s(View view, int i2, int i3, int i4, int i5) {
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) view.getLayoutParams();
        int childMeasureSpec = ViewGroup.getChildMeasureSpec(i2, getPaddingRight() + getPaddingLeft() + marginLayoutParams.leftMargin + marginLayoutParams.rightMargin + i3, marginLayoutParams.width);
        int childMeasureSpec2 = ViewGroup.getChildMeasureSpec(i4, getPaddingBottom() + getPaddingTop() + marginLayoutParams.topMargin + marginLayoutParams.bottomMargin, marginLayoutParams.height);
        int mode = View.MeasureSpec.getMode(childMeasureSpec2);
        if (mode != 1073741824 && i5 >= 0) {
            if (mode != 0) {
                i5 = Math.min(View.MeasureSpec.getSize(childMeasureSpec2), i5);
            }
            childMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(i5, 1073741824);
        }
        view.measure(childMeasureSpec, childMeasureSpec2);
    }

    public void setBackInvokedCallbackEnabled(boolean z2) {
        if (this.f1091P != z2) {
            this.f1091P = z2;
            u();
        }
    }

    public void setCollapseContentDescription(int i2) {
        setCollapseContentDescription(i2 != 0 ? getContext().getText(i2) : null);
    }

    public void setCollapseIcon(int i2) {
        setCollapseIcon(e.s(getContext(), i2));
    }

    public void setCollapsible(boolean z2) {
        this.f1088M = z2;
        requestLayout();
    }

    public void setContentInsetEndWithActions(int i2) {
        if (i2 < 0) {
            i2 = Integer.MIN_VALUE;
        }
        if (i2 != this.f1111v) {
            this.f1111v = i2;
            if (getNavigationIcon() != null) {
                requestLayout();
            }
        }
    }

    public void setContentInsetStartWithNavigation(int i2) {
        if (i2 < 0) {
            i2 = Integer.MIN_VALUE;
        }
        if (i2 != this.f1110u) {
            this.f1110u = i2;
            if (getNavigationIcon() != null) {
                requestLayout();
            }
        }
    }

    public void setLogo(int i2) {
        setLogo(e.s(getContext(), i2));
    }

    public void setLogoDescription(int i2) {
        setLogoDescription(getContext().getText(i2));
    }

    public void setNavigationContentDescription(int i2) {
        setNavigationContentDescription(i2 != 0 ? getContext().getText(i2) : null);
    }

    public void setNavigationIcon(int i2) {
        setNavigationIcon(e.s(getContext(), i2));
    }

    public void setNavigationOnClickListener(View.OnClickListener onClickListener) {
        g();
        this.f1095d.setOnClickListener(onClickListener);
    }

    public void setOnMenuItemClickListener(a1 a1Var) {
    }

    public void setOverflowIcon(Drawable drawable) {
        e();
        this.f1093a.setOverflowIcon(drawable);
    }

    public void setPopupTheme(int i2) {
        if (this.f1100k != i2) {
            this.f1100k = i2;
            if (i2 == 0) {
                this.f1099j = getContext();
            } else {
                this.f1099j = new ContextThemeWrapper(getContext(), i2);
            }
        }
    }

    public void setSubtitle(int i2) {
        setSubtitle(getContext().getText(i2));
    }

    public void setSubtitleTextColor(int i2) {
        setSubtitleTextColor(ColorStateList.valueOf(i2));
    }

    public void setTitle(int i2) {
        setTitle(getContext().getText(i2));
    }

    public void setTitleMarginBottom(int i2) {
        this.f1108s = i2;
        requestLayout();
    }

    public void setTitleMarginEnd(int i2) {
        this.f1106q = i2;
        requestLayout();
    }

    public void setTitleMarginStart(int i2) {
        this.f1105p = i2;
        requestLayout();
    }

    public void setTitleMarginTop(int i2) {
        this.f1107r = i2;
        requestLayout();
    }

    public void setTitleTextColor(int i2) {
        setTitleTextColor(ColorStateList.valueOf(i2));
    }

    public final boolean t(View view) {
        return (view == null || view.getParent() != this || view.getVisibility() == 8) ? false : true;
    }

    public final void u() {
        OnBackInvokedDispatcher onBackInvokedDispatcher;
        if (Build.VERSION.SDK_INT >= 33) {
            OnBackInvokedDispatcher onBackInvokedDispatcherA = X0.a(this);
            Y0 y1 = this.f1087L;
            boolean z2 = (y1 == null || y1.b == null || onBackInvokedDispatcherA == null || !isAttachedToWindow() || !this.f1091P) ? false : true;
            if (z2 && this.f1090O == null) {
                if (this.f1089N == null) {
                    this.f1089N = X0.b(new V0(this, 0));
                }
                X0.c(onBackInvokedDispatcherA, this.f1089N);
                this.f1090O = onBackInvokedDispatcherA;
                return;
            }
            if (z2 || (onBackInvokedDispatcher = this.f1090O) == null) {
                return;
            }
            X0.d(onBackInvokedDispatcher, this.f1089N);
            this.f1090O = null;
        }
    }

    public Toolbar(Context context, AttributeSet attributeSet, int i2) {
        super(context, attributeSet, R.attr.toolbarStyle);
        this.f1112w = 8388627;
        this.f1080D = new ArrayList();
        this.f1081E = new ArrayList();
        this.F = new int[2];
        this.f1082G = new C0018j(new V0(this, 1));
        this.f1083H = new ArrayList();
        this.f1084I = new W0(this);
        this.f1092Q = new E(12, this);
        Context context2 = getContext();
        int[] iArr = a.f1996w;
        C0018j c0018jQ = C0018j.q(context2, attributeSet, iArr, R.attr.toolbarStyle);
        J.k(this, context, iArr, attributeSet, (TypedArray) c0018jQ.f460c, R.attr.toolbarStyle);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        this.f1101l = typedArray.getResourceId(28, 0);
        this.f1102m = typedArray.getResourceId(19, 0);
        this.f1112w = typedArray.getInteger(0, 8388627);
        this.f1103n = typedArray.getInteger(2, 48);
        int dimensionPixelOffset = typedArray.getDimensionPixelOffset(22, 0);
        dimensionPixelOffset = typedArray.hasValue(27) ? typedArray.getDimensionPixelOffset(27, dimensionPixelOffset) : dimensionPixelOffset;
        this.f1108s = dimensionPixelOffset;
        this.f1107r = dimensionPixelOffset;
        this.f1106q = dimensionPixelOffset;
        this.f1105p = dimensionPixelOffset;
        int dimensionPixelOffset2 = typedArray.getDimensionPixelOffset(25, -1);
        if (dimensionPixelOffset2 >= 0) {
            this.f1105p = dimensionPixelOffset2;
        }
        int dimensionPixelOffset3 = typedArray.getDimensionPixelOffset(24, -1);
        if (dimensionPixelOffset3 >= 0) {
            this.f1106q = dimensionPixelOffset3;
        }
        int dimensionPixelOffset4 = typedArray.getDimensionPixelOffset(26, -1);
        if (dimensionPixelOffset4 >= 0) {
            this.f1107r = dimensionPixelOffset4;
        }
        int dimensionPixelOffset5 = typedArray.getDimensionPixelOffset(23, -1);
        if (dimensionPixelOffset5 >= 0) {
            this.f1108s = dimensionPixelOffset5;
        }
        this.f1104o = typedArray.getDimensionPixelSize(13, -1);
        int dimensionPixelOffset6 = typedArray.getDimensionPixelOffset(9, Integer.MIN_VALUE);
        int dimensionPixelOffset7 = typedArray.getDimensionPixelOffset(5, Integer.MIN_VALUE);
        int dimensionPixelSize = typedArray.getDimensionPixelSize(7, 0);
        int dimensionPixelSize2 = typedArray.getDimensionPixelSize(8, 0);
        d();
        O0 o1 = this.f1109t;
        o1.f2653h = false;
        if (dimensionPixelSize != Integer.MIN_VALUE) {
            o1.f2652e = dimensionPixelSize;
            o1.f2649a = dimensionPixelSize;
        }
        if (dimensionPixelSize2 != Integer.MIN_VALUE) {
            o1.f = dimensionPixelSize2;
            o1.b = dimensionPixelSize2;
        }
        if (dimensionPixelOffset6 != Integer.MIN_VALUE || dimensionPixelOffset7 != Integer.MIN_VALUE) {
            o1.a(dimensionPixelOffset6, dimensionPixelOffset7);
        }
        this.f1110u = typedArray.getDimensionPixelOffset(10, Integer.MIN_VALUE);
        this.f1111v = typedArray.getDimensionPixelOffset(6, Integer.MIN_VALUE);
        this.f = c0018jQ.h(4);
        this.g = typedArray.getText(3);
        CharSequence text = typedArray.getText(21);
        if (!TextUtils.isEmpty(text)) {
            setTitle(text);
        }
        CharSequence text2 = typedArray.getText(18);
        if (!TextUtils.isEmpty(text2)) {
            setSubtitle(text2);
        }
        this.f1099j = getContext();
        setPopupTheme(typedArray.getResourceId(17, 0));
        Drawable drawableH = c0018jQ.h(16);
        if (drawableH != null) {
            setNavigationIcon(drawableH);
        }
        CharSequence text3 = typedArray.getText(15);
        if (!TextUtils.isEmpty(text3)) {
            setNavigationContentDescription(text3);
        }
        Drawable drawableH2 = c0018jQ.h(11);
        if (drawableH2 != null) {
            setLogo(drawableH2);
        }
        CharSequence text4 = typedArray.getText(12);
        if (!TextUtils.isEmpty(text4)) {
            setLogoDescription(text4);
        }
        if (typedArray.hasValue(29)) {
            setTitleTextColor(c0018jQ.g(29));
        }
        if (typedArray.hasValue(20)) {
            setSubtitleTextColor(c0018jQ.g(20));
        }
        if (typedArray.hasValue(14)) {
            m(typedArray.getResourceId(14, 0));
        }
        c0018jQ.s();
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        Context context = getContext();
        Z0 z1 = new Z0(context, attributeSet);
        z1.f2689a = 0;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.b);
        z1.f2689a = typedArrayObtainStyledAttributes.getInt(0, 0);
        typedArrayObtainStyledAttributes.recycle();
        z1.b = 0;
        return z1;
    }

    public void setCollapseContentDescription(CharSequence charSequence) {
        if (!TextUtils.isEmpty(charSequence)) {
            c();
        }
        C0159y c0159y = this.f1097h;
        if (c0159y != null) {
            c0159y.setContentDescription(charSequence);
        }
    }

    public void setCollapseIcon(Drawable drawable) {
        if (drawable != null) {
            c();
            this.f1097h.setImageDrawable(drawable);
        } else {
            C0159y c0159y = this.f1097h;
            if (c0159y != null) {
                c0159y.setImageDrawable(this.f);
            }
        }
    }

    public void setLogo(Drawable drawable) {
        if (drawable != null) {
            if (this.f1096e == null) {
                this.f1096e = new C0161z(getContext(), null, 0);
            }
            if (!o(this.f1096e)) {
                b(this.f1096e, true);
            }
        } else {
            C0161z c0161z = this.f1096e;
            if (c0161z != null && o(c0161z)) {
                removeView(this.f1096e);
                this.f1081E.remove(this.f1096e);
            }
        }
        C0161z c0161z2 = this.f1096e;
        if (c0161z2 != null) {
            c0161z2.setImageDrawable(drawable);
        }
    }

    public void setLogoDescription(CharSequence charSequence) {
        if (!TextUtils.isEmpty(charSequence) && this.f1096e == null) {
            this.f1096e = new C0161z(getContext(), null, 0);
        }
        C0161z c0161z = this.f1096e;
        if (c0161z != null) {
            c0161z.setContentDescription(charSequence);
        }
    }

    public void setNavigationContentDescription(CharSequence charSequence) {
        if (!TextUtils.isEmpty(charSequence)) {
            g();
        }
        C0159y c0159y = this.f1095d;
        if (c0159y != null) {
            c0159y.setContentDescription(charSequence);
            e1.a(this.f1095d, charSequence);
        }
    }

    public void setNavigationIcon(Drawable drawable) {
        if (drawable != null) {
            g();
            if (!o(this.f1095d)) {
                b(this.f1095d, true);
            }
        } else {
            C0159y c0159y = this.f1095d;
            if (c0159y != null && o(c0159y)) {
                removeView(this.f1095d);
                this.f1081E.remove(this.f1095d);
            }
        }
        C0159y c0159y2 = this.f1095d;
        if (c0159y2 != null) {
            c0159y2.setImageDrawable(drawable);
        }
    }

    public void setSubtitle(CharSequence charSequence) {
        if (TextUtils.isEmpty(charSequence)) {
            C0117c0 c0117c0 = this.f1094c;
            if (c0117c0 != null && o(c0117c0)) {
                removeView(this.f1094c);
                this.f1081E.remove(this.f1094c);
            }
        } else {
            if (this.f1094c == null) {
                Context context = getContext();
                C0117c0 c0117c1 = new C0117c0(context, null);
                this.f1094c = c0117c1;
                c0117c1.setSingleLine();
                this.f1094c.setEllipsize(TextUtils.TruncateAt.END);
                int i2 = this.f1102m;
                if (i2 != 0) {
                    this.f1094c.setTextAppearance(context, i2);
                }
                ColorStateList colorStateList = this.f1077A;
                if (colorStateList != null) {
                    this.f1094c.setTextColor(colorStateList);
                }
            }
            if (!o(this.f1094c)) {
                b(this.f1094c, true);
            }
        }
        C0117c0 c0117c2 = this.f1094c;
        if (c0117c2 != null) {
            c0117c2.setText(charSequence);
        }
        this.f1114y = charSequence;
    }

    public void setSubtitleTextColor(ColorStateList colorStateList) {
        this.f1077A = colorStateList;
        C0117c0 c0117c0 = this.f1094c;
        if (c0117c0 != null) {
            c0117c0.setTextColor(colorStateList);
        }
    }

    public void setTitle(CharSequence charSequence) {
        if (TextUtils.isEmpty(charSequence)) {
            C0117c0 c0117c0 = this.b;
            if (c0117c0 != null && o(c0117c0)) {
                removeView(this.b);
                this.f1081E.remove(this.b);
            }
        } else {
            if (this.b == null) {
                Context context = getContext();
                C0117c0 c0117c1 = new C0117c0(context, null);
                this.b = c0117c1;
                c0117c1.setSingleLine();
                this.b.setEllipsize(TextUtils.TruncateAt.END);
                int i2 = this.f1101l;
                if (i2 != 0) {
                    this.b.setTextAppearance(context, i2);
                }
                ColorStateList colorStateList = this.f1115z;
                if (colorStateList != null) {
                    this.b.setTextColor(colorStateList);
                }
            }
            if (!o(this.b)) {
                b(this.b, true);
            }
        }
        C0117c0 c0117c2 = this.b;
        if (c0117c2 != null) {
            c0117c2.setText(charSequence);
        }
        this.f1113x = charSequence;
    }

    public void setTitleTextColor(ColorStateList colorStateList) {
        this.f1115z = colorStateList;
        C0117c0 c0117c0 = this.b;
        if (c0117c0 != null) {
            c0117c0.setTextColor(colorStateList);
        }
    }
}
