package p013j;

import N.l;
import a0.e;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.text.InputFilter;
import android.util.AttributeSet;
import android.widget.CheckBox;

/* JADX INFO: loaded from: classes.dex */
public class r extends CheckBox implements l {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final e f2773a;
    public final C0142p b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Y f2774c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public C0157x f2775d;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public r(Context context, AttributeSet attributeSet, int i2) {
        super(context, attributeSet, i2);
        S0.a(context);
        R0.a(this, getContext());
        e eVar = new e(this);
        this.f2773a = eVar;
        eVar.d(attributeSet, i2);
        C0142p c0142p = new C0142p(this);
        this.b = c0142p;
        c0142p.d(attributeSet, i2);
        Y y2 = new Y(this);
        this.f2774c = y2;
        y2.f(attributeSet, i2);
        getEmojiTextViewHelper().a(attributeSet, i2);
    }

    private C0157x getEmojiTextViewHelper() {
        if (this.f2775d == null) {
            this.f2775d = new C0157x(this);
        }
        return this.f2775d;
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public void drawableStateChanged() {
        super.drawableStateChanged();
        C0142p c0142p = this.b;
        if (c0142p != null) {
            c0142p.a();
        }
        Y y2 = this.f2774c;
        if (y2 != null) {
            y2.b();
        }
    }

    public ColorStateList getSupportBackgroundTintList() {
        C0142p c0142p = this.b;
        if (c0142p != null) {
            return c0142p.b();
        }
        return null;
    }

    public PorterDuff.Mode getSupportBackgroundTintMode() {
        C0142p c0142p = this.b;
        if (c0142p != null) {
            return c0142p.c();
        }
        return null;
    }

    @Override // N.l
    public ColorStateList getSupportButtonTintList() {
        e eVar = this.f2773a;
        if (eVar != null) {
            return (ColorStateList) eVar.f886e;
        }
        return null;
    }

    public PorterDuff.Mode getSupportButtonTintMode() {
        e eVar = this.f2773a;
        if (eVar != null) {
            return (PorterDuff.Mode) eVar.f;
        }
        return null;
    }

    public ColorStateList getSupportCompoundDrawablesTintList() {
        return this.f2774c.d();
    }

    public PorterDuff.Mode getSupportCompoundDrawablesTintMode() {
        return this.f2774c.e();
    }

    @Override // android.widget.TextView
    public void setAllCaps(boolean z2) {
        super.setAllCaps(z2);
        getEmojiTextViewHelper().b(z2);
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
        C0142p c0142p = this.b;
        if (c0142p != null) {
            c0142p.e();
        }
    }

    @Override // android.view.View
    public void setBackgroundResource(int i2) {
        super.setBackgroundResource(i2);
        C0142p c0142p = this.b;
        if (c0142p != null) {
            c0142p.f(i2);
        }
    }

    @Override // android.widget.CompoundButton
    public void setButtonDrawable(Drawable drawable) {
        super.setButtonDrawable(drawable);
        e eVar = this.f2773a;
        if (eVar != null) {
            if (eVar.f884c) {
                eVar.f884c = false;
            } else {
                eVar.f884c = true;
                eVar.a();
            }
        }
    }

    @Override // android.widget.TextView
    public void setCompoundDrawables(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        super.setCompoundDrawables(drawable, drawable2, drawable3, drawable4);
        Y y2 = this.f2774c;
        if (y2 != null) {
            y2.b();
        }
    }

    @Override // android.widget.TextView
    public void setCompoundDrawablesRelative(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        super.setCompoundDrawablesRelative(drawable, drawable2, drawable3, drawable4);
        Y y2 = this.f2774c;
        if (y2 != null) {
            y2.b();
        }
    }

    public void setEmojiCompatEnabled(boolean z2) {
        getEmojiTextViewHelper().c(z2);
    }

    @Override // android.widget.TextView
    public void setFilters(InputFilter[] inputFilterArr) {
        super.setFilters(((P.e) getEmojiTextViewHelper().b.b).u(inputFilterArr));
    }

    public void setSupportBackgroundTintList(ColorStateList colorStateList) {
        C0142p c0142p = this.b;
        if (c0142p != null) {
            c0142p.h(colorStateList);
        }
    }

    public void setSupportBackgroundTintMode(PorterDuff.Mode mode) {
        C0142p c0142p = this.b;
        if (c0142p != null) {
            c0142p.i(mode);
        }
    }

    @Override // N.l
    public void setSupportButtonTintList(ColorStateList colorStateList) {
        e eVar = this.f2773a;
        if (eVar != null) {
            eVar.f886e = colorStateList;
            eVar.f883a = true;
            eVar.a();
        }
    }

    @Override // N.l
    public void setSupportButtonTintMode(PorterDuff.Mode mode) {
        e eVar = this.f2773a;
        if (eVar != null) {
            eVar.f = mode;
            eVar.b = true;
            eVar.a();
        }
    }

    public void setSupportCompoundDrawablesTintList(ColorStateList colorStateList) {
        Y y2 = this.f2774c;
        y2.l(colorStateList);
        y2.b();
    }

    public void setSupportCompoundDrawablesTintMode(PorterDuff.Mode mode) {
        Y y2 = this.f2774c;
        y2.m(mode);
        y2.b();
    }

    @Override // android.widget.CompoundButton
    public void setButtonDrawable(int i2) {
        setButtonDrawable(P.e.s(getContext(), i2));
    }
}
