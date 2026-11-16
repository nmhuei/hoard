package p044z0;

import C0.a;
import I.g;
import K.J;
import android.animation.TimeInterpolator;
import android.content.res.ColorStateList;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.Color;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.os.Build;
import android.text.Layout;
import android.text.StaticLayout;
import android.text.TextPaint;
import android.text.TextUtils;
import android.view.Gravity;
import android.view.animation.LinearInterpolator;
import com.google.android.material.textfield.TextInputLayout;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class b {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public CharSequence f3504A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public CharSequence f3505B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public boolean f3506C;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public Bitmap f3508E;
    public float F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public float f3509G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public float f3510H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public float f3511I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public float f3512J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public int f3513K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public int[] f3514L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public boolean f3515M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public final TextPaint f3516N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public final TextPaint f3517O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public LinearInterpolator f3518P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public LinearInterpolator f3519Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public float f3520R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public float f3521S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public float f3522T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public ColorStateList f3523U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public float f3524V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public float f3525W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public float f3526X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public StaticLayout f3527Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public float f3528Z;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextInputLayout f3529a;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public float f3530a0;
    public float b;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public float f3531b0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Rect f3532c;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public CharSequence f3533c0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Rect f3534d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final RectF f3536e;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public ColorStateList f3541j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ColorStateList f3542k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public float f3543l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public float f3544m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public float f3545n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public float f3546o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public float f3547p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public float f3548q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public Typeface f3549r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public Typeface f3550s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public Typeface f3551t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public Typeface f3552u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public Typeface f3553v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public Typeface f3554w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public Typeface f3555x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public a f3556y;
    public int f = 16;
    public int g = 16;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f3539h = 15.0f;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f3540i = 15.0f;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final TextUtils.TruncateAt f3557z = TextUtils.TruncateAt.END;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public final boolean f3507D = true;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public final int f3535d0 = 1;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public final float f3537e0 = 1.0f;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public final int f3538f0 = 1;

    public b(TextInputLayout textInputLayout) {
        this.f3529a = textInputLayout;
        TextPaint textPaint = new TextPaint(129);
        this.f3516N = textPaint;
        this.f3517O = new TextPaint(textPaint);
        this.f3534d = new Rect();
        this.f3532c = new Rect();
        this.f3536e = new RectF();
        g(textInputLayout.getContext().getResources().getConfiguration());
    }

    public static int a(int i2, int i3, float f) {
        float f2 = 1.0f - f;
        return Color.argb(Math.round((Color.alpha(i3) * f) + (Color.alpha(i2) * f2)), Math.round((Color.red(i3) * f) + (Color.red(i2) * f2)), Math.round((Color.green(i3) * f) + (Color.green(i2) * f2)), Math.round((Color.blue(i3) * f) + (Color.blue(i2) * f2)));
    }

    public static float f(float f, float f2, float f3, TimeInterpolator timeInterpolator) {
        if (timeInterpolator != null) {
            f3 = timeInterpolator.getInterpolation(f3);
        }
        return p018l0.a.a(f, f2, f3);
    }

    public final boolean b(CharSequence charSequence) {
        WeakHashMap weakHashMap = J.f401a;
        boolean z2 = this.f3529a.getLayoutDirection() == 1;
        if (this.f3507D) {
            return (z2 ? g.f278d : g.f277c).b(charSequence, charSequence.length());
        }
        return z2;
    }

    public final void c(float f, boolean z2) {
        float f2;
        float f3;
        Typeface typeface;
        boolean z3;
        Layout.Alignment alignment;
        if (this.f3504A == null) {
            return;
        }
        float fWidth = this.f3534d.width();
        float fWidth2 = this.f3532c.width();
        if (Math.abs(f - 1.0f) < 1.0E-5f) {
            f2 = this.f3540i;
            f3 = this.f3524V;
            this.F = 1.0f;
            typeface = this.f3549r;
        } else {
            float f4 = this.f3539h;
            float f5 = this.f3525W;
            Typeface typeface2 = this.f3552u;
            if (Math.abs(f - 0.0f) < 1.0E-5f) {
                this.F = 1.0f;
            } else {
                this.F = f(this.f3539h, this.f3540i, f, this.f3519Q) / this.f3539h;
            }
            float f6 = this.f3540i / this.f3539h;
            fWidth = (z2 || fWidth2 * f6 <= fWidth) ? fWidth2 : Math.min(fWidth / f6, fWidth2);
            f2 = f4;
            f3 = f5;
            typeface = typeface2;
        }
        TextPaint textPaint = this.f3516N;
        if (fWidth > 0.0f) {
            boolean z4 = this.f3509G != f2;
            boolean z5 = this.f3526X != f3;
            boolean z6 = this.f3555x != typeface;
            StaticLayout staticLayout = this.f3527Y;
            boolean z7 = z4 || z5 || (staticLayout != null && (fWidth > ((float) staticLayout.getWidth()) ? 1 : (fWidth == ((float) staticLayout.getWidth()) ? 0 : -1)) != 0) || z6 || this.f3515M;
            this.f3509G = f2;
            this.f3526X = f3;
            this.f3555x = typeface;
            this.f3515M = false;
            textPaint.setLinearText(this.F != 1.0f);
            z3 = z7;
        } else {
            z3 = false;
        }
        if (this.f3505B == null || z3) {
            textPaint.setTextSize(this.f3509G);
            textPaint.setTypeface(this.f3555x);
            textPaint.setLetterSpacing(this.f3526X);
            boolean zB = b(this.f3504A);
            this.f3506C = zB;
            int i2 = this.f3535d0;
            if (i2 <= 1 || zB) {
                i2 = 1;
            }
            if (i2 == 1) {
                alignment = Layout.Alignment.ALIGN_NORMAL;
            } else {
                int absoluteGravity = Gravity.getAbsoluteGravity(this.f, zB ? 1 : 0) & 7;
                if (absoluteGravity == 1) {
                    alignment = Layout.Alignment.ALIGN_CENTER;
                } else if (absoluteGravity != 5) {
                    alignment = this.f3506C ? Layout.Alignment.ALIGN_OPPOSITE : Layout.Alignment.ALIGN_NORMAL;
                } else {
                    alignment = this.f3506C ? Layout.Alignment.ALIGN_NORMAL : Layout.Alignment.ALIGN_OPPOSITE;
                }
            }
            g gVar = new g(this.f3504A, textPaint, (int) fWidth);
            gVar.f3572k = this.f3557z;
            gVar.f3571j = zB;
            gVar.f3568e = alignment;
            gVar.f3570i = false;
            gVar.f = i2;
            gVar.g = this.f3537e0;
            gVar.f3569h = this.f3538f0;
            StaticLayout staticLayoutA = gVar.a();
            staticLayoutA.getClass();
            this.f3527Y = staticLayoutA;
            this.f3505B = staticLayoutA.getText();
        }
    }

    public final float d() {
        TextPaint textPaint = this.f3517O;
        textPaint.setTextSize(this.f3540i);
        textPaint.setTypeface(this.f3549r);
        textPaint.setLetterSpacing(this.f3524V);
        return -textPaint.ascent();
    }

    public final int e(ColorStateList colorStateList) {
        if (colorStateList == null) {
            return 0;
        }
        int[] iArr = this.f3514L;
        return iArr != null ? colorStateList.getColorForState(iArr, 0) : colorStateList.getDefaultColor();
    }

    public final void g(Configuration configuration) {
        if (Build.VERSION.SDK_INT >= 31) {
            Typeface typeface = this.f3551t;
            if (typeface != null) {
                this.f3550s = A.a.c0(configuration, typeface);
            }
            Typeface typeface2 = this.f3554w;
            if (typeface2 != null) {
                this.f3553v = A.a.c0(configuration, typeface2);
            }
            Typeface typeface3 = this.f3550s;
            if (typeface3 == null) {
                typeface3 = this.f3551t;
            }
            this.f3549r = typeface3;
            Typeface typeface4 = this.f3553v;
            if (typeface4 == null) {
                typeface4 = this.f3554w;
            }
            this.f3552u = typeface4;
            h(true);
        }
    }

    public final void h(boolean z2) {
        float fMeasureText;
        StaticLayout staticLayout;
        TextInputLayout textInputLayout = this.f3529a;
        if ((textInputLayout.getHeight() <= 0 || textInputLayout.getWidth() <= 0) && !z2) {
            return;
        }
        c(1.0f, z2);
        CharSequence charSequence = this.f3505B;
        TextPaint textPaint = this.f3516N;
        if (charSequence != null && (staticLayout = this.f3527Y) != null) {
            this.f3533c0 = TextUtils.ellipsize(charSequence, textPaint, staticLayout.getWidth(), this.f3557z);
        }
        CharSequence charSequence2 = this.f3533c0;
        if (charSequence2 != null) {
            this.f3528Z = textPaint.measureText(charSequence2, 0, charSequence2.length());
        } else {
            this.f3528Z = 0.0f;
        }
        int absoluteGravity = Gravity.getAbsoluteGravity(this.g, this.f3506C ? 1 : 0);
        int i2 = absoluteGravity & 112;
        Rect rect = this.f3534d;
        if (i2 == 48) {
            this.f3544m = rect.top;
        } else if (i2 != 80) {
            this.f3544m = rect.centerY() - ((textPaint.descent() - textPaint.ascent()) / 2.0f);
        } else {
            this.f3544m = textPaint.ascent() + rect.bottom;
        }
        int i3 = absoluteGravity & 8388615;
        if (i3 == 1) {
            this.f3546o = rect.centerX() - (this.f3528Z / 2.0f);
        } else if (i3 != 5) {
            this.f3546o = rect.left;
        } else {
            this.f3546o = rect.right - this.f3528Z;
        }
        c(0.0f, z2);
        StaticLayout staticLayout2 = this.f3527Y;
        float height = staticLayout2 != null ? staticLayout2.getHeight() : 0.0f;
        StaticLayout staticLayout3 = this.f3527Y;
        if (staticLayout3 == null || this.f3535d0 <= 1) {
            CharSequence charSequence3 = this.f3505B;
            fMeasureText = charSequence3 != null ? textPaint.measureText(charSequence3, 0, charSequence3.length()) : 0.0f;
        } else {
            fMeasureText = staticLayout3.getWidth();
        }
        StaticLayout staticLayout4 = this.f3527Y;
        if (staticLayout4 != null) {
            staticLayout4.getLineCount();
        }
        int absoluteGravity2 = Gravity.getAbsoluteGravity(this.f, this.f3506C ? 1 : 0);
        int i4 = absoluteGravity2 & 112;
        Rect rect2 = this.f3532c;
        if (i4 == 48) {
            this.f3543l = rect2.top;
        } else if (i4 != 80) {
            this.f3543l = rect2.centerY() - (height / 2.0f);
        } else {
            this.f3543l = textPaint.descent() + (rect2.bottom - height);
        }
        int i5 = absoluteGravity2 & 8388615;
        if (i5 == 1) {
            this.f3545n = rect2.centerX() - (fMeasureText / 2.0f);
        } else if (i5 != 5) {
            this.f3545n = rect2.left;
        } else {
            this.f3545n = rect2.right - fMeasureText;
        }
        Bitmap bitmap = this.f3508E;
        if (bitmap != null) {
            bitmap.recycle();
            this.f3508E = null;
        }
        l(this.b);
        float f = this.b;
        float f2 = f(rect2.left, rect.left, f, this.f3518P);
        RectF rectF = this.f3536e;
        rectF.left = f2;
        rectF.top = f(this.f3543l, this.f3544m, f, this.f3518P);
        rectF.right = f(rect2.right, rect.right, f, this.f3518P);
        rectF.bottom = f(rect2.bottom, rect.bottom, f, this.f3518P);
        this.f3547p = f(this.f3545n, this.f3546o, f, this.f3518P);
        this.f3548q = f(this.f3543l, this.f3544m, f, this.f3518P);
        l(f);
        U.a aVar = p018l0.a.b;
        this.f3530a0 = 1.0f - f(0.0f, 1.0f, 1.0f - f, aVar);
        WeakHashMap weakHashMap = J.f401a;
        textInputLayout.postInvalidateOnAnimation();
        this.f3531b0 = f(1.0f, 0.0f, f, aVar);
        textInputLayout.postInvalidateOnAnimation();
        ColorStateList colorStateList = this.f3542k;
        ColorStateList colorStateList2 = this.f3541j;
        if (colorStateList != colorStateList2) {
            textPaint.setColor(a(e(colorStateList2), e(this.f3542k), f));
        } else {
            textPaint.setColor(e(colorStateList));
        }
        float f3 = this.f3524V;
        float f4 = this.f3525W;
        if (f3 != f4) {
            textPaint.setLetterSpacing(f(f4, f3, f, aVar));
        } else {
            textPaint.setLetterSpacing(f3);
        }
        this.f3510H = p018l0.a.a(0.0f, this.f3520R, f);
        this.f3511I = p018l0.a.a(0.0f, this.f3521S, f);
        this.f3512J = p018l0.a.a(0.0f, this.f3522T, f);
        int iA = a(0, e(this.f3523U), f);
        this.f3513K = iA;
        textPaint.setShadowLayer(this.f3510H, this.f3511I, this.f3512J, iA);
        textInputLayout.postInvalidateOnAnimation();
    }

    public final void i(ColorStateList colorStateList) {
        if (this.f3542k == colorStateList && this.f3541j == colorStateList) {
            return;
        }
        this.f3542k = colorStateList;
        this.f3541j = colorStateList;
        h(false);
    }

    public final boolean j(Typeface typeface) {
        a aVar = this.f3556y;
        if (aVar != null) {
            aVar.g = true;
        }
        if (this.f3551t == typeface) {
            return false;
        }
        this.f3551t = typeface;
        Typeface typefaceC0 = A.a.c0(this.f3529a.getContext().getResources().getConfiguration(), typeface);
        this.f3550s = typefaceC0;
        if (typefaceC0 == null) {
            typefaceC0 = this.f3551t;
        }
        this.f3549r = typefaceC0;
        return true;
    }

    public final void k(float f) {
        if (f < 0.0f) {
            f = 0.0f;
        } else if (f > 1.0f) {
            f = 1.0f;
        }
        if (f != this.b) {
            this.b = f;
            Rect rect = this.f3532c;
            float f2 = rect.left;
            Rect rect2 = this.f3534d;
            float f3 = f(f2, rect2.left, f, this.f3518P);
            RectF rectF = this.f3536e;
            rectF.left = f3;
            rectF.top = f(this.f3543l, this.f3544m, f, this.f3518P);
            rectF.right = f(rect.right, rect2.right, f, this.f3518P);
            rectF.bottom = f(rect.bottom, rect2.bottom, f, this.f3518P);
            this.f3547p = f(this.f3545n, this.f3546o, f, this.f3518P);
            this.f3548q = f(this.f3543l, this.f3544m, f, this.f3518P);
            l(f);
            U.a aVar = p018l0.a.b;
            this.f3530a0 = 1.0f - f(0.0f, 1.0f, 1.0f - f, aVar);
            WeakHashMap weakHashMap = J.f401a;
            TextInputLayout textInputLayout = this.f3529a;
            textInputLayout.postInvalidateOnAnimation();
            this.f3531b0 = f(1.0f, 0.0f, f, aVar);
            textInputLayout.postInvalidateOnAnimation();
            ColorStateList colorStateList = this.f3542k;
            ColorStateList colorStateList2 = this.f3541j;
            TextPaint textPaint = this.f3516N;
            if (colorStateList != colorStateList2) {
                textPaint.setColor(a(e(colorStateList2), e(this.f3542k), f));
            } else {
                textPaint.setColor(e(colorStateList));
            }
            float f4 = this.f3524V;
            float f5 = this.f3525W;
            if (f4 != f5) {
                textPaint.setLetterSpacing(f(f5, f4, f, aVar));
            } else {
                textPaint.setLetterSpacing(f4);
            }
            this.f3510H = p018l0.a.a(0.0f, this.f3520R, f);
            this.f3511I = p018l0.a.a(0.0f, this.f3521S, f);
            this.f3512J = p018l0.a.a(0.0f, this.f3522T, f);
            int iA = a(0, e(this.f3523U), f);
            this.f3513K = iA;
            textPaint.setShadowLayer(this.f3510H, this.f3511I, this.f3512J, iA);
            textInputLayout.postInvalidateOnAnimation();
        }
    }

    public final void l(float f) {
        c(f, false);
        WeakHashMap weakHashMap = J.f401a;
        this.f3529a.postInvalidateOnAnimation();
    }

    public final void m(Typeface typeface) {
        boolean z2;
        boolean zJ = j(typeface);
        if (this.f3554w != typeface) {
            this.f3554w = typeface;
            Typeface typefaceC0 = A.a.c0(this.f3529a.getContext().getResources().getConfiguration(), typeface);
            this.f3553v = typefaceC0;
            if (typefaceC0 == null) {
                typefaceC0 = this.f3554w;
            }
            this.f3552u = typefaceC0;
            z2 = true;
        } else {
            z2 = false;
        }
        if (zJ || z2) {
            h(false);
        }
    }
}
