package p013j;

import K.C0018j;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import com.fortid.cryptowallet.R;
import p004d.a;

/* JADX INFO: loaded from: classes.dex */
public final class H extends C {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final G f2623e;
    public Drawable f;
    public ColorStateList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public PorterDuff.Mode f2624h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f2625i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f2626j;

    public H(G g) {
        super(g);
        this.g = null;
        this.f2624h = null;
        this.f2625i = false;
        this.f2626j = false;
        this.f2623e = g;
    }

    @Override // p013j.C
    public final void b(AttributeSet attributeSet, int i2) {
        super.b(attributeSet, R.attr.seekBarStyle);
        G g = this.f2623e;
        Context context = g.getContext();
        int[] iArr = a.g;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, R.attr.seekBarStyle);
        J.k(g, g.getContext(), iArr, attributeSet, (TypedArray) c0018jQ.f460c, R.attr.seekBarStyle);
        Drawable drawableI = c0018jQ.i(0);
        if (drawableI != null) {
            g.setThumb(drawableI);
        }
        Drawable drawableH = c0018jQ.h(1);
        Drawable drawable = this.f;
        if (drawable != null) {
            drawable.setCallback(null);
        }
        this.f = drawableH;
        if (drawableH != null) {
            drawableH.setCallback(g);
            drawableH.setLayoutDirection(g.getLayoutDirection());
            if (drawableH.isStateful()) {
                drawableH.setState(g.getDrawableState());
            }
            f();
        }
        g.invalidate();
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        if (typedArray.hasValue(3)) {
            this.f2624h = AbstractC0137m0.b(typedArray.getInt(3, -1), this.f2624h);
            this.f2626j = true;
        }
        if (typedArray.hasValue(2)) {
            this.g = c0018jQ.g(2);
            this.f2625i = true;
        }
        c0018jQ.s();
        f();
    }

    public final void f() {
        Drawable drawable = this.f;
        if (drawable != null) {
            if (this.f2625i || this.f2626j) {
                Drawable drawableMutate = drawable.mutate();
                this.f = drawableMutate;
                if (this.f2625i) {
                    drawableMutate.setTintList(this.g);
                }
                if (this.f2626j) {
                    this.f.setTintMode(this.f2624h);
                }
                if (this.f.isStateful()) {
                    this.f.setState(this.f2623e.getDrawableState());
                }
            }
        }
    }

    public final void g(Canvas canvas) {
        if (this.f != null) {
            G g = this.f2623e;
            int max = g.getMax();
            if (max > 1) {
                int intrinsicWidth = this.f.getIntrinsicWidth();
                int intrinsicHeight = this.f.getIntrinsicHeight();
                int i2 = intrinsicWidth >= 0 ? intrinsicWidth / 2 : 1;
                int i3 = intrinsicHeight >= 0 ? intrinsicHeight / 2 : 1;
                this.f.setBounds(-i2, -i3, i2, i3);
                float width = ((g.getWidth() - g.getPaddingLeft()) - g.getPaddingRight()) / max;
                int iSave = canvas.save();
                canvas.translate(g.getPaddingLeft(), g.getHeight() / 2);
                for (int i4 = 0; i4 <= max; i4++) {
                    this.f.draw(canvas);
                    canvas.translate(width, 0.0f);
                }
                canvas.restoreToCount(iSave);
            }
        }
    }
}
