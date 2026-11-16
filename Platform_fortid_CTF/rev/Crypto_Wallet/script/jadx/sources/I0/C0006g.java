package I0;

import android.graphics.RectF;
import android.graphics.drawable.Drawable;

/* JADX INFO: renamed from: I0.g, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0006g extends F0.f {

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final RectF f306q;

    public C0006g(F0.k kVar, RectF rectF) {
        super(kVar);
        this.f306q = rectF;
    }

    @Override // F0.f, android.graphics.drawable.Drawable.ConstantState
    public final Drawable newDrawable() {
        C0007h c0007h = new C0007h(this);
        c0007h.f308x = this;
        c0007h.invalidateSelf();
        return c0007h;
    }

    public C0006g(C0006g c0006g) {
        super(c0006g);
        this.f306q = c0006g.f306q;
    }
}
