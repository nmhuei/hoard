package C0;

import B.o;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Typeface;
import android.text.TextPaint;
import android.util.Log;
import android.util.TypedValue;

/* JADX INFO: loaded from: classes.dex */
public final class d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ColorStateList f67a;
    public final String b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f68c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f69d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f70e;
    public final float f;
    public final float g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final boolean f71h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final float f72i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final ColorStateList f73j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public float f74k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final int f75l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f76m = false;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public Typeface f77n;

    public d(Context context, int i2) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(i2, p016k0.a.f2834A);
        this.f74k = typedArrayObtainStyledAttributes.getDimension(0, 0.0f);
        this.f73j = A.a.F(context, typedArrayObtainStyledAttributes, 3);
        A.a.F(context, typedArrayObtainStyledAttributes, 4);
        A.a.F(context, typedArrayObtainStyledAttributes, 5);
        this.f68c = typedArrayObtainStyledAttributes.getInt(2, 0);
        this.f69d = typedArrayObtainStyledAttributes.getInt(1, 1);
        int i3 = typedArrayObtainStyledAttributes.hasValue(12) ? 12 : 10;
        this.f75l = typedArrayObtainStyledAttributes.getResourceId(i3, 0);
        this.b = typedArrayObtainStyledAttributes.getString(i3);
        typedArrayObtainStyledAttributes.getBoolean(14, false);
        this.f67a = A.a.F(context, typedArrayObtainStyledAttributes, 6);
        this.f70e = typedArrayObtainStyledAttributes.getFloat(7, 0.0f);
        this.f = typedArrayObtainStyledAttributes.getFloat(8, 0.0f);
        this.g = typedArrayObtainStyledAttributes.getFloat(9, 0.0f);
        typedArrayObtainStyledAttributes.recycle();
        TypedArray typedArrayObtainStyledAttributes2 = context.obtainStyledAttributes(i2, p016k0.a.f2853s);
        this.f71h = typedArrayObtainStyledAttributes2.hasValue(0);
        this.f72i = typedArrayObtainStyledAttributes2.getFloat(0, 0.0f);
        typedArrayObtainStyledAttributes2.recycle();
    }

    public final void a() {
        String str;
        Typeface typeface = this.f77n;
        int i2 = this.f68c;
        if (typeface == null && (str = this.b) != null) {
            this.f77n = Typeface.create(str, i2);
        }
        if (this.f77n == null) {
            int i3 = this.f69d;
            if (i3 == 1) {
                this.f77n = Typeface.SANS_SERIF;
            } else if (i3 == 2) {
                this.f77n = Typeface.SERIF;
            } else if (i3 != 3) {
                this.f77n = Typeface.DEFAULT;
            } else {
                this.f77n = Typeface.MONOSPACE;
            }
            this.f77n = Typeface.create(this.f77n, i2);
        }
    }

    public final Typeface b(Context context) {
        if (this.f76m) {
            return this.f77n;
        }
        if (!context.isRestricted()) {
            try {
                Typeface typefaceA = o.a(context, this.f75l);
                this.f77n = typefaceA;
                if (typefaceA != null) {
                    this.f77n = Typeface.create(typefaceA, this.f68c);
                }
            } catch (Resources.NotFoundException | UnsupportedOperationException unused) {
            } catch (Exception e2) {
                Log.d("TextAppearance", "Error loading font " + this.b, e2);
            }
        }
        a();
        this.f76m = true;
        return this.f77n;
    }

    public final void c(Context context, A.a aVar) {
        if (d(context)) {
            b(context);
        } else {
            a();
        }
        int i2 = this.f75l;
        if (i2 == 0) {
            this.f76m = true;
        }
        if (this.f76m) {
            aVar.g0(this.f77n, true);
            return;
        }
        try {
            b bVar = new b(this, aVar);
            ThreadLocal threadLocal = o.f32a;
            if (context.isRestricted()) {
                bVar.a(-4);
            } else {
                o.b(context, i2, new TypedValue(), 0, bVar, false, false);
            }
        } catch (Resources.NotFoundException unused) {
            this.f76m = true;
            aVar.f0(1);
        } catch (Exception e2) {
            Log.d("TextAppearance", "Error loading font " + this.b, e2);
            this.f76m = true;
            aVar.f0(-3);
        }
    }

    public final boolean d(Context context) {
        Typeface typefaceB = null;
        int i2 = this.f75l;
        if (i2 != 0) {
            ThreadLocal threadLocal = o.f32a;
            if (!context.isRestricted()) {
                typefaceB = o.b(context, i2, new TypedValue(), 0, null, false, true);
            }
        }
        return typefaceB != null;
    }

    public final void e(Context context, TextPaint textPaint, A.a aVar) {
        f(context, textPaint, aVar);
        ColorStateList colorStateList = this.f73j;
        textPaint.setColor(colorStateList != null ? colorStateList.getColorForState(textPaint.drawableState, colorStateList.getDefaultColor()) : -16777216);
        ColorStateList colorStateList2 = this.f67a;
        textPaint.setShadowLayer(this.g, this.f70e, this.f, colorStateList2 != null ? colorStateList2.getColorForState(textPaint.drawableState, colorStateList2.getDefaultColor()) : 0);
    }

    public final void f(Context context, TextPaint textPaint, A.a aVar) {
        if (d(context)) {
            g(context, textPaint, b(context));
            return;
        }
        a();
        g(context, textPaint, this.f77n);
        c(context, new c(this, context, textPaint, aVar));
    }

    public final void g(Context context, TextPaint textPaint, Typeface typeface) {
        Typeface typefaceC0 = A.a.c0(context.getResources().getConfiguration(), typeface);
        if (typefaceC0 != null) {
            typeface = typefaceC0;
        }
        textPaint.setTypeface(typeface);
        int i2 = (~typeface.getStyle()) & this.f68c;
        textPaint.setFakeBoldText((i2 & 1) != 0);
        textPaint.setTextSkewX((i2 & 2) != 0 ? -0.25f : 0.0f);
        textPaint.setTextSize(this.f74k);
        if (this.f71h) {
            textPaint.setLetterSpacing(this.f72i);
        }
    }
}
