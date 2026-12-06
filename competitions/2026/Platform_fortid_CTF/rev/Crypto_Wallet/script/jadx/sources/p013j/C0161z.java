package p013j;

import B.d;
import P.e;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Bitmap;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.RippleDrawable;
import android.net.Uri;
import android.util.AttributeSet;
import android.widget.ImageView;

/* JADX INFO: renamed from: j.z, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public class C0161z extends ImageView {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0142p f2823a;
    public final d b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f2824c;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0161z(Context context, AttributeSet attributeSet, int i2) {
        super(context, attributeSet, i2);
        S0.a(context);
        this.f2824c = false;
        R0.a(this, getContext());
        C0142p c0142p = new C0142p(this);
        this.f2823a = c0142p;
        c0142p.d(attributeSet, i2);
        d dVar = new d(this);
        this.b = dVar;
        dVar.e(attributeSet, i2);
    }

    @Override // android.widget.ImageView, android.view.View
    public final void drawableStateChanged() {
        super.drawableStateChanged();
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            c0142p.a();
        }
        d dVar = this.b;
        if (dVar != null) {
            dVar.b();
        }
    }

    public ColorStateList getSupportBackgroundTintList() {
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            return c0142p.b();
        }
        return null;
    }

    public PorterDuff.Mode getSupportBackgroundTintMode() {
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            return c0142p.c();
        }
        return null;
    }

    public ColorStateList getSupportImageTintList() {
        T0 t1;
        d dVar = this.b;
        if (dVar == null || (t1 = (T0) dVar.f13c) == null) {
            return null;
        }
        return t1.f2669a;
    }

    public PorterDuff.Mode getSupportImageTintMode() {
        T0 t1;
        d dVar = this.b;
        if (dVar == null || (t1 = (T0) dVar.f13c) == null) {
            return null;
        }
        return t1.b;
    }

    @Override // android.widget.ImageView, android.view.View
    public final boolean hasOverlappingRendering() {
        return !(((ImageView) this.b.b).getBackground() instanceof RippleDrawable) && super.hasOverlappingRendering();
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            c0142p.e();
        }
    }

    @Override // android.view.View
    public void setBackgroundResource(int i2) {
        super.setBackgroundResource(i2);
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            c0142p.f(i2);
        }
    }

    @Override // android.widget.ImageView
    public void setImageBitmap(Bitmap bitmap) {
        super.setImageBitmap(bitmap);
        d dVar = this.b;
        if (dVar != null) {
            dVar.b();
        }
    }

    @Override // android.widget.ImageView
    public void setImageDrawable(Drawable drawable) {
        d dVar = this.b;
        if (dVar != null && drawable != null && !this.f2824c) {
            dVar.f12a = drawable.getLevel();
        }
        super.setImageDrawable(drawable);
        if (dVar != null) {
            dVar.b();
            if (this.f2824c) {
                return;
            }
            ImageView imageView = (ImageView) dVar.b;
            if (imageView.getDrawable() != null) {
                imageView.getDrawable().setLevel(dVar.f12a);
            }
        }
    }

    @Override // android.widget.ImageView
    public void setImageLevel(int i2) {
        super.setImageLevel(i2);
        this.f2824c = true;
    }

    @Override // android.widget.ImageView
    public void setImageResource(int i2) {
        d dVar = this.b;
        if (dVar != null) {
            ImageView imageView = (ImageView) dVar.b;
            if (i2 != 0) {
                Drawable drawableS = e.s(imageView.getContext(), i2);
                if (drawableS != null) {
                    AbstractC0137m0.a(drawableS);
                }
                imageView.setImageDrawable(drawableS);
            } else {
                imageView.setImageDrawable(null);
            }
            dVar.b();
        }
    }

    @Override // android.widget.ImageView
    public void setImageURI(Uri uri) {
        super.setImageURI(uri);
        d dVar = this.b;
        if (dVar != null) {
            dVar.b();
        }
    }

    public void setSupportBackgroundTintList(ColorStateList colorStateList) {
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            c0142p.h(colorStateList);
        }
    }

    public void setSupportBackgroundTintMode(PorterDuff.Mode mode) {
        C0142p c0142p = this.f2823a;
        if (c0142p != null) {
            c0142p.i(mode);
        }
    }

    public void setSupportImageTintList(ColorStateList colorStateList) {
        d dVar = this.b;
        if (dVar != null) {
            if (((T0) dVar.f13c) == null) {
                dVar.f13c = new T0();
            }
            T0 t1 = (T0) dVar.f13c;
            t1.f2669a = colorStateList;
            t1.f2671d = true;
            dVar.b();
        }
    }

    public void setSupportImageTintMode(PorterDuff.Mode mode) {
        d dVar = this.b;
        if (dVar != null) {
            if (((T0) dVar.f13c) == null) {
                dVar.f13c = new T0();
            }
            T0 t1 = (T0) dVar.f13c;
            t1.b = mode;
            t1.f2670c = true;
            dVar.b();
        }
    }
}
