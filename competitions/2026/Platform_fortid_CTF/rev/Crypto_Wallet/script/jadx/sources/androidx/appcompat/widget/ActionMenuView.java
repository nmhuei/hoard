package androidx.appcompat.widget;

import C.g;
import F0.e;
import android.content.Context;
import android.content.res.Configuration;
import android.graphics.drawable.Drawable;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.view.ContextThemeWrapper;
import android.view.KeyEvent;
import android.view.Menu;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityEvent;
import android.widget.LinearLayout;
import androidx.appcompat.view.menu.ActionMenuItemView;
import p011i.A;
import p011i.l;
import p011i.m;
import p011i.o;
import p013j.AbstractC0158x0;
import p013j.C0124g;
import p013j.C0130j;
import p013j.C0132k;
import p013j.C0136m;
import p013j.C0156w0;
import p013j.InterfaceC0134l;
import p013j.InterfaceC0138n;
import p013j.W0;
import p013j.i1;

/* JADX INFO: loaded from: classes.dex */
public class ActionMenuView extends AbstractC0158x0 implements l, A {

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public m f1057p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public Context f1058q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f1059r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f1060s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public C0132k f1061t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public W0 f1062u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f1063v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f1064w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final int f1065x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final int f1066y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public InterfaceC0138n f1067z;

    public ActionMenuView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        setBaselineAligned(false);
        float f = context.getResources().getDisplayMetrics().density;
        this.f1065x = (int) (56.0f * f);
        this.f1066y = (int) (f * 4.0f);
        this.f1058q = context;
        this.f1059r = 0;
    }

    public static C0136m j() {
        C0136m c0136m = new C0136m(-2, -2);
        c0136m.f2755a = false;
        ((LinearLayout.LayoutParams) c0136m).gravity = 16;
        return c0136m;
    }

    public static C0136m k(ViewGroup.LayoutParams layoutParams) {
        C0136m c0136m;
        if (layoutParams == null) {
            return j();
        }
        if (layoutParams instanceof C0136m) {
            C0136m c0136m2 = (C0136m) layoutParams;
            c0136m = new C0136m(c0136m2);
            c0136m.f2755a = c0136m2.f2755a;
        } else {
            c0136m = new C0136m(layoutParams);
        }
        if (((LinearLayout.LayoutParams) c0136m).gravity <= 0) {
            ((LinearLayout.LayoutParams) c0136m).gravity = 16;
        }
        return c0136m;
    }

    @Override // p011i.A
    public final void a(m mVar) {
        this.f1057p = mVar;
    }

    @Override // p011i.l
    public final boolean b(o oVar) {
        return this.f1057p.q(oVar, null, 0);
    }

    @Override // p013j.AbstractC0158x0, android.view.ViewGroup
    public final boolean checkLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return layoutParams instanceof C0136m;
    }

    @Override // android.view.View
    public final boolean dispatchPopulateAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        return false;
    }

    @Override // p013j.AbstractC0158x0
    /* JADX INFO: renamed from: f */
    public final /* bridge */ /* synthetic */ C0156w0 generateDefaultLayoutParams() {
        return j();
    }

    @Override // p013j.AbstractC0158x0
    /* JADX INFO: renamed from: g */
    public final C0156w0 generateLayoutParams(AttributeSet attributeSet) {
        return new C0136m(getContext(), attributeSet);
    }

    @Override // p013j.AbstractC0158x0, android.view.ViewGroup
    public final /* bridge */ /* synthetic */ ViewGroup.LayoutParams generateDefaultLayoutParams() {
        return j();
    }

    @Override // p013j.AbstractC0158x0, android.view.ViewGroup
    public final /* bridge */ /* synthetic */ ViewGroup.LayoutParams generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return k(layoutParams);
    }

    public Menu getMenu() {
        if (this.f1057p == null) {
            Context context = getContext();
            m mVar = new m(context);
            this.f1057p = mVar;
            mVar.f2512e = new g(27, this);
            C0132k c0132k = new C0132k(context);
            this.f1061t = c0132k;
            c0132k.f2743l = true;
            c0132k.f2744m = true;
            c0132k.f2738e = new e(23);
            this.f1057p.b(c0132k, this.f1058q);
            C0132k c0132k2 = this.f1061t;
            c0132k2.f2739h = this;
            this.f1057p = c0132k2.f2736c;
        }
        return this.f1057p;
    }

    public Drawable getOverflowIcon() {
        getMenu();
        C0132k c0132k = this.f1061t;
        C0130j c0130j = c0132k.f2740i;
        if (c0130j != null) {
            return c0130j.getDrawable();
        }
        if (c0132k.f2742k) {
            return c0132k.f2741j;
        }
        return null;
    }

    public int getPopupTheme() {
        return this.f1059r;
    }

    public int getWindowAnimations() {
        return 0;
    }

    @Override // p013j.AbstractC0158x0
    /* JADX INFO: renamed from: h */
    public final /* bridge */ /* synthetic */ C0156w0 generateLayoutParams(ViewGroup.LayoutParams layoutParams) {
        return k(layoutParams);
    }

    public final boolean l(int i2) {
        boolean zB = false;
        if (i2 == 0) {
            return false;
        }
        KeyEvent.Callback childAt = getChildAt(i2 - 1);
        KeyEvent.Callback childAt2 = getChildAt(i2);
        if (i2 < getChildCount() && (childAt instanceof InterfaceC0134l)) {
            zB = ((InterfaceC0134l) childAt).b();
        }
        return (i2 <= 0 || !(childAt2 instanceof InterfaceC0134l)) ? zB : zB | ((InterfaceC0134l) childAt2).a();
    }

    @Override // android.view.View
    public final void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        C0132k c0132k = this.f1061t;
        if (c0132k != null) {
            c0132k.c();
            if (this.f1061t.h()) {
                this.f1061t.e();
                this.f1061t.l();
            }
        }
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        C0132k c0132k = this.f1061t;
        if (c0132k != null) {
            c0132k.e();
            C0124g c0124g = c0132k.f2751t;
            if (c0124g == null || !c0124g.b()) {
                return;
            }
            c0124g.f2572i.dismiss();
        }
    }

    @Override // p013j.AbstractC0158x0, android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        int width;
        int paddingLeft;
        if (!this.f1063v) {
            super.onLayout(z2, i2, i3, i4, i5);
            return;
        }
        int childCount = getChildCount();
        int i6 = (i5 - i3) / 2;
        int dividerWidth = getDividerWidth();
        int i7 = i4 - i2;
        int paddingRight = (i7 - getPaddingRight()) - getPaddingLeft();
        boolean z3 = i1.f2732a;
        boolean z4 = getLayoutDirection() == 1;
        int i8 = 0;
        int i9 = 0;
        for (int i10 = 0; i10 < childCount; i10++) {
            View childAt = getChildAt(i10);
            if (childAt.getVisibility() != 8) {
                C0136m c0136m = (C0136m) childAt.getLayoutParams();
                if (c0136m.f2755a) {
                    int measuredWidth = childAt.getMeasuredWidth();
                    if (l(i10)) {
                        measuredWidth += dividerWidth;
                    }
                    int measuredHeight = childAt.getMeasuredHeight();
                    if (z4) {
                        paddingLeft = getPaddingLeft() + ((LinearLayout.LayoutParams) c0136m).leftMargin;
                        width = paddingLeft + measuredWidth;
                    } else {
                        width = (getWidth() - getPaddingRight()) - ((LinearLayout.LayoutParams) c0136m).rightMargin;
                        paddingLeft = width - measuredWidth;
                    }
                    int i11 = i6 - (measuredHeight / 2);
                    childAt.layout(paddingLeft, i11, width, measuredHeight + i11);
                    paddingRight -= measuredWidth;
                    i8 = 1;
                } else {
                    paddingRight -= (childAt.getMeasuredWidth() + ((LinearLayout.LayoutParams) c0136m).leftMargin) + ((LinearLayout.LayoutParams) c0136m).rightMargin;
                    l(i10);
                    i9++;
                }
            }
        }
        if (childCount == 1 && i8 == 0) {
            View childAt2 = getChildAt(0);
            int measuredWidth2 = childAt2.getMeasuredWidth();
            int measuredHeight2 = childAt2.getMeasuredHeight();
            int i12 = (i7 / 2) - (measuredWidth2 / 2);
            int i13 = i6 - (measuredHeight2 / 2);
            childAt2.layout(i12, i13, measuredWidth2 + i12, measuredHeight2 + i13);
            return;
        }
        int i14 = i9 - (i8 ^ 1);
        int iMax = Math.max(0, i14 > 0 ? paddingRight / i14 : 0);
        if (z4) {
            int width2 = getWidth() - getPaddingRight();
            for (int i15 = 0; i15 < childCount; i15++) {
                View childAt3 = getChildAt(i15);
                C0136m c0136m2 = (C0136m) childAt3.getLayoutParams();
                if (childAt3.getVisibility() != 8 && !c0136m2.f2755a) {
                    int i16 = width2 - ((LinearLayout.LayoutParams) c0136m2).rightMargin;
                    int measuredWidth3 = childAt3.getMeasuredWidth();
                    int measuredHeight3 = childAt3.getMeasuredHeight();
                    int i17 = i6 - (measuredHeight3 / 2);
                    childAt3.layout(i16 - measuredWidth3, i17, i16, measuredHeight3 + i17);
                    width2 = i16 - ((measuredWidth3 + ((LinearLayout.LayoutParams) c0136m2).leftMargin) + iMax);
                }
            }
            return;
        }
        int paddingLeft2 = getPaddingLeft();
        for (int i18 = 0; i18 < childCount; i18++) {
            View childAt4 = getChildAt(i18);
            C0136m c0136m3 = (C0136m) childAt4.getLayoutParams();
            if (childAt4.getVisibility() != 8 && !c0136m3.f2755a) {
                int i19 = paddingLeft2 + ((LinearLayout.LayoutParams) c0136m3).leftMargin;
                int measuredWidth4 = childAt4.getMeasuredWidth();
                int measuredHeight4 = childAt4.getMeasuredHeight();
                int i20 = i6 - (measuredHeight4 / 2);
                childAt4.layout(i19, i20, i19 + measuredWidth4, measuredHeight4 + i20);
                paddingLeft2 = measuredWidth4 + ((LinearLayout.LayoutParams) c0136m3).rightMargin + iMax + i19;
            }
        }
    }

    /* JADX WARN: Type inference failed for: r4v28 */
    /* JADX WARN: Type inference failed for: r4v29, types: [boolean, int] */
    /* JADX WARN: Type inference failed for: r4v31 */
    /* JADX WARN: Type inference failed for: r4v36 */
    @Override // p013j.AbstractC0158x0, android.view.View
    public final void onMeasure(int i2, int i3) {
        int i4;
        boolean z2;
        int i5;
        boolean z3;
        int i6;
        ?? r4;
        int i7;
        m mVar;
        boolean z4 = this.f1063v;
        boolean z5 = View.MeasureSpec.getMode(i2) == 1073741824;
        this.f1063v = z5;
        if (z4 != z5) {
            this.f1064w = 0;
        }
        int size = View.MeasureSpec.getSize(i2);
        if (this.f1063v && (mVar = this.f1057p) != null && size != this.f1064w) {
            this.f1064w = size;
            mVar.p(true);
        }
        int childCount = getChildCount();
        if (!this.f1063v || childCount <= 0) {
            for (int i8 = 0; i8 < childCount; i8++) {
                C0136m c0136m = (C0136m) getChildAt(i8).getLayoutParams();
                ((LinearLayout.LayoutParams) c0136m).rightMargin = 0;
                ((LinearLayout.LayoutParams) c0136m).leftMargin = 0;
            }
            super.onMeasure(i2, i3);
            return;
        }
        int mode = View.MeasureSpec.getMode(i3);
        int size2 = View.MeasureSpec.getSize(i2);
        int size3 = View.MeasureSpec.getSize(i3);
        int paddingRight = getPaddingRight() + getPaddingLeft();
        int paddingBottom = getPaddingBottom() + getPaddingTop();
        int childMeasureSpec = ViewGroup.getChildMeasureSpec(i3, paddingBottom, -2);
        int i9 = size2 - paddingRight;
        int i10 = this.f1065x;
        int i11 = i9 / i10;
        int i12 = i9 % i10;
        if (i11 == 0) {
            setMeasuredDimension(i9, 0);
            return;
        }
        int i13 = (i12 / i11) + i10;
        int childCount2 = getChildCount();
        int iMax = 0;
        int i14 = 0;
        int iMax2 = 0;
        int i15 = 0;
        boolean z6 = false;
        int i16 = 0;
        long j2 = 0;
        while (true) {
            i4 = this.f1066y;
            if (i15 >= childCount2) {
                break;
            }
            View childAt = getChildAt(i15);
            int i17 = size3;
            int i18 = i9;
            if (childAt.getVisibility() != 8) {
                boolean z7 = childAt instanceof ActionMenuItemView;
                int i19 = i14 + 1;
                if (z7) {
                    childAt.setPadding(i4, 0, i4, 0);
                }
                C0136m c0136m2 = (C0136m) childAt.getLayoutParams();
                c0136m2.f = false;
                c0136m2.f2756c = 0;
                c0136m2.b = 0;
                c0136m2.f2757d = false;
                ((LinearLayout.LayoutParams) c0136m2).leftMargin = 0;
                ((LinearLayout.LayoutParams) c0136m2).rightMargin = 0;
                c0136m2.f2758e = z7 && !TextUtils.isEmpty(((ActionMenuItemView) childAt).getText());
                int i20 = c0136m2.f2755a ? 1 : i11;
                C0136m c0136m3 = (C0136m) childAt.getLayoutParams();
                int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(View.MeasureSpec.getSize(childMeasureSpec) - paddingBottom, View.MeasureSpec.getMode(childMeasureSpec));
                ActionMenuItemView actionMenuItemView = z7 ? (ActionMenuItemView) childAt : null;
                boolean z8 = (actionMenuItemView == null || TextUtils.isEmpty(actionMenuItemView.getText())) ? false : true;
                if (i20 <= 0 || (z8 && i20 < 2)) {
                    i7 = 0;
                } else {
                    childAt.measure(View.MeasureSpec.makeMeasureSpec(i20 * i13, Integer.MIN_VALUE), iMakeMeasureSpec);
                    int measuredWidth = childAt.getMeasuredWidth();
                    i7 = measuredWidth / i13;
                    if (measuredWidth % i13 != 0) {
                        i7++;
                    }
                    if (z8 && i7 < 2) {
                        i7 = 2;
                    }
                }
                c0136m3.f2757d = !c0136m3.f2755a && z8;
                c0136m3.b = i7;
                childAt.measure(View.MeasureSpec.makeMeasureSpec(i7 * i13, 1073741824), iMakeMeasureSpec);
                iMax2 = Math.max(iMax2, i7);
                if (c0136m2.f2757d) {
                    i16++;
                }
                if (c0136m2.f2755a) {
                    z6 = true;
                }
                i11 -= i7;
                iMax = Math.max(iMax, childAt.getMeasuredHeight());
                if (i7 == 1) {
                    j2 |= (long) (1 << i15);
                }
                i14 = i19;
            }
            i15++;
            size3 = i17;
            i9 = i18;
            paddingBottom = paddingBottom;
            mode = mode;
        }
        int i21 = mode;
        int i22 = i9;
        int i23 = size3;
        boolean z9 = z6 && i14 == 2;
        boolean z10 = false;
        while (true) {
            if (i16 <= 0 || i11 <= 0) {
                z2 = z10;
                break;
            }
            int i24 = Integer.MAX_VALUE;
            int i25 = 0;
            int i26 = 0;
            long j3 = 0;
            while (i26 < childCount2) {
                C0136m c0136m4 = (C0136m) getChildAt(i26).getLayoutParams();
                boolean z11 = z10;
                if (c0136m4.f2757d) {
                    int i27 = c0136m4.b;
                    if (i27 < i24) {
                        j3 = 1 << i26;
                        i24 = i27;
                        i25 = 1;
                    } else if (i27 == i24) {
                        j3 |= 1 << i26;
                        i25++;
                    }
                }
                i26++;
                z10 = z11;
            }
            z2 = z10;
            j2 |= j3;
            if (i25 > i11) {
                break;
            }
            int i28 = i24 + 1;
            int i29 = 0;
            while (i29 < childCount2) {
                View childAt2 = getChildAt(i29);
                C0136m c0136m5 = (C0136m) childAt2.getLayoutParams();
                int i30 = iMax;
                int i31 = childMeasureSpec;
                int i32 = childCount2;
                long j4 = 1 << i29;
                if ((j3 & j4) != 0) {
                    if (z9 && c0136m5.f2758e) {
                        r4 = 1;
                        r4 = 1;
                        if (i11 == 1) {
                            childAt2.setPadding(i4 + i13, 0, i4, 0);
                        }
                    } else {
                        r4 = 1;
                    }
                    c0136m5.b += r4;
                    c0136m5.f = r4;
                    i11--;
                } else if (c0136m5.b == i28) {
                    j2 |= j4;
                }
                i29++;
                childMeasureSpec = i31;
                iMax = i30;
                childCount2 = i32;
            }
            z10 = true;
        }
        int i33 = iMax;
        int i34 = childMeasureSpec;
        int i35 = childCount2;
        boolean z12 = !z6 && i14 == 1;
        if (i11 <= 0 || j2 == 0 || (i11 >= i14 - 1 && !z12 && iMax2 <= 1)) {
            i5 = i35;
            z3 = z2;
        } else {
            float fBitCount = Long.bitCount(j2);
            if (!z12) {
                if ((j2 & 1) != 0 && !((C0136m) getChildAt(0).getLayoutParams()).f2758e) {
                    fBitCount -= 0.5f;
                }
                int i36 = i35 - 1;
                if ((j2 & ((long) (1 << i36))) != 0 && !((C0136m) getChildAt(i36).getLayoutParams()).f2758e) {
                    fBitCount -= 0.5f;
                }
            }
            int i37 = fBitCount > 0.0f ? (int) ((i11 * i13) / fBitCount) : 0;
            boolean z13 = z2;
            i5 = i35;
            for (int i38 = 0; i38 < i5; i38++) {
                if ((j2 & ((long) (1 << i38))) != 0) {
                    View childAt3 = getChildAt(i38);
                    C0136m c0136m6 = (C0136m) childAt3.getLayoutParams();
                    if (childAt3 instanceof ActionMenuItemView) {
                        c0136m6.f2756c = i37;
                        c0136m6.f = true;
                        if (i38 == 0 && !c0136m6.f2758e) {
                            ((LinearLayout.LayoutParams) c0136m6).leftMargin = (-i37) / 2;
                        }
                        z13 = true;
                    } else if (c0136m6.f2755a) {
                        c0136m6.f2756c = i37;
                        c0136m6.f = true;
                        ((LinearLayout.LayoutParams) c0136m6).rightMargin = (-i37) / 2;
                        z13 = true;
                    } else {
                        if (i38 != 0) {
                            ((LinearLayout.LayoutParams) c0136m6).leftMargin = i37 / 2;
                        }
                        if (i38 != i5 - 1) {
                            ((LinearLayout.LayoutParams) c0136m6).rightMargin = i37 / 2;
                        }
                    }
                }
            }
            z3 = z13;
        }
        if (z3) {
            int i39 = 0;
            while (i39 < i5) {
                View childAt4 = getChildAt(i39);
                C0136m c0136m7 = (C0136m) childAt4.getLayoutParams();
                if (c0136m7.f) {
                    i6 = i34;
                    childAt4.measure(View.MeasureSpec.makeMeasureSpec((c0136m7.b * i13) + c0136m7.f2756c, 1073741824), i6);
                } else {
                    i6 = i34;
                }
                i39++;
                i34 = i6;
            }
        }
        setMeasuredDimension(i22, i21 != 1073741824 ? i33 : i23);
    }

    public void setExpandedActionViewsExclusive(boolean z2) {
        this.f1061t.f2748q = z2;
    }

    public void setOnMenuItemClickListener(InterfaceC0138n interfaceC0138n) {
        this.f1067z = interfaceC0138n;
    }

    public void setOverflowIcon(Drawable drawable) {
        getMenu();
        C0132k c0132k = this.f1061t;
        C0130j c0130j = c0132k.f2740i;
        if (c0130j != null) {
            c0130j.setImageDrawable(drawable);
        } else {
            c0132k.f2742k = true;
            c0132k.f2741j = drawable;
        }
    }

    public void setOverflowReserved(boolean z2) {
        this.f1060s = z2;
    }

    public void setPopupTheme(int i2) {
        if (this.f1059r != i2) {
            this.f1059r = i2;
            if (i2 == 0) {
                this.f1058q = getContext();
            } else {
                this.f1058q = new ContextThemeWrapper(getContext(), i2);
            }
        }
    }

    public void setPresenter(C0132k c0132k) {
        this.f1061t = c0132k;
        c0132k.f2739h = this;
        this.f1057p = c0132k.f2736c;
    }

    @Override // p013j.AbstractC0158x0, android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        return new C0136m(getContext(), attributeSet);
    }
}
