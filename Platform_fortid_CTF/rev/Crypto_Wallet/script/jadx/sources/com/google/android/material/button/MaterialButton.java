package com.google.android.material.button;

import F0.j;
import F0.v;
import K.J;
import P.e;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.RippleDrawable;
import android.os.Parcelable;
import android.text.Layout;
import android.text.TextPaint;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.Log;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Button;
import android.widget.Checkable;
import android.widget.CompoundButton;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.WeakHashMap;
import p013j.C0144q;
import p028q0.a;
import p028q0.b;
import p028q0.c;
import p044z0.k;

/* JADX INFO: loaded from: classes.dex */
public class MaterialButton extends C0144q implements Checkable, v {

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public static final int[] f1705r = {R.attr.state_checkable};

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public static final int[] f1706s = {R.attr.state_checked};

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final c f1707d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final LinkedHashSet f1708e;
    public a f;
    public PorterDuff.Mode g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ColorStateList f1709h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public Drawable f1710i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public String f1711j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f1712k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1713l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f1714m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f1715n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f1716o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f1717p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f1718q;

    public MaterialButton(Context context, AttributeSet attributeSet) {
        super(K0.a.a(context, attributeSet, com.fortid.cryptowallet.R.attr.materialButtonStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Button), attributeSet, com.fortid.cryptowallet.R.attr.materialButtonStyle);
        this.f1708e = new LinkedHashSet();
        this.f1716o = false;
        this.f1717p = false;
        Context context2 = getContext();
        TypedArray typedArrayF = k.f(context2, attributeSet, p016k0.a.f2845k, com.fortid.cryptowallet.R.attr.materialButtonStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Button, new int[0]);
        this.f1715n = typedArrayF.getDimensionPixelSize(12, 0);
        int i2 = typedArrayF.getInt(15, -1);
        PorterDuff.Mode mode = PorterDuff.Mode.SRC_IN;
        this.g = k.g(i2, mode);
        this.f1709h = A.a.F(getContext(), typedArrayF, 14);
        this.f1710i = A.a.I(getContext(), typedArrayF, 10);
        this.f1718q = typedArrayF.getInteger(11, 1);
        this.f1712k = typedArrayF.getDimensionPixelSize(13, 0);
        c cVar = new c(this, F0.k.b(context2, attributeSet, com.fortid.cryptowallet.R.attr.materialButtonStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Button).a());
        this.f1707d = cVar;
        cVar.f2944c = typedArrayF.getDimensionPixelOffset(1, 0);
        cVar.f2945d = typedArrayF.getDimensionPixelOffset(2, 0);
        cVar.f2946e = typedArrayF.getDimensionPixelOffset(3, 0);
        cVar.f = typedArrayF.getDimensionPixelOffset(4, 0);
        if (typedArrayF.hasValue(8)) {
            int dimensionPixelSize = typedArrayF.getDimensionPixelSize(8, -1);
            cVar.g = dimensionPixelSize;
            float f = dimensionPixelSize;
            j jVarE = cVar.b.e();
            jVarE.f128e = new F0.a(f);
            jVarE.f = new F0.a(f);
            jVarE.g = new F0.a(f);
            jVarE.f129h = new F0.a(f);
            cVar.c(jVarE.a());
            cVar.f2955p = true;
        }
        cVar.f2947h = typedArrayF.getDimensionPixelSize(20, 0);
        cVar.f2948i = k.g(typedArrayF.getInt(7, -1), mode);
        cVar.f2949j = A.a.F(getContext(), typedArrayF, 6);
        cVar.f2950k = A.a.F(getContext(), typedArrayF, 19);
        cVar.f2951l = A.a.F(getContext(), typedArrayF, 16);
        cVar.f2956q = typedArrayF.getBoolean(5, false);
        cVar.f2959t = typedArrayF.getDimensionPixelSize(9, 0);
        cVar.f2957r = typedArrayF.getBoolean(21, true);
        WeakHashMap weakHashMap = J.f401a;
        int paddingStart = getPaddingStart();
        int paddingTop = getPaddingTop();
        int paddingEnd = getPaddingEnd();
        int paddingBottom = getPaddingBottom();
        if (typedArrayF.hasValue(0)) {
            cVar.f2954o = true;
            setSupportBackgroundTintList(cVar.f2949j);
            setSupportBackgroundTintMode(cVar.f2948i);
        } else {
            cVar.e();
        }
        setPaddingRelative(paddingStart + cVar.f2944c, paddingTop + cVar.f2946e, paddingEnd + cVar.f2945d, paddingBottom + cVar.f);
        typedArrayF.recycle();
        setCompoundDrawablePadding(this.f1715n);
        d(this.f1710i != null);
    }

    private Layout.Alignment getActualTextAlignment() {
        int textAlignment = getTextAlignment();
        if (textAlignment == 1) {
            return getGravityTextAlignment();
        }
        if (textAlignment == 6 || textAlignment == 3) {
            return Layout.Alignment.ALIGN_OPPOSITE;
        }
        return textAlignment != 4 ? Layout.Alignment.ALIGN_NORMAL : Layout.Alignment.ALIGN_CENTER;
    }

    private Layout.Alignment getGravityTextAlignment() {
        int gravity = getGravity() & 8388615;
        if (gravity != 1) {
            return (gravity == 5 || gravity == 8388613) ? Layout.Alignment.ALIGN_OPPOSITE : Layout.Alignment.ALIGN_NORMAL;
        }
        return Layout.Alignment.ALIGN_CENTER;
    }

    private int getTextHeight() {
        if (getLineCount() > 1) {
            return getLayout().getHeight();
        }
        TextPaint paint = getPaint();
        String string = getText().toString();
        if (getTransformationMethod() != null) {
            string = getTransformationMethod().getTransformation(string, this).toString();
        }
        Rect rect = new Rect();
        paint.getTextBounds(string, 0, string.length(), rect);
        return Math.min(rect.height(), getLayout().getHeight());
    }

    private int getTextLayoutWidth() {
        int lineCount = getLineCount();
        float fMax = 0.0f;
        for (int i2 = 0; i2 < lineCount; i2++) {
            fMax = Math.max(fMax, getLayout().getLineWidth(i2));
        }
        return (int) Math.ceil(fMax);
    }

    public final boolean a() {
        c cVar = this.f1707d;
        return cVar != null && cVar.f2956q;
    }

    public final boolean b() {
        c cVar = this.f1707d;
        return (cVar == null || cVar.f2954o) ? false : true;
    }

    public final void c() {
        int i2 = this.f1718q;
        boolean z2 = true;
        if (i2 != 1 && i2 != 2) {
            z2 = false;
        }
        if (z2) {
            setCompoundDrawablesRelative(this.f1710i, null, null, null);
            return;
        }
        if (i2 == 3 || i2 == 4) {
            setCompoundDrawablesRelative(null, null, this.f1710i, null);
        } else if (i2 == 16 || i2 == 32) {
            setCompoundDrawablesRelative(null, this.f1710i, null, null);
        }
    }

    public final void d(boolean z2) {
        Drawable drawable = this.f1710i;
        if (drawable != null) {
            Drawable drawableMutate = drawable.mutate();
            this.f1710i = drawableMutate;
            drawableMutate.setTintList(this.f1709h);
            PorterDuff.Mode mode = this.g;
            if (mode != null) {
                this.f1710i.setTintMode(mode);
            }
            int intrinsicWidth = this.f1712k;
            if (intrinsicWidth == 0) {
                intrinsicWidth = this.f1710i.getIntrinsicWidth();
            }
            int intrinsicHeight = this.f1712k;
            if (intrinsicHeight == 0) {
                intrinsicHeight = this.f1710i.getIntrinsicHeight();
            }
            Drawable drawable2 = this.f1710i;
            int i2 = this.f1713l;
            int i3 = this.f1714m;
            drawable2.setBounds(i2, i3, intrinsicWidth + i2, intrinsicHeight + i3);
            this.f1710i.setVisible(true, z2);
        }
        if (z2) {
            c();
            return;
        }
        Drawable[] compoundDrawablesRelative = getCompoundDrawablesRelative();
        Drawable drawable3 = compoundDrawablesRelative[0];
        Drawable drawable4 = compoundDrawablesRelative[1];
        Drawable drawable5 = compoundDrawablesRelative[2];
        int i4 = this.f1718q;
        if (((i4 == 1 || i4 == 2) && drawable3 != this.f1710i) || (((i4 == 3 || i4 == 4) && drawable5 != this.f1710i) || ((i4 == 16 || i4 == 32) && drawable4 != this.f1710i))) {
            c();
        }
    }

    public final void e(int i2, int i3) {
        if (this.f1710i == null || getLayout() == null) {
            return;
        }
        int i4 = this.f1718q;
        if (!(i4 == 1 || i4 == 2) && i4 != 3 && i4 != 4) {
            if (i4 == 16 || i4 == 32) {
                this.f1713l = 0;
                if (i4 == 16) {
                    this.f1714m = 0;
                    d(false);
                    return;
                }
                int intrinsicHeight = this.f1712k;
                if (intrinsicHeight == 0) {
                    intrinsicHeight = this.f1710i.getIntrinsicHeight();
                }
                int iMax = Math.max(0, (((((i3 - getTextHeight()) - getPaddingTop()) - intrinsicHeight) - this.f1715n) - getPaddingBottom()) / 2);
                if (this.f1714m != iMax) {
                    this.f1714m = iMax;
                    d(false);
                    return;
                }
                return;
            }
            return;
        }
        this.f1714m = 0;
        Layout.Alignment actualTextAlignment = getActualTextAlignment();
        int i5 = this.f1718q;
        if (i5 == 1 || i5 == 3 || ((i5 == 2 && actualTextAlignment == Layout.Alignment.ALIGN_NORMAL) || (i5 == 4 && actualTextAlignment == Layout.Alignment.ALIGN_OPPOSITE))) {
            this.f1713l = 0;
            d(false);
            return;
        }
        int intrinsicWidth = this.f1712k;
        if (intrinsicWidth == 0) {
            intrinsicWidth = this.f1710i.getIntrinsicWidth();
        }
        int textLayoutWidth = i2 - getTextLayoutWidth();
        WeakHashMap weakHashMap = J.f401a;
        int paddingEnd = (((textLayoutWidth - getPaddingEnd()) - intrinsicWidth) - this.f1715n) - getPaddingStart();
        if (actualTextAlignment == Layout.Alignment.ALIGN_CENTER) {
            paddingEnd /= 2;
        }
        if ((getLayoutDirection() == 1) != (this.f1718q == 4)) {
            paddingEnd = -paddingEnd;
        }
        if (this.f1713l != paddingEnd) {
            this.f1713l = paddingEnd;
            d(false);
        }
    }

    public String getA11yClassName() {
        if (TextUtils.isEmpty(this.f1711j)) {
            return (a() ? CompoundButton.class : Button.class).getName();
        }
        return this.f1711j;
    }

    @Override // android.view.View
    public ColorStateList getBackgroundTintList() {
        return getSupportBackgroundTintList();
    }

    @Override // android.view.View
    public PorterDuff.Mode getBackgroundTintMode() {
        return getSupportBackgroundTintMode();
    }

    public int getCornerRadius() {
        if (b()) {
            return this.f1707d.g;
        }
        return 0;
    }

    public Drawable getIcon() {
        return this.f1710i;
    }

    public int getIconGravity() {
        return this.f1718q;
    }

    public int getIconPadding() {
        return this.f1715n;
    }

    public int getIconSize() {
        return this.f1712k;
    }

    public ColorStateList getIconTint() {
        return this.f1709h;
    }

    public PorterDuff.Mode getIconTintMode() {
        return this.g;
    }

    public int getInsetBottom() {
        return this.f1707d.f;
    }

    public int getInsetTop() {
        return this.f1707d.f2946e;
    }

    public ColorStateList getRippleColor() {
        if (b()) {
            return this.f1707d.f2951l;
        }
        return null;
    }

    public F0.k getShapeAppearanceModel() {
        if (b()) {
            return this.f1707d.b;
        }
        throw new IllegalStateException("Attempted to get ShapeAppearanceModel from a MaterialButton which has an overwritten background.");
    }

    public ColorStateList getStrokeColor() {
        if (b()) {
            return this.f1707d.f2950k;
        }
        return null;
    }

    public int getStrokeWidth() {
        if (b()) {
            return this.f1707d.f2947h;
        }
        return 0;
    }

    @Override // p013j.C0144q
    public ColorStateList getSupportBackgroundTintList() {
        return b() ? this.f1707d.f2949j : super.getSupportBackgroundTintList();
    }

    @Override // p013j.C0144q
    public PorterDuff.Mode getSupportBackgroundTintMode() {
        return b() ? this.f1707d.f2948i : super.getSupportBackgroundTintMode();
    }

    @Override // android.widget.Checkable
    public final boolean isChecked() {
        return this.f1716o;
    }

    @Override // android.widget.TextView, android.view.View
    public final void onAttachedToWindow() {
        super.onAttachedToWindow();
        if (b()) {
            A.a.u0(this, this.f1707d.b(false));
        }
    }

    @Override // android.widget.TextView, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        int[] iArrOnCreateDrawableState = super.onCreateDrawableState(i2 + 2);
        if (a()) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1705r);
        }
        if (this.f1716o) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1706s);
        }
        return iArrOnCreateDrawableState;
    }

    @Override // p013j.C0144q, android.view.View
    public final void onInitializeAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        super.onInitializeAccessibilityEvent(accessibilityEvent);
        accessibilityEvent.setClassName(getA11yClassName());
        accessibilityEvent.setChecked(this.f1716o);
    }

    @Override // p013j.C0144q, android.view.View
    public final void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        accessibilityNodeInfo.setClassName(getA11yClassName());
        accessibilityNodeInfo.setCheckable(a());
        accessibilityNodeInfo.setChecked(this.f1716o);
        accessibilityNodeInfo.setClickable(isClickable());
    }

    @Override // p013j.C0144q, android.widget.TextView, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        e(getMeasuredWidth(), getMeasuredHeight());
    }

    @Override // android.widget.TextView, android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        if (!(parcelable instanceof b)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        b bVar = (b) parcelable;
        super.onRestoreInstanceState(bVar.g);
        setChecked(bVar.f2942i);
    }

    @Override // android.widget.TextView, android.view.View
    public final Parcelable onSaveInstanceState() {
        b bVar = new b(super.onSaveInstanceState());
        bVar.f2942i = this.f1716o;
        return bVar;
    }

    @Override // p013j.C0144q, android.widget.TextView
    public final void onTextChanged(CharSequence charSequence, int i2, int i3, int i4) {
        super.onTextChanged(charSequence, i2, i3, i4);
        e(getMeasuredWidth(), getMeasuredHeight());
    }

    @Override // android.view.View
    public final boolean performClick() {
        if (this.f1707d.f2957r) {
            toggle();
        }
        return super.performClick();
    }

    @Override // android.view.View
    public final void refreshDrawableState() {
        super.refreshDrawableState();
        if (this.f1710i != null) {
            if (this.f1710i.setState(getDrawableState())) {
                invalidate();
            }
        }
    }

    public void setA11yClassName(String str) {
        this.f1711j = str;
    }

    @Override // android.view.View
    public void setBackground(Drawable drawable) {
        setBackgroundDrawable(drawable);
    }

    @Override // android.view.View
    public void setBackgroundColor(int i2) {
        if (!b()) {
            super.setBackgroundColor(i2);
            return;
        }
        c cVar = this.f1707d;
        if (cVar.b(false) != null) {
            cVar.b(false).setTint(i2);
        }
    }

    @Override // p013j.C0144q, android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        if (!b()) {
            super.setBackgroundDrawable(drawable);
            return;
        }
        if (drawable == getBackground()) {
            getBackground().setState(drawable.getState());
            return;
        }
        Log.w("MaterialButton", "MaterialButton manages its own background to control elevation, shape, color and states. Consider using backgroundTint, shapeAppearance and other attributes where available. A custom background will ignore these attributes and you should consider handling interaction states such as pressed, focused and disabled");
        c cVar = this.f1707d;
        cVar.f2954o = true;
        ColorStateList colorStateList = cVar.f2949j;
        MaterialButton materialButton = cVar.f2943a;
        materialButton.setSupportBackgroundTintList(colorStateList);
        materialButton.setSupportBackgroundTintMode(cVar.f2948i);
        super.setBackgroundDrawable(drawable);
    }

    @Override // p013j.C0144q, android.view.View
    public void setBackgroundResource(int i2) {
        setBackgroundDrawable(i2 != 0 ? e.s(getContext(), i2) : null);
    }

    @Override // android.view.View
    public void setBackgroundTintList(ColorStateList colorStateList) {
        setSupportBackgroundTintList(colorStateList);
    }

    @Override // android.view.View
    public void setBackgroundTintMode(PorterDuff.Mode mode) {
        setSupportBackgroundTintMode(mode);
    }

    public void setCheckable(boolean z2) {
        if (b()) {
            this.f1707d.f2956q = z2;
        }
    }

    @Override // android.widget.Checkable
    public void setChecked(boolean z2) {
        if (a() && isEnabled() && this.f1716o != z2) {
            this.f1716o = z2;
            refreshDrawableState();
            if (getParent() instanceof MaterialButtonToggleGroup) {
                MaterialButtonToggleGroup materialButtonToggleGroup = (MaterialButtonToggleGroup) getParent();
                boolean z3 = this.f1716o;
                if (!materialButtonToggleGroup.f) {
                    materialButtonToggleGroup.b(getId(), z3);
                }
            }
            if (this.f1717p) {
                return;
            }
            this.f1717p = true;
            Iterator it = this.f1708e.iterator();
            if (it.hasNext()) {
                it.next().getClass();
                throw new ClassCastException();
            }
            this.f1717p = false;
        }
    }

    public void setCornerRadius(int i2) {
        if (b()) {
            c cVar = this.f1707d;
            if (cVar.f2955p && cVar.g == i2) {
                return;
            }
            cVar.g = i2;
            cVar.f2955p = true;
            float f = i2;
            j jVarE = cVar.b.e();
            jVarE.f128e = new F0.a(f);
            jVarE.f = new F0.a(f);
            jVarE.g = new F0.a(f);
            jVarE.f129h = new F0.a(f);
            cVar.c(jVarE.a());
        }
    }

    public void setCornerRadiusResource(int i2) {
        if (b()) {
            setCornerRadius(getResources().getDimensionPixelSize(i2));
        }
    }

    @Override // android.view.View
    public void setElevation(float f) {
        super.setElevation(f);
        if (b()) {
            this.f1707d.b(false).k(f);
        }
    }

    public void setIcon(Drawable drawable) {
        if (this.f1710i != drawable) {
            this.f1710i = drawable;
            d(true);
            e(getMeasuredWidth(), getMeasuredHeight());
        }
    }

    public void setIconGravity(int i2) {
        if (this.f1718q != i2) {
            this.f1718q = i2;
            e(getMeasuredWidth(), getMeasuredHeight());
        }
    }

    public void setIconPadding(int i2) {
        if (this.f1715n != i2) {
            this.f1715n = i2;
            setCompoundDrawablePadding(i2);
        }
    }

    public void setIconResource(int i2) {
        setIcon(i2 != 0 ? e.s(getContext(), i2) : null);
    }

    public void setIconSize(int i2) {
        if (i2 < 0) {
            throw new IllegalArgumentException("iconSize cannot be less than 0");
        }
        if (this.f1712k != i2) {
            this.f1712k = i2;
            d(true);
        }
    }

    public void setIconTint(ColorStateList colorStateList) {
        if (this.f1709h != colorStateList) {
            this.f1709h = colorStateList;
            d(false);
        }
    }

    public void setIconTintMode(PorterDuff.Mode mode) {
        if (this.g != mode) {
            this.g = mode;
            d(false);
        }
    }

    public void setIconTintResource(int i2) {
        setIconTint(A.a.D(getContext(), i2));
    }

    public void setInsetBottom(int i2) {
        c cVar = this.f1707d;
        cVar.d(cVar.f2946e, i2);
    }

    public void setInsetTop(int i2) {
        c cVar = this.f1707d;
        cVar.d(i2, cVar.f);
    }

    public void setInternalBackground(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
    }

    public void setOnPressedChangeListenerInternal(a aVar) {
        this.f = aVar;
    }

    @Override // android.view.View
    public void setPressed(boolean z2) {
        a aVar = this.f;
        if (aVar != null) {
            ((MaterialButtonToggleGroup) ((p025p.b) aVar).f2923a).invalidate();
        }
        super.setPressed(z2);
    }

    public void setRippleColor(ColorStateList colorStateList) {
        if (b()) {
            c cVar = this.f1707d;
            if (cVar.f2951l != colorStateList) {
                cVar.f2951l = colorStateList;
                MaterialButton materialButton = cVar.f2943a;
                if (materialButton.getBackground() instanceof RippleDrawable) {
                    ((RippleDrawable) materialButton.getBackground()).setColor(D0.a.a(colorStateList));
                }
            }
        }
    }

    public void setRippleColorResource(int i2) {
        if (b()) {
            setRippleColor(A.a.D(getContext(), i2));
        }
    }

    @Override // F0.v
    public void setShapeAppearanceModel(F0.k kVar) {
        if (!b()) {
            throw new IllegalStateException("Attempted to set ShapeAppearanceModel on a MaterialButton which has an overwritten background.");
        }
        this.f1707d.c(kVar);
    }

    public void setShouldDrawSurfaceColorStroke(boolean z2) {
        if (b()) {
            c cVar = this.f1707d;
            cVar.f2953n = z2;
            cVar.f();
        }
    }

    public void setStrokeColor(ColorStateList colorStateList) {
        if (b()) {
            c cVar = this.f1707d;
            if (cVar.f2950k != colorStateList) {
                cVar.f2950k = colorStateList;
                cVar.f();
            }
        }
    }

    public void setStrokeColorResource(int i2) {
        if (b()) {
            setStrokeColor(A.a.D(getContext(), i2));
        }
    }

    public void setStrokeWidth(int i2) {
        if (b()) {
            c cVar = this.f1707d;
            if (cVar.f2947h != i2) {
                cVar.f2947h = i2;
                cVar.f();
            }
        }
    }

    public void setStrokeWidthResource(int i2) {
        if (b()) {
            setStrokeWidth(getResources().getDimensionPixelSize(i2));
        }
    }

    @Override // p013j.C0144q
    public void setSupportBackgroundTintList(ColorStateList colorStateList) {
        if (!b()) {
            super.setSupportBackgroundTintList(colorStateList);
            return;
        }
        c cVar = this.f1707d;
        if (cVar.f2949j != colorStateList) {
            cVar.f2949j = colorStateList;
            if (cVar.b(false) != null) {
                cVar.b(false).setTintList(cVar.f2949j);
            }
        }
    }

    @Override // p013j.C0144q
    public void setSupportBackgroundTintMode(PorterDuff.Mode mode) {
        if (!b()) {
            super.setSupportBackgroundTintMode(mode);
            return;
        }
        c cVar = this.f1707d;
        if (cVar.f2948i != mode) {
            cVar.f2948i = mode;
            if (cVar.b(false) == null || cVar.f2948i == null) {
                return;
            }
            cVar.b(false).setTintMode(cVar.f2948i);
        }
    }

    @Override // android.view.View
    public void setTextAlignment(int i2) {
        super.setTextAlignment(i2);
        e(getMeasuredWidth(), getMeasuredHeight());
    }

    public void setToggleCheckedStateOnClick(boolean z2) {
        this.f1707d.f2957r = z2;
    }

    @Override // android.widget.Checkable
    public final void toggle() {
        setChecked(!this.f1716o);
    }
}
