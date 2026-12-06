package com.google.android.material.internal;

import H0.f;
import K.J;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.StateListDrawable;
import android.util.AttributeSet;
import android.util.TypedValue;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewStub;
import android.widget.CheckedTextView;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import java.util.WeakHashMap;
import p011i.o;
import p011i.z;
import p013j.C0156w0;
import p013j.e1;
import p044z0.d;

/* JADX INFO: loaded from: classes.dex */
public class NavigationMenuItemView extends d implements z {

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public static final int[] f1833G = {R.attr.state_checked};

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public FrameLayout f1834A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public o f1835B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public ColorStateList f1836C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public boolean f1837D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public Drawable f1838E;
    public final f F;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f1839v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public boolean f1840w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public boolean f1841x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final boolean f1842y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final CheckedTextView f1843z;

    public NavigationMenuItemView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.f1842y = true;
        f fVar = new f(4, this);
        this.F = fVar;
        setOrientation(0);
        LayoutInflater.from(context).inflate(com.fortid.cryptowallet.R.layout.design_navigation_menu_item, (ViewGroup) this, true);
        setIconSize(context.getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.design_navigation_icon_size));
        CheckedTextView checkedTextView = (CheckedTextView) findViewById(com.fortid.cryptowallet.R.id.design_menu_item_text);
        this.f1843z = checkedTextView;
        checkedTextView.setDuplicateParentStateEnabled(true);
        J.l(checkedTextView, fVar);
    }

    private void setActionView(View view) {
        if (view != null) {
            if (this.f1834A == null) {
                this.f1834A = (FrameLayout) ((ViewStub) findViewById(com.fortid.cryptowallet.R.id.design_menu_item_action_area_stub)).inflate();
            }
            if (view.getParent() != null) {
                ((ViewGroup) view.getParent()).removeView(view);
            }
            this.f1834A.removeAllViews();
            this.f1834A.addView(view);
        }
    }

    @Override // p011i.z
    public final void c(o oVar) {
        StateListDrawable stateListDrawable;
        this.f1835B = oVar;
        int i2 = oVar.f2535a;
        if (i2 > 0) {
            setId(i2);
        }
        setVisibility(oVar.isVisible() ? 0 : 8);
        if (getBackground() == null) {
            TypedValue typedValue = new TypedValue();
            if (getContext().getTheme().resolveAttribute(com.fortid.cryptowallet.R.attr.colorControlHighlight, typedValue, true)) {
                stateListDrawable = new StateListDrawable();
                stateListDrawable.addState(f1833G, new ColorDrawable(typedValue.data));
                stateListDrawable.addState(ViewGroup.EMPTY_STATE_SET, new ColorDrawable(0));
            } else {
                stateListDrawable = null;
            }
            WeakHashMap weakHashMap = J.f401a;
            setBackground(stateListDrawable);
        }
        setCheckable(oVar.isCheckable());
        setChecked(oVar.isChecked());
        setEnabled(oVar.isEnabled());
        setTitle(oVar.f2538e);
        setIcon(oVar.getIcon());
        setActionView(oVar.getActionView());
        setContentDescription(oVar.f2548q);
        e1.a(this, oVar.f2549r);
        o oVar2 = this.f1835B;
        CharSequence charSequence = oVar2.f2538e;
        CheckedTextView checkedTextView = this.f1843z;
        if (charSequence == null && oVar2.getIcon() == null && this.f1835B.getActionView() != null) {
            checkedTextView.setVisibility(8);
            FrameLayout frameLayout = this.f1834A;
            if (frameLayout != null) {
                C0156w0 c0156w0 = (C0156w0) frameLayout.getLayoutParams();
                ((LinearLayout.LayoutParams) c0156w0).width = -1;
                this.f1834A.setLayoutParams(c0156w0);
                return;
            }
            return;
        }
        checkedTextView.setVisibility(0);
        FrameLayout frameLayout2 = this.f1834A;
        if (frameLayout2 != null) {
            C0156w0 c0156w1 = (C0156w0) frameLayout2.getLayoutParams();
            ((LinearLayout.LayoutParams) c0156w1).width = -2;
            this.f1834A.setLayoutParams(c0156w1);
        }
    }

    @Override // p011i.z
    public o getItemData() {
        return this.f1835B;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        int[] iArrOnCreateDrawableState = super.onCreateDrawableState(i2 + 1);
        o oVar = this.f1835B;
        if (oVar != null && oVar.isCheckable() && this.f1835B.isChecked()) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1833G);
        }
        return iArrOnCreateDrawableState;
    }

    public void setCheckable(boolean z2) {
        refreshDrawableState();
        if (this.f1841x != z2) {
            this.f1841x = z2;
            this.F.h(this.f1843z, 2048);
        }
    }

    public void setChecked(boolean z2) {
        refreshDrawableState();
        CheckedTextView checkedTextView = this.f1843z;
        checkedTextView.setChecked(z2);
        checkedTextView.setTypeface(checkedTextView.getTypeface(), (z2 && this.f1842y) ? 1 : 0);
    }

    public void setHorizontalPadding(int i2) {
        setPadding(i2, getPaddingTop(), i2, getPaddingBottom());
    }

    public void setIcon(Drawable drawable) {
        if (drawable != null) {
            if (this.f1837D) {
                Drawable.ConstantState constantState = drawable.getConstantState();
                if (constantState != null) {
                    drawable = constantState.newDrawable();
                }
                drawable = drawable.mutate();
                drawable.setTintList(this.f1836C);
            }
            int i2 = this.f1839v;
            drawable.setBounds(0, 0, i2, i2);
        } else if (this.f1840w) {
            if (this.f1838E == null) {
                Resources resources = getResources();
                Resources.Theme theme = getContext().getTheme();
                ThreadLocal threadLocal = B.o.f32a;
                Drawable drawable2 = resources.getDrawable(com.fortid.cryptowallet.R.drawable.navigation_empty_icon, theme);
                this.f1838E = drawable2;
                if (drawable2 != null) {
                    int i3 = this.f1839v;
                    drawable2.setBounds(0, 0, i3, i3);
                }
            }
            drawable = this.f1838E;
        }
        this.f1843z.setCompoundDrawablesRelative(drawable, null, null, null);
    }

    public void setIconPadding(int i2) {
        this.f1843z.setCompoundDrawablePadding(i2);
    }

    public void setIconSize(int i2) {
        this.f1839v = i2;
    }

    public void setIconTintList(ColorStateList colorStateList) {
        this.f1836C = colorStateList;
        this.f1837D = colorStateList != null;
        o oVar = this.f1835B;
        if (oVar != null) {
            setIcon(oVar.getIcon());
        }
    }

    public void setMaxLines(int i2) {
        this.f1843z.setMaxLines(i2);
    }

    public void setNeedsEmptyIcon(boolean z2) {
        this.f1840w = z2;
    }

    public void setTextAppearance(int i2) {
        this.f1843z.setTextAppearance(i2);
    }

    public void setTextColor(ColorStateList colorStateList) {
        this.f1843z.setTextColor(colorStateList);
    }

    public void setTitle(CharSequence charSequence) {
        this.f1843z.setText(charSequence);
    }
}
