package p013j;

import K.B;
import K.C0018j;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.view.View;
import java.util.WeakHashMap;
import p004d.a;

/* JADX INFO: renamed from: j.p, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0142p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final View f2766a;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public T0 f2768d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public T0 f2769e;
    public T0 f;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f2767c = -1;
    public final C0151u b = C0151u.a();

    public C0142p(View view) {
        this.f2766a = view;
    }

    public final void a() {
        View view = this.f2766a;
        Drawable background = view.getBackground();
        if (background != null) {
            if (this.f2768d != null) {
                if (this.f == null) {
                    this.f = new T0();
                }
                T0 t1 = this.f;
                t1.f2669a = null;
                t1.f2671d = false;
                t1.b = null;
                t1.f2670c = false;
                WeakHashMap weakHashMap = J.f401a;
                ColorStateList colorStateListC = B.c(view);
                if (colorStateListC != null) {
                    t1.f2671d = true;
                    t1.f2669a = colorStateListC;
                }
                PorterDuff.Mode modeD = B.d(view);
                if (modeD != null) {
                    t1.f2670c = true;
                    t1.b = modeD;
                }
                if (t1.f2671d || t1.f2670c) {
                    C0151u.e(background, t1, view.getDrawableState());
                    return;
                }
            }
            T0 t2 = this.f2769e;
            if (t2 != null) {
                C0151u.e(background, t2, view.getDrawableState());
                return;
            }
            T0 t3 = this.f2768d;
            if (t3 != null) {
                C0151u.e(background, t3, view.getDrawableState());
            }
        }
    }

    public final ColorStateList b() {
        T0 t1 = this.f2769e;
        if (t1 != null) {
            return t1.f2669a;
        }
        return null;
    }

    public final PorterDuff.Mode c() {
        T0 t1 = this.f2769e;
        if (t1 != null) {
            return t1.b;
        }
        return null;
    }

    public final void d(AttributeSet attributeSet, int i2) {
        ColorStateList colorStateListF;
        View view = this.f2766a;
        Context context = view.getContext();
        int[] iArr = a.f1998y;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, i2);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        View view2 = this.f2766a;
        J.k(view2, view2.getContext(), iArr, attributeSet, (TypedArray) c0018jQ.f460c, i2);
        try {
            if (typedArray.hasValue(0)) {
                this.f2767c = typedArray.getResourceId(0, -1);
                C0151u c0151u = this.b;
                Context context2 = view.getContext();
                int i3 = this.f2767c;
                synchronized (c0151u) {
                    colorStateListF = c0151u.f2794a.f(context2, i3);
                }
                if (colorStateListF != null) {
                    g(colorStateListF);
                }
            }
            if (typedArray.hasValue(1)) {
                B.i(view, c0018jQ.g(1));
            }
            if (typedArray.hasValue(2)) {
                B.j(view, AbstractC0137m0.b(typedArray.getInt(2, -1), null));
            }
            c0018jQ.s();
        } catch (Throwable th) {
            c0018jQ.s();
            throw th;
        }
    }

    public final void e() {
        this.f2767c = -1;
        g(null);
        a();
    }

    public final void f(int i2) {
        ColorStateList colorStateListF;
        this.f2767c = i2;
        C0151u c0151u = this.b;
        if (c0151u != null) {
            Context context = this.f2766a.getContext();
            synchronized (c0151u) {
                colorStateListF = c0151u.f2794a.f(context, i2);
            }
        } else {
            colorStateListF = null;
        }
        g(colorStateListF);
        a();
    }

    public final void g(ColorStateList colorStateList) {
        if (colorStateList != null) {
            if (this.f2768d == null) {
                this.f2768d = new T0();
            }
            T0 t1 = this.f2768d;
            t1.f2669a = colorStateList;
            t1.f2671d = true;
        } else {
            this.f2768d = null;
        }
        a();
    }

    public final void h(ColorStateList colorStateList) {
        if (this.f2769e == null) {
            this.f2769e = new T0();
        }
        T0 t1 = this.f2769e;
        t1.f2669a = colorStateList;
        t1.f2671d = true;
        a();
    }

    public final void i(PorterDuff.Mode mode) {
        if (this.f2769e == null) {
            this.f2769e = new T0();
        }
        T0 t1 = this.f2769e;
        t1.b = mode;
        t1.f2670c = true;
        a();
    }
}
