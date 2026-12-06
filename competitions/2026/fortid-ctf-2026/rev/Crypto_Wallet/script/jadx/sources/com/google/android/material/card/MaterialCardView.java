package com.google.android.material.card;

import F0.f;
import F0.g;
import F0.j;
import F0.v;
import P.e;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.RippleDrawable;
import android.os.Build;
import android.util.AttributeSet;
import android.util.Log;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Checkable;
import p021n.a;
import p044z0.k;
import r0.c;

/* JADX INFO: loaded from: classes.dex */
public class MaterialCardView extends a implements Checkable, v {

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static final int[] f1727l = {R.attr.state_checkable};

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public static final int[] f1728m = {R.attr.state_checked};

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public static final int[] f1729n = {com.fortid.cryptowallet.R.attr.state_dragged};

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final c f1730h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final boolean f1731i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f1732j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f1733k;

    /* JADX WARN: Type inference fix 'apply assigned field type' failed
    java.lang.UnsupportedOperationException: ArgType.getObject(), call class: class jadx.core.dex.instructions.args.ArgType$ArrayArg
    	at jadx.core.dex.instructions.args.ArgType.getObject(ArgType.java:596)
    	at jadx.core.dex.attributes.nodes.ClassTypeVarsAttr.getTypeVarsMapFor(ClassTypeVarsAttr.java:35)
    	at jadx.core.dex.nodes.utils.TypeUtils.replaceClassGenerics(TypeUtils.java:177)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.insertExplicitUseCast(FixTypesVisitor.java:397)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryFieldTypeWithNewCasts(FixTypesVisitor.java:359)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.applyFieldType(FixTypesVisitor.java:309)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
     */
    public MaterialCardView(Context context, AttributeSet attributeSet) {
        super(K0.a.a(context, attributeSet, com.fortid.cryptowallet.R.attr.materialCardViewStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_CardView), attributeSet);
        this.f1732j = false;
        this.f1733k = false;
        this.f1731i = true;
        TypedArray typedArrayF = k.f(getContext(), attributeSet, p016k0.a.f2849o, com.fortid.cryptowallet.R.attr.materialCardViewStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_CardView, new int[0]);
        c cVar = new c(this, attributeSet);
        this.f1730h = cVar;
        ColorStateList cardBackgroundColor = super.getCardBackgroundColor();
        g gVar = cVar.f2969c;
        gVar.l(cardBackgroundColor);
        cVar.b.set(super.getContentPaddingLeft(), super.getContentPaddingTop(), super.getContentPaddingRight(), super.getContentPaddingBottom());
        cVar.l();
        MaterialCardView materialCardView = cVar.f2968a;
        ColorStateList colorStateListF = A.a.F(materialCardView.getContext(), typedArrayF, 11);
        cVar.f2978n = colorStateListF;
        if (colorStateListF == null) {
            cVar.f2978n = ColorStateList.valueOf(-1);
        }
        cVar.f2972h = typedArrayF.getDimensionPixelSize(12, 0);
        boolean z2 = typedArrayF.getBoolean(0, false);
        cVar.f2983s = z2;
        materialCardView.setLongClickable(z2);
        cVar.f2976l = A.a.F(materialCardView.getContext(), typedArrayF, 6);
        cVar.g(A.a.I(materialCardView.getContext(), typedArrayF, 2));
        cVar.f = typedArrayF.getDimensionPixelSize(5, 0);
        cVar.f2971e = typedArrayF.getDimensionPixelSize(4, 0);
        cVar.g = typedArrayF.getInteger(3, 8388661);
        ColorStateList colorStateListF2 = A.a.F(materialCardView.getContext(), typedArrayF, 7);
        cVar.f2975k = colorStateListF2;
        if (colorStateListF2 == null) {
            cVar.f2975k = ColorStateList.valueOf(p015k.c.e(materialCardView, com.fortid.cryptowallet.R.attr.colorControlHighlight));
        }
        ColorStateList colorStateListF3 = A.a.F(materialCardView.getContext(), typedArrayF, 1);
        g gVar2 = cVar.f2970d;
        gVar2.l(colorStateListF3 == null ? ColorStateList.valueOf(0) : colorStateListF3);
        int[] iArr = D0.a.f78a;
        RippleDrawable rippleDrawable = cVar.f2979o;
        if (rippleDrawable != null) {
            rippleDrawable.setColor(cVar.f2975k);
        }
        gVar.k(materialCardView.getCardElevation());
        float f = cVar.f2972h;
        ColorStateList colorStateList = cVar.f2978n;
        gVar2.f105a.f97j = f;
        gVar2.invalidateSelf();
        f fVar = gVar2.f105a;
        if (fVar.f93d != colorStateList) {
            fVar.f93d = colorStateList;
            gVar2.onStateChange(gVar2.getState());
        }
        materialCardView.setBackgroundInternal(cVar.d(gVar));
        Drawable drawableC = cVar.j() ? cVar.c() : gVar2;
        cVar.f2973i = drawableC;
        materialCardView.setForeground(cVar.d(drawableC));
        typedArrayF.recycle();
    }

    private RectF getBoundsAsRectF() {
        RectF rectF = new RectF();
        rectF.set(this.f1730h.f2969c.getBounds());
        return rectF;
    }

    public final void b() {
        c cVar;
        RippleDrawable rippleDrawable;
        if (Build.VERSION.SDK_INT <= 26 || (rippleDrawable = (cVar = this.f1730h).f2979o) == null) {
            return;
        }
        Rect bounds = rippleDrawable.getBounds();
        int i2 = bounds.bottom;
        cVar.f2979o.setBounds(bounds.left, bounds.top, bounds.right, i2 - 1);
        cVar.f2979o.setBounds(bounds.left, bounds.top, bounds.right, i2);
    }

    @Override // p021n.a
    public ColorStateList getCardBackgroundColor() {
        return this.f1730h.f2969c.f105a.f92c;
    }

    public ColorStateList getCardForegroundColor() {
        return this.f1730h.f2970d.f105a.f92c;
    }

    public float getCardViewRadius() {
        return super.getRadius();
    }

    public Drawable getCheckedIcon() {
        return this.f1730h.f2974j;
    }

    public int getCheckedIconGravity() {
        return this.f1730h.g;
    }

    public int getCheckedIconMargin() {
        return this.f1730h.f2971e;
    }

    public int getCheckedIconSize() {
        return this.f1730h.f;
    }

    public ColorStateList getCheckedIconTint() {
        return this.f1730h.f2976l;
    }

    @Override // p021n.a
    public int getContentPaddingBottom() {
        return this.f1730h.b.bottom;
    }

    @Override // p021n.a
    public int getContentPaddingLeft() {
        return this.f1730h.b.left;
    }

    @Override // p021n.a
    public int getContentPaddingRight() {
        return this.f1730h.b.right;
    }

    @Override // p021n.a
    public int getContentPaddingTop() {
        return this.f1730h.b.top;
    }

    public float getProgress() {
        return this.f1730h.f2969c.f105a.f96i;
    }

    @Override // p021n.a
    public float getRadius() {
        return this.f1730h.f2969c.g();
    }

    public ColorStateList getRippleColor() {
        return this.f1730h.f2975k;
    }

    public F0.k getShapeAppearanceModel() {
        return this.f1730h.f2977m;
    }

    @Deprecated
    public int getStrokeColor() {
        ColorStateList colorStateList = this.f1730h.f2978n;
        if (colorStateList == null) {
            return -1;
        }
        return colorStateList.getDefaultColor();
    }

    public ColorStateList getStrokeColorStateList() {
        return this.f1730h.f2978n;
    }

    public int getStrokeWidth() {
        return this.f1730h.f2972h;
    }

    @Override // android.widget.Checkable
    public final boolean isChecked() {
        return this.f1732j;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onAttachedToWindow() {
        super.onAttachedToWindow();
        c cVar = this.f1730h;
        cVar.k();
        A.a.u0(this, cVar.f2969c);
    }

    @Override // android.view.ViewGroup, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        int[] iArrOnCreateDrawableState = super.onCreateDrawableState(i2 + 3);
        c cVar = this.f1730h;
        if (cVar != null && cVar.f2983s) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1727l);
        }
        if (this.f1732j) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1728m);
        }
        if (this.f1733k) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1729n);
        }
        return iArrOnCreateDrawableState;
    }

    @Override // android.view.View
    public final void onInitializeAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        super.onInitializeAccessibilityEvent(accessibilityEvent);
        accessibilityEvent.setClassName("androidx.cardview.widget.CardView");
        accessibilityEvent.setChecked(this.f1732j);
    }

    @Override // android.view.View
    public final void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        accessibilityNodeInfo.setClassName("androidx.cardview.widget.CardView");
        c cVar = this.f1730h;
        accessibilityNodeInfo.setCheckable(cVar != null && cVar.f2983s);
        accessibilityNodeInfo.setClickable(isClickable());
        accessibilityNodeInfo.setChecked(this.f1732j);
    }

    @Override // p021n.a, android.widget.FrameLayout, android.view.View
    public final void onMeasure(int i2, int i3) {
        super.onMeasure(i2, i3);
        this.f1730h.e(getMeasuredWidth(), getMeasuredHeight());
    }

    @Override // android.view.View
    public void setBackground(Drawable drawable) {
        setBackgroundDrawable(drawable);
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        if (this.f1731i) {
            c cVar = this.f1730h;
            if (!cVar.f2982r) {
                Log.i("MaterialCardView", "Setting a custom background is not supported.");
                cVar.f2982r = true;
            }
            super.setBackgroundDrawable(drawable);
        }
    }

    public void setBackgroundInternal(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
    }

    @Override // p021n.a
    public void setCardBackgroundColor(ColorStateList colorStateList) {
        this.f1730h.f2969c.l(colorStateList);
    }

    @Override // p021n.a
    public void setCardElevation(float f) {
        super.setCardElevation(f);
        c cVar = this.f1730h;
        cVar.f2969c.k(cVar.f2968a.getCardElevation());
    }

    public void setCardForegroundColor(ColorStateList colorStateList) {
        g gVar = this.f1730h.f2970d;
        if (colorStateList == null) {
            colorStateList = ColorStateList.valueOf(0);
        }
        gVar.l(colorStateList);
    }

    public void setCheckable(boolean z2) {
        this.f1730h.f2983s = z2;
    }

    @Override // android.widget.Checkable
    public void setChecked(boolean z2) {
        if (this.f1732j != z2) {
            toggle();
        }
    }

    public void setCheckedIcon(Drawable drawable) {
        this.f1730h.g(drawable);
    }

    public void setCheckedIconGravity(int i2) {
        c cVar = this.f1730h;
        if (cVar.g != i2) {
            cVar.g = i2;
            MaterialCardView materialCardView = cVar.f2968a;
            cVar.e(materialCardView.getMeasuredWidth(), materialCardView.getMeasuredHeight());
        }
    }

    public void setCheckedIconMargin(int i2) {
        this.f1730h.f2971e = i2;
    }

    public void setCheckedIconMarginResource(int i2) {
        if (i2 != -1) {
            this.f1730h.f2971e = getResources().getDimensionPixelSize(i2);
        }
    }

    public void setCheckedIconResource(int i2) {
        this.f1730h.g(e.s(getContext(), i2));
    }

    public void setCheckedIconSize(int i2) {
        this.f1730h.f = i2;
    }

    public void setCheckedIconSizeResource(int i2) {
        if (i2 != 0) {
            this.f1730h.f = getResources().getDimensionPixelSize(i2);
        }
    }

    public void setCheckedIconTint(ColorStateList colorStateList) {
        c cVar = this.f1730h;
        cVar.f2976l = colorStateList;
        Drawable drawable = cVar.f2974j;
        if (drawable != null) {
            drawable.setTintList(colorStateList);
        }
    }

    @Override // android.view.View
    public void setClickable(boolean z2) {
        super.setClickable(z2);
        c cVar = this.f1730h;
        if (cVar != null) {
            cVar.k();
        }
    }

    public void setDragged(boolean z2) {
        if (this.f1733k != z2) {
            this.f1733k = z2;
            refreshDrawableState();
            b();
            invalidate();
        }
    }

    @Override // p021n.a
    public void setMaxCardElevation(float f) {
        super.setMaxCardElevation(f);
        this.f1730h.m();
    }

    public void setOnCheckedChangeListener(r0.a aVar) {
    }

    @Override // p021n.a
    public void setPreventCornerOverlap(boolean z2) {
        super.setPreventCornerOverlap(z2);
        c cVar = this.f1730h;
        cVar.m();
        cVar.l();
    }

    public void setProgress(float f) {
        c cVar = this.f1730h;
        cVar.f2969c.m(f);
        g gVar = cVar.f2970d;
        if (gVar != null) {
            gVar.m(f);
        }
        g gVar2 = cVar.f2981q;
        if (gVar2 != null) {
            gVar2.m(f);
        }
    }

    @Override // p021n.a
    public void setRadius(float f) {
        super.setRadius(f);
        c cVar = this.f1730h;
        j jVarE = cVar.f2977m.e();
        jVarE.f128e = new F0.a(f);
        jVarE.f = new F0.a(f);
        jVarE.g = new F0.a(f);
        jVarE.f129h = new F0.a(f);
        cVar.h(jVarE.a());
        cVar.f2973i.invalidateSelf();
        if (cVar.i() || (cVar.f2968a.getPreventCornerOverlap() && !cVar.f2969c.j())) {
            cVar.l();
        }
        if (cVar.i()) {
            cVar.m();
        }
    }

    public void setRippleColor(ColorStateList colorStateList) {
        c cVar = this.f1730h;
        cVar.f2975k = colorStateList;
        int[] iArr = D0.a.f78a;
        RippleDrawable rippleDrawable = cVar.f2979o;
        if (rippleDrawable != null) {
            rippleDrawable.setColor(colorStateList);
        }
    }

    public void setRippleColorResource(int i2) {
        ColorStateList colorStateListD = A.a.D(getContext(), i2);
        c cVar = this.f1730h;
        cVar.f2975k = colorStateListD;
        int[] iArr = D0.a.f78a;
        RippleDrawable rippleDrawable = cVar.f2979o;
        if (rippleDrawable != null) {
            rippleDrawable.setColor(colorStateListD);
        }
    }

    @Override // F0.v
    public void setShapeAppearanceModel(F0.k kVar) {
        setClipToOutline(kVar.d(getBoundsAsRectF()));
        this.f1730h.h(kVar);
    }

    public void setStrokeColor(int i2) {
        setStrokeColor(ColorStateList.valueOf(i2));
    }

    public void setStrokeWidth(int i2) {
        c cVar = this.f1730h;
        if (i2 != cVar.f2972h) {
            cVar.f2972h = i2;
            g gVar = cVar.f2970d;
            ColorStateList colorStateList = cVar.f2978n;
            gVar.f105a.f97j = i2;
            gVar.invalidateSelf();
            f fVar = gVar.f105a;
            if (fVar.f93d != colorStateList) {
                fVar.f93d = colorStateList;
                gVar.onStateChange(gVar.getState());
            }
        }
        invalidate();
    }

    @Override // p021n.a
    public void setUseCompatPadding(boolean z2) {
        super.setUseCompatPadding(z2);
        c cVar = this.f1730h;
        cVar.m();
        cVar.l();
    }

    @Override // android.widget.Checkable
    public final void toggle() {
        c cVar = this.f1730h;
        if (cVar != null && cVar.f2983s && isEnabled()) {
            this.f1732j = !this.f1732j;
            refreshDrawableState();
            b();
            cVar.f(this.f1732j, true);
        }
    }

    public void setStrokeColor(ColorStateList colorStateList) {
        c cVar = this.f1730h;
        if (cVar.f2978n != colorStateList) {
            cVar.f2978n = colorStateList;
            g gVar = cVar.f2970d;
            gVar.f105a.f97j = cVar.f2972h;
            gVar.invalidateSelf();
            f fVar = gVar.f105a;
            if (fVar.f93d != colorStateList) {
                fVar.f93d = colorStateList;
                gVar.onStateChange(gVar.getState());
            }
        }
        invalidate();
    }

    @Override // p021n.a
    public void setCardBackgroundColor(int i2) {
        this.f1730h.f2969c.l(ColorStateList.valueOf(i2));
    }
}
