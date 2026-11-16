package androidx.appcompat.widget;

import K.J;
import K.K;
import P.e;
import android.content.Context;
import android.content.res.Configuration;
import android.content.res.TypedArray;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.ContextThemeWrapper;
import android.view.LayoutInflater;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import com.google.android.material.datepicker.j;
import p004d.a;
import p011i.A;
import p011i.m;
import p013j.C0112a;
import p013j.C0124g;
import p013j.C0132k;
import p013j.i1;

/* JADX INFO: loaded from: classes.dex */
public class ActionBarContextView extends ViewGroup {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0112a f1012a;
    public final Context b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ActionMenuView f1013c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C0132k f1014d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1015e;
    public K f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f1016h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public CharSequence f1017i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public CharSequence f1018j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public View f1019k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public View f1020l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public View f1021m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public LinearLayout f1022n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public TextView f1023o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public TextView f1024p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final int f1025q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final int f1026r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f1027s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final int f1028t;

    public ActionBarContextView(Context context, AttributeSet attributeSet) {
        int resourceId;
        super(context, attributeSet, R.attr.actionModeStyle);
        this.f1012a = new C0112a(this);
        TypedValue typedValue = new TypedValue();
        if (!context.getTheme().resolveAttribute(R.attr.actionBarPopupTheme, typedValue, true) || typedValue.resourceId == 0) {
            this.b = context;
        } else {
            this.b = new ContextThemeWrapper(context, typedValue.resourceId);
        }
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.f1979d, R.attr.actionModeStyle, 0);
        setBackground((!typedArrayObtainStyledAttributes.hasValue(0) || (resourceId = typedArrayObtainStyledAttributes.getResourceId(0, 0)) == 0) ? typedArrayObtainStyledAttributes.getDrawable(0) : e.s(context, resourceId));
        this.f1025q = typedArrayObtainStyledAttributes.getResourceId(5, 0);
        this.f1026r = typedArrayObtainStyledAttributes.getResourceId(4, 0);
        this.f1015e = typedArrayObtainStyledAttributes.getLayoutDimension(3, 0);
        this.f1028t = typedArrayObtainStyledAttributes.getResourceId(2, R.layout.abc_action_mode_close_item_material);
        typedArrayObtainStyledAttributes.recycle();
    }

    public static int f(View view, int i2, int i3) {
        view.measure(View.MeasureSpec.makeMeasureSpec(i2, Integer.MIN_VALUE), i3);
        return Math.max(0, i2 - view.getMeasuredWidth());
    }

    public static int g(View view, int i2, int i3, int i4, boolean z2) {
        int measuredWidth = view.getMeasuredWidth();
        int measuredHeight = view.getMeasuredHeight();
        int i5 = ((i4 - measuredHeight) / 2) + i3;
        if (z2) {
            view.layout(i2 - measuredWidth, i5, i2, measuredHeight + i5);
        } else {
            view.layout(i2, i5, i2 + measuredWidth, measuredHeight + i5);
        }
        return z2 ? -measuredWidth : measuredWidth;
    }

    public final void c(p009h.a aVar) {
        View view = this.f1019k;
        if (view == null) {
            View viewInflate = LayoutInflater.from(getContext()).inflate(this.f1028t, (ViewGroup) this, false);
            this.f1019k = viewInflate;
            addView(viewInflate);
        } else if (view.getParent() == null) {
            addView(this.f1019k);
        }
        View viewFindViewById = this.f1019k.findViewById(R.id.action_mode_close_button);
        this.f1020l = viewFindViewById;
        viewFindViewById.setOnClickListener(new j(2, aVar));
        m mVarC = aVar.c();
        C0132k c0132k = this.f1014d;
        if (c0132k != null) {
            c0132k.e();
            C0124g c0124g = c0132k.f2751t;
            if (c0124g != null && c0124g.b()) {
                c0124g.f2572i.dismiss();
            }
        }
        C0132k c0132k2 = new C0132k(getContext());
        this.f1014d = c0132k2;
        c0132k2.f2743l = true;
        c0132k2.f2744m = true;
        ViewGroup.LayoutParams layoutParams = new ViewGroup.LayoutParams(-2, -1);
        mVarC.b(this.f1014d, this.b);
        C0132k c0132k3 = this.f1014d;
        A a2 = c0132k3.f2739h;
        if (a2 == null) {
            A a3 = (A) c0132k3.f2737d.inflate(c0132k3.f, (ViewGroup) this, false);
            c0132k3.f2739h = a3;
            a3.a(c0132k3.f2736c);
            c0132k3.c();
        }
        A a4 = c0132k3.f2739h;
        if (a2 != a4) {
            ((ActionMenuView) a4).setPresenter(c0132k3);
        }
        ActionMenuView actionMenuView = (ActionMenuView) a4;
        this.f1013c = actionMenuView;
        actionMenuView.setBackground(null);
        addView(this.f1013c, layoutParams);
    }

    public final void d() {
        if (this.f1022n == null) {
            LayoutInflater.from(getContext()).inflate(R.layout.abc_action_bar_title_item, this);
            LinearLayout linearLayout = (LinearLayout) getChildAt(getChildCount() - 1);
            this.f1022n = linearLayout;
            this.f1023o = (TextView) linearLayout.findViewById(R.id.action_bar_title);
            this.f1024p = (TextView) this.f1022n.findViewById(R.id.action_bar_subtitle);
            int i2 = this.f1025q;
            if (i2 != 0) {
                this.f1023o.setTextAppearance(getContext(), i2);
            }
            int i3 = this.f1026r;
            if (i3 != 0) {
                this.f1024p.setTextAppearance(getContext(), i3);
            }
        }
        this.f1023o.setText(this.f1017i);
        this.f1024p.setText(this.f1018j);
        boolean zIsEmpty = TextUtils.isEmpty(this.f1017i);
        boolean zIsEmpty2 = TextUtils.isEmpty(this.f1018j);
        this.f1024p.setVisibility(!zIsEmpty2 ? 0 : 8);
        this.f1022n.setVisibility((zIsEmpty && zIsEmpty2) ? 8 : 0);
        if (this.f1022n.getParent() == null) {
            addView(this.f1022n);
        }
    }

    public final void e() {
        removeAllViews();
        this.f1021m = null;
        this.f1013c = null;
        this.f1014d = null;
        View view = this.f1020l;
        if (view != null) {
            view.setOnClickListener(null);
        }
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateDefaultLayoutParams() {
        return new ViewGroup.MarginLayoutParams(-1, -2);
    }

    @Override // android.view.ViewGroup
    public final ViewGroup.LayoutParams generateLayoutParams(AttributeSet attributeSet) {
        return new ViewGroup.MarginLayoutParams(getContext(), attributeSet);
    }

    public int getAnimatedVisibility() {
        return this.f != null ? this.f1012a.b : getVisibility();
    }

    public int getContentHeight() {
        return this.f1015e;
    }

    public CharSequence getSubtitle() {
        return this.f1018j;
    }

    public CharSequence getTitle() {
        return this.f1017i;
    }

    @Override // android.view.View
    /* JADX INFO: renamed from: h, reason: merged with bridge method [inline-methods] */
    public final void setVisibility(int i2) {
        if (i2 != getVisibility()) {
            K k2 = this.f;
            if (k2 != null) {
                k2.b();
            }
            super.setVisibility(i2);
        }
    }

    public final K i(int i2, long j2) {
        K k2 = this.f;
        if (k2 != null) {
            k2.b();
        }
        C0112a c0112a = this.f1012a;
        if (i2 != 0) {
            K kA = J.a(this);
            kA.a(0.0f);
            kA.c(j2);
            c0112a.f2691c.f = kA;
            c0112a.b = i2;
            kA.d(c0112a);
            return kA;
        }
        if (getVisibility() != 0) {
            setAlpha(0.0f);
        }
        K kA2 = J.a(this);
        kA2.a(1.0f);
        kA2.c(j2);
        c0112a.f2691c.f = kA2;
        c0112a.b = i2;
        kA2.d(c0112a);
        return kA2;
    }

    @Override // android.view.View
    public final void onConfigurationChanged(Configuration configuration) {
        int i2;
        super.onConfigurationChanged(configuration);
        TypedArray typedArrayObtainStyledAttributes = getContext().obtainStyledAttributes(null, a.f1977a, R.attr.actionBarStyle, 0);
        setContentHeight(typedArrayObtainStyledAttributes.getLayoutDimension(13, 0));
        typedArrayObtainStyledAttributes.recycle();
        C0132k c0132k = this.f1014d;
        if (c0132k != null) {
            Configuration configuration2 = c0132k.b.getResources().getConfiguration();
            int i3 = configuration2.screenWidthDp;
            int i4 = configuration2.screenHeightDp;
            if (configuration2.smallestScreenWidthDp > 600 || i3 > 600 || ((i3 > 960 && i4 > 720) || (i3 > 720 && i4 > 960))) {
                i2 = 5;
            } else if (i3 >= 500 || ((i3 > 640 && i4 > 480) || (i3 > 480 && i4 > 640))) {
                i2 = 4;
            } else {
                i2 = i3 >= 360 ? 3 : 2;
            }
            c0132k.f2747p = i2;
            m mVar = c0132k.f2736c;
            if (mVar != null) {
                mVar.p(true);
            }
        }
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        C0132k c0132k = this.f1014d;
        if (c0132k != null) {
            c0132k.e();
            C0124g c0124g = this.f1014d.f2751t;
            if (c0124g == null || !c0124g.b()) {
                return;
            }
            c0124g.f2572i.dismiss();
        }
    }

    @Override // android.view.View
    public final boolean onHoverEvent(MotionEvent motionEvent) {
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 9) {
            this.f1016h = false;
        }
        if (!this.f1016h) {
            boolean zOnHoverEvent = super.onHoverEvent(motionEvent);
            if (actionMasked == 9 && !zOnHoverEvent) {
                this.f1016h = true;
            }
        }
        if (actionMasked == 10 || actionMasked == 3) {
            this.f1016h = false;
        }
        return true;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        boolean z3 = i1.f2732a;
        boolean z4 = getLayoutDirection() == 1;
        int paddingRight = z4 ? (i4 - i2) - getPaddingRight() : getPaddingLeft();
        int paddingTop = getPaddingTop();
        int paddingTop2 = ((i5 - i3) - getPaddingTop()) - getPaddingBottom();
        View view = this.f1019k;
        if (view != null && view.getVisibility() != 8) {
            ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) this.f1019k.getLayoutParams();
            int i6 = z4 ? marginLayoutParams.rightMargin : marginLayoutParams.leftMargin;
            int i7 = z4 ? marginLayoutParams.leftMargin : marginLayoutParams.rightMargin;
            int i8 = z4 ? paddingRight - i6 : paddingRight + i6;
            int iG = g(this.f1019k, i8, paddingTop, paddingTop2, z4) + i8;
            paddingRight = z4 ? iG - i7 : iG + i7;
        }
        LinearLayout linearLayout = this.f1022n;
        if (linearLayout != null && this.f1021m == null && linearLayout.getVisibility() != 8) {
            paddingRight += g(this.f1022n, paddingRight, paddingTop, paddingTop2, z4);
        }
        View view2 = this.f1021m;
        if (view2 != null) {
            g(view2, paddingRight, paddingTop, paddingTop2, z4);
        }
        int paddingLeft = z4 ? getPaddingLeft() : (i4 - i2) - getPaddingRight();
        ActionMenuView actionMenuView = this.f1013c;
        if (actionMenuView != null) {
            g(actionMenuView, paddingLeft, paddingTop, paddingTop2, !z4);
        }
    }

    @Override // android.view.View
    public final void onMeasure(int i2, int i3) {
        if (View.MeasureSpec.getMode(i2) != 1073741824) {
            throw new IllegalStateException(getClass().getSimpleName().concat(" can only be used with android:layout_width=\"match_parent\" (or fill_parent)"));
        }
        if (View.MeasureSpec.getMode(i3) == 0) {
            throw new IllegalStateException(getClass().getSimpleName().concat(" can only be used with android:layout_height=\"wrap_content\""));
        }
        int size = View.MeasureSpec.getSize(i2);
        int size2 = this.f1015e;
        if (size2 <= 0) {
            size2 = View.MeasureSpec.getSize(i3);
        }
        int paddingBottom = getPaddingBottom() + getPaddingTop();
        int paddingLeft = (size - getPaddingLeft()) - getPaddingRight();
        int iMin = size2 - paddingBottom;
        int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, Integer.MIN_VALUE);
        View view = this.f1019k;
        if (view != null) {
            int iF = f(view, paddingLeft, iMakeMeasureSpec);
            ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) this.f1019k.getLayoutParams();
            paddingLeft = iF - (marginLayoutParams.leftMargin + marginLayoutParams.rightMargin);
        }
        ActionMenuView actionMenuView = this.f1013c;
        if (actionMenuView != null && actionMenuView.getParent() == this) {
            paddingLeft = f(this.f1013c, paddingLeft, iMakeMeasureSpec);
        }
        LinearLayout linearLayout = this.f1022n;
        if (linearLayout != null && this.f1021m == null) {
            if (this.f1027s) {
                this.f1022n.measure(View.MeasureSpec.makeMeasureSpec(0, 0), iMakeMeasureSpec);
                int measuredWidth = this.f1022n.getMeasuredWidth();
                boolean z2 = measuredWidth <= paddingLeft;
                if (z2) {
                    paddingLeft -= measuredWidth;
                }
                this.f1022n.setVisibility(z2 ? 0 : 8);
            } else {
                paddingLeft = f(linearLayout, paddingLeft, iMakeMeasureSpec);
            }
        }
        View view2 = this.f1021m;
        if (view2 != null) {
            ViewGroup.LayoutParams layoutParams = view2.getLayoutParams();
            int i4 = layoutParams.width;
            int i5 = i4 != -2 ? 1073741824 : Integer.MIN_VALUE;
            if (i4 >= 0) {
                paddingLeft = Math.min(i4, paddingLeft);
            }
            int i6 = layoutParams.height;
            int i7 = i6 == -2 ? Integer.MIN_VALUE : 1073741824;
            if (i6 >= 0) {
                iMin = Math.min(i6, iMin);
            }
            this.f1021m.measure(View.MeasureSpec.makeMeasureSpec(paddingLeft, i5), View.MeasureSpec.makeMeasureSpec(iMin, i7));
        }
        if (this.f1015e > 0) {
            setMeasuredDimension(size, size2);
            return;
        }
        int childCount = getChildCount();
        int i8 = 0;
        for (int i9 = 0; i9 < childCount; i9++) {
            int measuredHeight = getChildAt(i9).getMeasuredHeight() + paddingBottom;
            if (measuredHeight > i8) {
                i8 = measuredHeight;
            }
        }
        setMeasuredDimension(size, i8);
    }

    @Override // android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 0) {
            this.g = false;
        }
        if (!this.g) {
            boolean zOnTouchEvent = super.onTouchEvent(motionEvent);
            if (actionMasked == 0 && !zOnTouchEvent) {
                this.g = true;
            }
        }
        if (actionMasked == 1 || actionMasked == 3) {
            this.g = false;
        }
        return true;
    }

    public void setContentHeight(int i2) {
        this.f1015e = i2;
    }

    public void setCustomView(View view) {
        LinearLayout linearLayout;
        View view2 = this.f1021m;
        if (view2 != null) {
            removeView(view2);
        }
        this.f1021m = view;
        if (view != null && (linearLayout = this.f1022n) != null) {
            removeView(linearLayout);
            this.f1022n = null;
        }
        if (view != null) {
            addView(view);
        }
        requestLayout();
    }

    public void setSubtitle(CharSequence charSequence) {
        this.f1018j = charSequence;
        d();
    }

    public void setTitle(CharSequence charSequence) {
        this.f1017i = charSequence;
        d();
        J.m(this, charSequence);
    }

    public void setTitleOptional(boolean z2) {
        if (z2 != this.f1027s) {
            requestLayout();
        }
        this.f1027s = z2;
    }

    @Override // android.view.ViewGroup
    public final boolean shouldDelayChildPressedState() {
        return false;
    }
}
