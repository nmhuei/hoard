package p021n;

import B.i;
import F0.e;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Color;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.widget.FrameLayout;

/* JADX INFO: loaded from: classes.dex */
public abstract class a extends FrameLayout {
    public static final int[] f = {R.attr.colorBackground};
    public static final e g = new e(25);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f2884a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Rect f2885c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Rect f2886d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final i f2887e;

    public a(Context context, AttributeSet attributeSet) {
        ColorStateList colorStateListValueOf;
        super(context, attributeSet, com.fortid.cryptowallet.R.attr.materialCardViewStyle);
        Rect rect = new Rect();
        this.f2885c = rect;
        this.f2886d = new Rect();
        i iVar = new i(this);
        this.f2887e = iVar;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p019m.a.f2882a, com.fortid.cryptowallet.R.attr.materialCardViewStyle, com.fortid.cryptowallet.R.style.CardView);
        if (typedArrayObtainStyledAttributes.hasValue(2)) {
            colorStateListValueOf = typedArrayObtainStyledAttributes.getColorStateList(2);
        } else {
            TypedArray typedArrayObtainStyledAttributes2 = getContext().obtainStyledAttributes(f);
            int color = typedArrayObtainStyledAttributes2.getColor(0, 0);
            typedArrayObtainStyledAttributes2.recycle();
            float[] fArr = new float[3];
            Color.colorToHSV(color, fArr);
            colorStateListValueOf = ColorStateList.valueOf(fArr[2] > 0.5f ? getResources().getColor(com.fortid.cryptowallet.R.color.cardview_light_background) : getResources().getColor(com.fortid.cryptowallet.R.color.cardview_dark_background));
        }
        float dimension = typedArrayObtainStyledAttributes.getDimension(3, 0.0f);
        float dimension2 = typedArrayObtainStyledAttributes.getDimension(4, 0.0f);
        float dimension3 = typedArrayObtainStyledAttributes.getDimension(5, 0.0f);
        this.f2884a = typedArrayObtainStyledAttributes.getBoolean(7, false);
        this.b = typedArrayObtainStyledAttributes.getBoolean(6, true);
        int dimensionPixelSize = typedArrayObtainStyledAttributes.getDimensionPixelSize(8, 0);
        rect.left = typedArrayObtainStyledAttributes.getDimensionPixelSize(10, dimensionPixelSize);
        rect.top = typedArrayObtainStyledAttributes.getDimensionPixelSize(12, dimensionPixelSize);
        rect.right = typedArrayObtainStyledAttributes.getDimensionPixelSize(11, dimensionPixelSize);
        rect.bottom = typedArrayObtainStyledAttributes.getDimensionPixelSize(9, dimensionPixelSize);
        dimension3 = dimension2 > dimension3 ? dimension2 : dimension3;
        typedArrayObtainStyledAttributes.getDimensionPixelSize(0, 0);
        typedArrayObtainStyledAttributes.getDimensionPixelSize(1, 0);
        typedArrayObtainStyledAttributes.recycle();
        e eVar = g;
        b bVar = new b(colorStateListValueOf, dimension);
        iVar.b = bVar;
        setBackgroundDrawable(bVar);
        setClipToOutline(true);
        setElevation(dimension2);
        eVar.i(iVar, dimension3);
    }

    public ColorStateList getCardBackgroundColor() {
        return ((b) ((Drawable) this.f2887e.b)).f2892h;
    }

    public float getCardElevation() {
        return ((a) this.f2887e.f24c).getElevation();
    }

    public int getContentPaddingBottom() {
        return this.f2885c.bottom;
    }

    public int getContentPaddingLeft() {
        return this.f2885c.left;
    }

    public int getContentPaddingRight() {
        return this.f2885c.right;
    }

    public int getContentPaddingTop() {
        return this.f2885c.top;
    }

    public float getMaxCardElevation() {
        return ((b) ((Drawable) this.f2887e.b)).f2891e;
    }

    public boolean getPreventCornerOverlap() {
        return this.b;
    }

    public float getRadius() {
        return ((b) ((Drawable) this.f2887e.b)).f2888a;
    }

    public boolean getUseCompatPadding() {
        return this.f2884a;
    }

    @Override // android.widget.FrameLayout, android.view.View
    public void onMeasure(int i2, int i3) {
        super.onMeasure(i2, i3);
    }

    public void setCardBackgroundColor(int i2) {
        ColorStateList colorStateListValueOf = ColorStateList.valueOf(i2);
        b bVar = (b) ((Drawable) this.f2887e.b);
        if (colorStateListValueOf == null) {
            bVar.getClass();
            colorStateListValueOf = ColorStateList.valueOf(0);
        }
        bVar.f2892h = colorStateListValueOf;
        bVar.b.setColor(colorStateListValueOf.getColorForState(bVar.getState(), bVar.f2892h.getDefaultColor()));
        bVar.invalidateSelf();
    }

    public void setCardElevation(float f2) {
        ((a) this.f2887e.f24c).setElevation(f2);
    }

    public void setMaxCardElevation(float f2) {
        g.i(this.f2887e, f2);
    }

    @Override // android.view.View
    public void setMinimumHeight(int i2) {
        super.setMinimumHeight(i2);
    }

    @Override // android.view.View
    public void setMinimumWidth(int i2) {
        super.setMinimumWidth(i2);
    }

    @Override // android.view.View
    public final void setPadding(int i2, int i3, int i4, int i5) {
    }

    @Override // android.view.View
    public final void setPaddingRelative(int i2, int i3, int i4, int i5) {
    }

    public void setPreventCornerOverlap(boolean z2) {
        if (z2 != this.b) {
            this.b = z2;
            e eVar = g;
            i iVar = this.f2887e;
            eVar.i(iVar, ((b) ((Drawable) iVar.b)).f2891e);
        }
    }

    public void setRadius(float f2) {
        b bVar = (b) ((Drawable) this.f2887e.b);
        if (f2 == bVar.f2888a) {
            return;
        }
        bVar.f2888a = f2;
        bVar.b(null);
        bVar.invalidateSelf();
    }

    public void setUseCompatPadding(boolean z2) {
        if (this.f2884a != z2) {
            this.f2884a = z2;
            e eVar = g;
            i iVar = this.f2887e;
            eVar.i(iVar, ((b) ((Drawable) iVar.b)).f2891e);
        }
    }

    public void setCardBackgroundColor(ColorStateList colorStateList) {
        b bVar = (b) ((Drawable) this.f2887e.b);
        if (colorStateList == null) {
            bVar.getClass();
            colorStateList = ColorStateList.valueOf(0);
        }
        bVar.f2892h = colorStateList;
        bVar.b.setColor(colorStateList.getColorForState(bVar.getState(), bVar.f2892h.getDefaultColor()));
        bVar.invalidateSelf();
    }
}
