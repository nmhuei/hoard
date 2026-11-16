package p021n;

import android.content.res.ColorStateList;
import android.graphics.Canvas;
import android.graphics.ColorFilter;
import android.graphics.Outline;
import android.graphics.Paint;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;

/* JADX INFO: loaded from: classes.dex */
public final class b extends Drawable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public float f2888a;
    public final Paint b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final RectF f2889c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Rect f2890d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f2891e;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ColorStateList f2892h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public PorterDuffColorFilter f2893i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public ColorStateList f2894j;
    public boolean f = false;
    public boolean g = true;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public PorterDuff.Mode f2895k = PorterDuff.Mode.SRC_IN;

    public b(ColorStateList colorStateList, float f) {
        this.f2888a = f;
        Paint paint = new Paint(5);
        this.b = paint;
        colorStateList = colorStateList == null ? ColorStateList.valueOf(0) : colorStateList;
        this.f2892h = colorStateList;
        paint.setColor(colorStateList.getColorForState(getState(), this.f2892h.getDefaultColor()));
        this.f2889c = new RectF();
        this.f2890d = new Rect();
    }

    public final PorterDuffColorFilter a(ColorStateList colorStateList, PorterDuff.Mode mode) {
        if (colorStateList == null || mode == null) {
            return null;
        }
        return new PorterDuffColorFilter(colorStateList.getColorForState(getState(), 0), mode);
    }

    public final void b(Rect rect) {
        if (rect == null) {
            rect = getBounds();
        }
        RectF rectF = this.f2889c;
        rectF.set(rect.left, rect.top, rect.right, rect.bottom);
        Rect rect2 = this.f2890d;
        rect2.set(rect);
        if (this.f) {
            rect2.inset((int) Math.ceil(c.a(this.f2891e, this.f2888a, this.g)), (int) Math.ceil(c.b(this.f2891e, this.f2888a, this.g)));
            rectF.set(rect2);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void draw(Canvas canvas) {
        boolean z2;
        Paint paint = this.b;
        if (this.f2893i == null || paint.getColorFilter() != null) {
            z2 = false;
        } else {
            paint.setColorFilter(this.f2893i);
            z2 = true;
        }
        RectF rectF = this.f2889c;
        float f = this.f2888a;
        canvas.drawRoundRect(rectF, f, f, paint);
        if (z2) {
            paint.setColorFilter(null);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final int getOpacity() {
        return -3;
    }

    @Override // android.graphics.drawable.Drawable
    public final void getOutline(Outline outline) {
        outline.setRoundRect(this.f2890d, this.f2888a);
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean isStateful() {
        ColorStateList colorStateList;
        ColorStateList colorStateList2 = this.f2894j;
        return (colorStateList2 != null && colorStateList2.isStateful()) || ((colorStateList = this.f2892h) != null && colorStateList.isStateful()) || super.isStateful();
    }

    @Override // android.graphics.drawable.Drawable
    public final void onBoundsChange(Rect rect) {
        super.onBoundsChange(rect);
        b(rect);
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean onStateChange(int[] iArr) {
        PorterDuff.Mode mode;
        ColorStateList colorStateList = this.f2892h;
        int colorForState = colorStateList.getColorForState(iArr, colorStateList.getDefaultColor());
        Paint paint = this.b;
        boolean z2 = colorForState != paint.getColor();
        if (z2) {
            paint.setColor(colorForState);
        }
        ColorStateList colorStateList2 = this.f2894j;
        if (colorStateList2 == null || (mode = this.f2895k) == null) {
            return z2;
        }
        this.f2893i = a(colorStateList2, mode);
        return true;
    }

    @Override // android.graphics.drawable.Drawable
    public final void setAlpha(int i2) {
        this.b.setAlpha(i2);
    }

    @Override // android.graphics.drawable.Drawable
    public final void setColorFilter(ColorFilter colorFilter) {
        this.b.setColorFilter(colorFilter);
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTintList(ColorStateList colorStateList) {
        this.f2894j = colorStateList;
        this.f2893i = a(colorStateList, this.f2895k);
        invalidateSelf();
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTintMode(PorterDuff.Mode mode) {
        this.f2895k = mode;
        this.f2893i = a(this.f2894j, mode);
        invalidateSelf();
    }
}
