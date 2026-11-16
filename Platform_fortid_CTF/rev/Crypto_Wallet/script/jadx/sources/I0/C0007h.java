package I0;

import android.graphics.Canvas;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;

/* JADX INFO: renamed from: I0.h, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0007h extends F0.g {

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final /* synthetic */ int f307y = 0;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public C0006g f308x;

    @Override // F0.g
    public final void e(Canvas canvas) {
        if (this.f308x.f306q.isEmpty()) {
            super.e(canvas);
            return;
        }
        canvas.save();
        canvas.clipOutRect(this.f308x.f306q);
        super.e(canvas);
        canvas.restore();
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final Drawable mutate() {
        this.f308x = new C0006g(this.f308x);
        return this;
    }

    public final void r(float f, float f2, float f3, float f4) {
        RectF rectF = this.f308x.f306q;
        if (f == rectF.left && f2 == rectF.top && f3 == rectF.right && f4 == rectF.bottom) {
            return;
        }
        rectF.set(f, f2, f3, f4);
        invalidateSelf();
    }
}
