package p035u0;

import C0.d;
import D0.a;
import F0.g;
import F0.j;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Canvas;
import android.graphics.ColorFilter;
import android.graphics.Outline;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PointF;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.RippleDrawable;
import android.graphics.drawable.ShapeDrawable;
import android.graphics.drawable.shapes.OvalShape;
import android.text.SpannableStringBuilder;
import android.text.TextPaint;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.TypedValue;
import com.google.android.material.chip.Chip;
import java.lang.ref.WeakReference;
import java.util.Arrays;
import p018l0.b;
import p044z0.h;
import p044z0.i;

/* JADX INFO: loaded from: classes.dex */
public final class f extends g implements Drawable.Callback, h {

    /* JADX INFO: renamed from: F0, reason: collision with root package name */
    public static final int[] f3240F0 = {R.attr.state_enabled};

    /* JADX INFO: renamed from: G0, reason: collision with root package name */
    public static final ShapeDrawable f3241G0 = new ShapeDrawable(new OvalShape());

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public float f3242A;
    public WeakReference A0;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public ColorStateList f3243B;

    /* JADX INFO: renamed from: B0, reason: collision with root package name */
    public TextUtils.TruncateAt f3244B0;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public float f3245C;

    /* JADX INFO: renamed from: C0, reason: collision with root package name */
    public boolean f3246C0;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public ColorStateList f3247D;

    /* JADX INFO: renamed from: D0, reason: collision with root package name */
    public int f3248D0;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public CharSequence f3249E;

    /* JADX INFO: renamed from: E0, reason: collision with root package name */
    public boolean f3250E0;
    public boolean F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public Drawable f3251G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public ColorStateList f3252H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public float f3253I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public boolean f3254J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public boolean f3255K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public Drawable f3256L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public RippleDrawable f3257M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public ColorStateList f3258N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public float f3259O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public SpannableStringBuilder f3260P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public boolean f3261Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public boolean f3262R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public Drawable f3263S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public ColorStateList f3264T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public b f3265U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public b f3266V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public float f3267W;

    /* JADX INFO: renamed from: X, reason: collision with root package name */
    public float f3268X;

    /* JADX INFO: renamed from: Y, reason: collision with root package name */
    public float f3269Y;

    /* JADX INFO: renamed from: Z, reason: collision with root package name */
    public float f3270Z;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public float f3271a0;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public float f3272b0;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public float f3273c0;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public float f3274d0;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public final Context f3275e0;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public final Paint f3276f0;
    public final Paint.FontMetrics g0;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public final RectF f3277h0;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public final PointF f3278i0;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public final Path f3279j0;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public final i f3280k0;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public int f3281l0;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public int f3282m0;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public int f3283n0;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public int f3284o0;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public int f3285p0;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public int f3286q0;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public boolean f3287r0;

    /* JADX INFO: renamed from: s0, reason: collision with root package name */
    public int f3288s0;

    /* JADX INFO: renamed from: t0, reason: collision with root package name */
    public int f3289t0;

    /* JADX INFO: renamed from: u0, reason: collision with root package name */
    public ColorFilter f3290u0;
    public PorterDuffColorFilter v0;

    /* JADX INFO: renamed from: w0, reason: collision with root package name */
    public ColorStateList f3291w0;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public ColorStateList f3292x;

    /* JADX INFO: renamed from: x0, reason: collision with root package name */
    public PorterDuff.Mode f3293x0;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public ColorStateList f3294y;

    /* JADX INFO: renamed from: y0, reason: collision with root package name */
    public int[] f3295y0;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public float f3296z;

    /* JADX INFO: renamed from: z0, reason: collision with root package name */
    public ColorStateList f3297z0;

    public f(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action);
        this.f3242A = -1.0f;
        this.f3276f0 = new Paint(1);
        this.g0 = new Paint.FontMetrics();
        this.f3277h0 = new RectF();
        this.f3278i0 = new PointF();
        this.f3279j0 = new Path();
        this.f3289t0 = 255;
        this.f3293x0 = PorterDuff.Mode.SRC_IN;
        this.A0 = new WeakReference(null);
        i(context);
        this.f3275e0 = context;
        i iVar = new i(this);
        this.f3280k0 = iVar;
        this.f3249E = "";
        iVar.f3573a.density = context.getResources().getDisplayMetrics().density;
        int[] iArr = f3240F0;
        setState(iArr);
        if (!Arrays.equals(this.f3295y0, iArr)) {
            this.f3295y0 = iArr;
            if (X()) {
                z(getState(), iArr);
            }
        }
        this.f3246C0 = true;
        int[] iArr2 = a.f78a;
        f3241G0.setTint(-1);
    }

    public static void Y(Drawable drawable) {
        if (drawable != null) {
            drawable.setCallback(null);
        }
    }

    public static boolean w(ColorStateList colorStateList) {
        return colorStateList != null && colorStateList.isStateful();
    }

    public static boolean x(Drawable drawable) {
        return drawable != null && drawable.isStateful();
    }

    public final void A(boolean z2) {
        if (this.f3261Q != z2) {
            this.f3261Q = z2;
            float fT = t();
            if (!z2 && this.f3287r0) {
                this.f3287r0 = false;
            }
            float fT2 = t();
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void B(Drawable drawable) {
        if (this.f3263S != drawable) {
            float fT = t();
            this.f3263S = drawable;
            float fT2 = t();
            Y(this.f3263S);
            r(this.f3263S);
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void C(ColorStateList colorStateList) {
        Drawable drawable;
        if (this.f3264T != colorStateList) {
            this.f3264T = colorStateList;
            if (this.f3262R && (drawable = this.f3263S) != null && this.f3261Q) {
                drawable.setTintList(colorStateList);
            }
            onStateChange(getState());
        }
    }

    public final void D(boolean z2) {
        if (this.f3262R != z2) {
            boolean zV = V();
            this.f3262R = z2;
            boolean zV2 = V();
            if (zV != zV2) {
                if (zV2) {
                    r(this.f3263S);
                } else {
                    Y(this.f3263S);
                }
                invalidateSelf();
                y();
            }
        }
    }

    public final void E(float f) {
        if (this.f3242A != f) {
            this.f3242A = f;
            j jVarE = this.f105a.f91a.e();
            jVarE.f128e = new F0.a(f);
            jVarE.f = new F0.a(f);
            jVarE.g = new F0.a(f);
            jVarE.f129h = new F0.a(f);
            setShapeAppearanceModel(jVarE.a());
        }
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r0v1 */
    /* JADX WARN: Type inference failed for: r0v2, types: [android.graphics.drawable.Drawable] */
    /* JADX WARN: Type inference failed for: r0v6 */
    /* JADX WARN: Type inference failed for: r0v7 */
    public final void F(Drawable drawable) {
        ?? r1;
        Object obj = this.f3251G;
        if (obj == null) {
            r1 = 0;
        } else if (obj instanceof D.b) {
            r1 = obj;
            r1 = 0;
        }
        if (r1 != drawable) {
            float fT = t();
            this.f3251G = drawable != null ? drawable.mutate() : null;
            float fT2 = t();
            Y(r1);
            if (W()) {
                r(this.f3251G);
            }
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void G(float f) {
        if (this.f3253I != f) {
            float fT = t();
            this.f3253I = f;
            float fT2 = t();
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void H(ColorStateList colorStateList) {
        this.f3254J = true;
        if (this.f3252H != colorStateList) {
            this.f3252H = colorStateList;
            if (W()) {
                this.f3251G.setTintList(colorStateList);
            }
            onStateChange(getState());
        }
    }

    public final void I(boolean z2) {
        if (this.F != z2) {
            boolean zW = W();
            this.F = z2;
            boolean zW2 = W();
            if (zW != zW2) {
                if (zW2) {
                    r(this.f3251G);
                } else {
                    Y(this.f3251G);
                }
                invalidateSelf();
                y();
            }
        }
    }

    public final void J(ColorStateList colorStateList) {
        if (this.f3243B != colorStateList) {
            this.f3243B = colorStateList;
            if (this.f3250E0) {
                F0.f fVar = this.f105a;
                if (fVar.f93d != colorStateList) {
                    fVar.f93d = colorStateList;
                    onStateChange(getState());
                }
            }
            onStateChange(getState());
        }
    }

    public final void K(float f) {
        if (this.f3245C != f) {
            this.f3245C = f;
            this.f3276f0.setStrokeWidth(f);
            if (this.f3250E0) {
                this.f105a.f97j = f;
                invalidateSelf();
            }
            invalidateSelf();
        }
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r1v1 */
    /* JADX WARN: Type inference failed for: r1v2, types: [android.graphics.drawable.Drawable] */
    /* JADX WARN: Type inference failed for: r1v4 */
    public final void L(Drawable drawable) {
        ?? r1;
        Object obj = this.f3256L;
        if (obj == null) {
            r1 = 0;
        } else if (obj instanceof D.b) {
            r1 = obj;
            r1 = 0;
        }
        if (r1 != drawable) {
            float fU = u();
            this.f3256L = drawable != null ? drawable.mutate() : null;
            int[] iArr = a.f78a;
            this.f3257M = new RippleDrawable(a.a(this.f3247D), this.f3256L, f3241G0);
            float fU2 = u();
            Y(r1);
            if (X()) {
                r(this.f3256L);
            }
            invalidateSelf();
            if (fU != fU2) {
                y();
            }
        }
    }

    public final void M(float f) {
        if (this.f3273c0 != f) {
            this.f3273c0 = f;
            invalidateSelf();
            if (X()) {
                y();
            }
        }
    }

    public final void N(float f) {
        if (this.f3259O != f) {
            this.f3259O = f;
            invalidateSelf();
            if (X()) {
                y();
            }
        }
    }

    public final void O(float f) {
        if (this.f3272b0 != f) {
            this.f3272b0 = f;
            invalidateSelf();
            if (X()) {
                y();
            }
        }
    }

    public final void P(ColorStateList colorStateList) {
        if (this.f3258N != colorStateList) {
            this.f3258N = colorStateList;
            if (X()) {
                this.f3256L.setTintList(colorStateList);
            }
            onStateChange(getState());
        }
    }

    public final void Q(boolean z2) {
        if (this.f3255K != z2) {
            boolean zX = X();
            this.f3255K = z2;
            boolean zX2 = X();
            if (zX != zX2) {
                if (zX2) {
                    r(this.f3256L);
                } else {
                    Y(this.f3256L);
                }
                invalidateSelf();
                y();
            }
        }
    }

    public final void R(float f) {
        if (this.f3269Y != f) {
            float fT = t();
            this.f3269Y = f;
            float fT2 = t();
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void S(float f) {
        if (this.f3268X != f) {
            float fT = t();
            this.f3268X = f;
            float fT2 = t();
            invalidateSelf();
            if (fT != fT2) {
                y();
            }
        }
    }

    public final void T(ColorStateList colorStateList) {
        if (this.f3247D != colorStateList) {
            this.f3247D = colorStateList;
            this.f3297z0 = null;
            onStateChange(getState());
        }
    }

    public final void U(d dVar) {
        i iVar = this.f3280k0;
        if (iVar.f != dVar) {
            iVar.f = dVar;
            if (dVar != null) {
                TextPaint textPaint = iVar.f3573a;
                Context context = this.f3275e0;
                b bVar = iVar.b;
                dVar.f(context, textPaint, bVar);
                h hVar = (h) iVar.f3576e.get();
                if (hVar != null) {
                    textPaint.drawableState = hVar.getState();
                }
                dVar.e(context, textPaint, bVar);
                iVar.f3575d = true;
            }
            h hVar2 = (h) iVar.f3576e.get();
            if (hVar2 != null) {
                f fVar = (f) hVar2;
                fVar.y();
                fVar.invalidateSelf();
                fVar.onStateChange(hVar2.getState());
            }
        }
    }

    public final boolean V() {
        return this.f3262R && this.f3263S != null && this.f3287r0;
    }

    public final boolean W() {
        return this.F && this.f3251G != null;
    }

    public final boolean X() {
        return this.f3255K && this.f3256L != null;
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void draw(Canvas canvas) {
        int i2;
        RectF rectF;
        int i3;
        int i4;
        int i5;
        RectF rectF2;
        int iSave;
        Rect bounds = getBounds();
        if (bounds.isEmpty() || (i2 = this.f3289t0) == 0) {
            return;
        }
        int iSaveLayerAlpha = i2 < 255 ? canvas.saveLayerAlpha(bounds.left, bounds.top, bounds.right, bounds.bottom, i2) : 0;
        boolean z2 = this.f3250E0;
        Paint paint = this.f3276f0;
        RectF rectF3 = this.f3277h0;
        if (!z2) {
            paint.setColor(this.f3281l0);
            paint.setStyle(Paint.Style.FILL);
            rectF3.set(bounds);
            canvas.drawRoundRect(rectF3, v(), v(), paint);
        }
        if (!this.f3250E0) {
            paint.setColor(this.f3282m0);
            paint.setStyle(Paint.Style.FILL);
            ColorFilter colorFilter = this.f3290u0;
            if (colorFilter == null) {
                colorFilter = this.v0;
            }
            paint.setColorFilter(colorFilter);
            rectF3.set(bounds);
            canvas.drawRoundRect(rectF3, v(), v(), paint);
        }
        if (this.f3250E0) {
            super.draw(canvas);
        }
        if (this.f3245C > 0.0f && !this.f3250E0) {
            paint.setColor(this.f3284o0);
            paint.setStyle(Paint.Style.STROKE);
            if (!this.f3250E0) {
                ColorFilter colorFilter2 = this.f3290u0;
                if (colorFilter2 == null) {
                    colorFilter2 = this.v0;
                }
                paint.setColorFilter(colorFilter2);
            }
            float f = bounds.left;
            float f2 = this.f3245C / 2.0f;
            rectF3.set(f + f2, bounds.top + f2, bounds.right - f2, bounds.bottom - f2);
            float f3 = this.f3242A - (this.f3245C / 2.0f);
            canvas.drawRoundRect(rectF3, f3, f3, paint);
        }
        paint.setColor(this.f3285p0);
        paint.setStyle(Paint.Style.FILL);
        rectF3.set(bounds);
        if (this.f3250E0) {
            RectF rectF4 = new RectF(bounds);
            Path path = this.f3279j0;
            F0.f fVar = this.f105a;
            this.f119r.a(fVar.f91a, fVar.f96i, rectF4, this.f118q, path);
            d(canvas, paint, path, this.f105a.f91a, f());
        } else {
            canvas.drawRoundRect(rectF3, v(), v(), paint);
        }
        if (W()) {
            s(bounds, rectF3);
            float f4 = rectF3.left;
            float f5 = rectF3.top;
            canvas.translate(f4, f5);
            this.f3251G.setBounds(0, 0, (int) rectF3.width(), (int) rectF3.height());
            this.f3251G.draw(canvas);
            canvas.translate(-f4, -f5);
        }
        if (V()) {
            s(bounds, rectF3);
            float f6 = rectF3.left;
            float f7 = rectF3.top;
            canvas.translate(f6, f7);
            this.f3263S.setBounds(0, 0, (int) rectF3.width(), (int) rectF3.height());
            this.f3263S.draw(canvas);
            canvas.translate(-f6, -f7);
        }
        if (!this.f3246C0 || this.f3249E == null) {
            rectF = rectF3;
            i3 = iSaveLayerAlpha;
            i4 = 0;
            i5 = 255;
        } else {
            PointF pointF = this.f3278i0;
            pointF.set(0.0f, 0.0f);
            Paint.Align align = Paint.Align.LEFT;
            CharSequence charSequence = this.f3249E;
            i iVar = this.f3280k0;
            if (charSequence != null) {
                float fT = t() + this.f3267W + this.f3270Z;
                if (getLayoutDirection() == 0) {
                    pointF.x = bounds.left + fT;
                } else {
                    pointF.x = bounds.right - fT;
                    align = Paint.Align.RIGHT;
                }
                float fCenterY = bounds.centerY();
                TextPaint textPaint = iVar.f3573a;
                Paint.FontMetrics fontMetrics = this.g0;
                textPaint.getFontMetrics(fontMetrics);
                pointF.y = fCenterY - ((fontMetrics.descent + fontMetrics.ascent) / 2.0f);
            }
            rectF3.setEmpty();
            if (this.f3249E != null) {
                float fT2 = t() + this.f3267W + this.f3270Z;
                float fU = u() + this.f3274d0 + this.f3271a0;
                if (getLayoutDirection() == 0) {
                    rectF3.left = bounds.left + fT2;
                    rectF3.right = bounds.right - fU;
                } else {
                    rectF3.left = bounds.left + fU;
                    rectF3.right = bounds.right - fT2;
                }
                rectF3.top = bounds.top;
                rectF3.bottom = bounds.bottom;
            }
            d dVar = iVar.f;
            TextPaint textPaint2 = iVar.f3573a;
            if (dVar != null) {
                textPaint2.drawableState = getState();
                iVar.f.e(this.f3275e0, textPaint2, iVar.b);
            }
            textPaint2.setTextAlign(align);
            boolean z3 = Math.round(iVar.a(this.f3249E.toString())) > Math.round(rectF3.width());
            if (z3) {
                iSave = canvas.save();
                canvas.clipRect(rectF3);
            } else {
                iSave = 0;
            }
            CharSequence charSequenceEllipsize = this.f3249E;
            if (z3 && this.f3244B0 != null) {
                charSequenceEllipsize = TextUtils.ellipsize(charSequenceEllipsize, textPaint2, rectF3.width(), this.f3244B0);
            }
            CharSequence charSequence2 = charSequenceEllipsize;
            int length = charSequence2.length();
            float f8 = pointF.x;
            float f9 = pointF.y;
            rectF = rectF3;
            i3 = iSaveLayerAlpha;
            i4 = 0;
            i5 = 255;
            canvas.drawText(charSequence2, 0, length, f8, f9, textPaint2);
            if (z3) {
                canvas.restoreToCount(iSave);
            }
        }
        if (X()) {
            rectF.setEmpty();
            if (X()) {
                float f10 = this.f3274d0 + this.f3273c0;
                if (getLayoutDirection() == 0) {
                    float f11 = bounds.right - f10;
                    rectF2 = rectF;
                    rectF2.right = f11;
                    rectF2.left = f11 - this.f3259O;
                } else {
                    rectF2 = rectF;
                    float f12 = bounds.left + f10;
                    rectF2.left = f12;
                    rectF2.right = f12 + this.f3259O;
                }
                float fExactCenterY = bounds.exactCenterY();
                float f13 = this.f3259O;
                float f14 = fExactCenterY - (f13 / 2.0f);
                rectF2.top = f14;
                rectF2.bottom = f14 + f13;
            } else {
                rectF2 = rectF;
            }
            float f15 = rectF2.left;
            float f16 = rectF2.top;
            canvas.translate(f15, f16);
            this.f3256L.setBounds(i4, i4, (int) rectF2.width(), (int) rectF2.height());
            int[] iArr = a.f78a;
            this.f3257M.setBounds(this.f3256L.getBounds());
            this.f3257M.jumpToCurrentState();
            this.f3257M.draw(canvas);
            canvas.translate(-f15, -f16);
        }
        if (this.f3289t0 < i5) {
            canvas.restoreToCount(i3);
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final int getAlpha() {
        return this.f3289t0;
    }

    @Override // android.graphics.drawable.Drawable
    public final ColorFilter getColorFilter() {
        return this.f3290u0;
    }

    @Override // android.graphics.drawable.Drawable
    public final int getIntrinsicHeight() {
        return (int) this.f3296z;
    }

    @Override // android.graphics.drawable.Drawable
    public final int getIntrinsicWidth() {
        return Math.min(Math.round(u() + this.f3280k0.a(this.f3249E.toString()) + t() + this.f3267W + this.f3270Z + this.f3271a0 + this.f3274d0), this.f3248D0);
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final int getOpacity() {
        return -3;
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void getOutline(Outline outline) {
        if (this.f3250E0) {
            super.getOutline(outline);
            return;
        }
        Rect bounds = getBounds();
        if (bounds.isEmpty()) {
            outline.setRoundRect(0, 0, getIntrinsicWidth(), (int) this.f3296z, this.f3242A);
        } else {
            outline.setRoundRect(bounds, this.f3242A);
        }
        outline.setAlpha(this.f3289t0 / 255.0f);
    }

    @Override // android.graphics.drawable.Drawable.Callback
    public final void invalidateDrawable(Drawable drawable) {
        Drawable.Callback callback = getCallback();
        if (callback != null) {
            callback.invalidateDrawable(this);
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final boolean isStateful() {
        d dVar;
        ColorStateList colorStateList;
        return w(this.f3292x) || w(this.f3294y) || w(this.f3243B) || !((dVar = this.f3280k0.f) == null || (colorStateList = dVar.f73j) == null || !colorStateList.isStateful()) || ((this.f3262R && this.f3263S != null && this.f3261Q) || x(this.f3251G) || x(this.f3263S) || w(this.f3291w0));
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean onLayoutDirectionChanged(int i2) {
        boolean zOnLayoutDirectionChanged = super.onLayoutDirectionChanged(i2);
        if (W()) {
            zOnLayoutDirectionChanged |= this.f3251G.setLayoutDirection(i2);
        }
        if (V()) {
            zOnLayoutDirectionChanged |= this.f3263S.setLayoutDirection(i2);
        }
        if (X()) {
            zOnLayoutDirectionChanged |= this.f3256L.setLayoutDirection(i2);
        }
        if (!zOnLayoutDirectionChanged) {
            return true;
        }
        invalidateSelf();
        return true;
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean onLevelChange(int i2) {
        boolean zOnLevelChange = super.onLevelChange(i2);
        if (W()) {
            zOnLevelChange |= this.f3251G.setLevel(i2);
        }
        if (V()) {
            zOnLevelChange |= this.f3263S.setLevel(i2);
        }
        if (X()) {
            zOnLevelChange |= this.f3256L.setLevel(i2);
        }
        if (zOnLevelChange) {
            invalidateSelf();
        }
        return zOnLevelChange;
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final boolean onStateChange(int[] iArr) {
        if (this.f3250E0) {
            super.onStateChange(iArr);
        }
        return z(iArr, this.f3295y0);
    }

    public final void r(Drawable drawable) {
        if (drawable == null) {
            return;
        }
        drawable.setCallback(this);
        drawable.setLayoutDirection(getLayoutDirection());
        drawable.setLevel(getLevel());
        drawable.setVisible(isVisible(), false);
        if (drawable == this.f3256L) {
            if (drawable.isStateful()) {
                drawable.setState(this.f3295y0);
            }
            drawable.setTintList(this.f3258N);
            return;
        }
        Drawable drawable2 = this.f3251G;
        if (drawable == drawable2 && this.f3254J) {
            drawable2.setTintList(this.f3252H);
        }
        if (drawable.isStateful()) {
            drawable.setState(getState());
        }
    }

    public final void s(Rect rect, RectF rectF) {
        rectF.setEmpty();
        if (W() || V()) {
            float f = this.f3267W + this.f3268X;
            Drawable drawable = this.f3287r0 ? this.f3263S : this.f3251G;
            float intrinsicWidth = this.f3253I;
            if (intrinsicWidth <= 0.0f && drawable != null) {
                intrinsicWidth = drawable.getIntrinsicWidth();
            }
            if (getLayoutDirection() == 0) {
                float f2 = rect.left + f;
                rectF.left = f2;
                rectF.right = f2 + intrinsicWidth;
            } else {
                float f3 = rect.right - f;
                rectF.right = f3;
                rectF.left = f3 - intrinsicWidth;
            }
            Drawable drawable2 = this.f3287r0 ? this.f3263S : this.f3251G;
            float fCeil = this.f3253I;
            if (fCeil <= 0.0f && drawable2 != null) {
                fCeil = (float) Math.ceil(TypedValue.applyDimension(1, 24, this.f3275e0.getResources().getDisplayMetrics()));
                if (drawable2.getIntrinsicHeight() <= fCeil) {
                    fCeil = drawable2.getIntrinsicHeight();
                }
            }
            float fExactCenterY = rect.exactCenterY() - (fCeil / 2.0f);
            rectF.top = fExactCenterY;
            rectF.bottom = fExactCenterY + fCeil;
        }
    }

    @Override // android.graphics.drawable.Drawable.Callback
    public final void scheduleDrawable(Drawable drawable, Runnable runnable, long j2) {
        Drawable.Callback callback = getCallback();
        if (callback != null) {
            callback.scheduleDrawable(this, runnable, j2);
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void setAlpha(int i2) {
        if (this.f3289t0 != i2) {
            this.f3289t0 = i2;
            invalidateSelf();
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void setColorFilter(ColorFilter colorFilter) {
        if (this.f3290u0 != colorFilter) {
            this.f3290u0 = colorFilter;
            invalidateSelf();
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void setTintList(ColorStateList colorStateList) {
        if (this.f3291w0 != colorStateList) {
            this.f3291w0 = colorStateList;
            onStateChange(getState());
        }
    }

    @Override // F0.g, android.graphics.drawable.Drawable
    public final void setTintMode(PorterDuff.Mode mode) {
        if (this.f3293x0 != mode) {
            this.f3293x0 = mode;
            ColorStateList colorStateList = this.f3291w0;
            this.v0 = (colorStateList == null || mode == null) ? null : new PorterDuffColorFilter(colorStateList.getColorForState(getState(), 0), mode);
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean setVisible(boolean z2, boolean z3) {
        boolean visible = super.setVisible(z2, z3);
        if (W()) {
            visible |= this.f3251G.setVisible(z2, z3);
        }
        if (V()) {
            visible |= this.f3263S.setVisible(z2, z3);
        }
        if (X()) {
            visible |= this.f3256L.setVisible(z2, z3);
        }
        if (visible) {
            invalidateSelf();
        }
        return visible;
    }

    public final float t() {
        if (!W() && !V()) {
            return 0.0f;
        }
        float f = this.f3268X;
        Drawable drawable = this.f3287r0 ? this.f3263S : this.f3251G;
        float intrinsicWidth = this.f3253I;
        if (intrinsicWidth <= 0.0f && drawable != null) {
            intrinsicWidth = drawable.getIntrinsicWidth();
        }
        return intrinsicWidth + f + this.f3269Y;
    }

    public final float u() {
        if (X()) {
            return this.f3272b0 + this.f3259O + this.f3273c0;
        }
        return 0.0f;
    }

    @Override // android.graphics.drawable.Drawable.Callback
    public final void unscheduleDrawable(Drawable drawable, Runnable runnable) {
        Drawable.Callback callback = getCallback();
        if (callback != null) {
            callback.unscheduleDrawable(this, runnable);
        }
    }

    public final float v() {
        return this.f3250E0 ? g() : this.f3242A;
    }

    public final void y() {
        e eVar = (e) this.A0.get();
        if (eVar != null) {
            Chip chip = (Chip) eVar;
            chip.b(chip.f1749p);
            chip.requestLayout();
            chip.invalidateOutline();
        }
    }

    public final boolean z(int[] iArr, int[] iArr2) {
        boolean z2;
        boolean z3;
        ColorStateList colorStateList;
        boolean state = true;
        boolean zOnStateChange = super.onStateChange(iArr);
        ColorStateList colorStateList2 = this.f3292x;
        int iB = b(colorStateList2 != null ? colorStateList2.getColorForState(iArr, this.f3281l0) : 0);
        if (this.f3281l0 != iB) {
            this.f3281l0 = iB;
            zOnStateChange = true;
        }
        ColorStateList colorStateList3 = this.f3294y;
        int iB2 = b(colorStateList3 != null ? colorStateList3.getColorForState(iArr, this.f3282m0) : 0);
        if (this.f3282m0 != iB2) {
            this.f3282m0 = iB2;
            zOnStateChange = true;
        }
        int iB3 = C.a.b(iB2, iB);
        if ((this.f3283n0 != iB3) | (this.f105a.f92c == null)) {
            this.f3283n0 = iB3;
            l(ColorStateList.valueOf(iB3));
            zOnStateChange = true;
        }
        ColorStateList colorStateList4 = this.f3243B;
        int colorForState = colorStateList4 != null ? colorStateList4.getColorForState(iArr, this.f3284o0) : 0;
        if (this.f3284o0 != colorForState) {
            this.f3284o0 = colorForState;
            zOnStateChange = true;
        }
        int colorForState2 = (this.f3297z0 == null || !a.b(iArr)) ? 0 : this.f3297z0.getColorForState(iArr, this.f3285p0);
        if (this.f3285p0 != colorForState2) {
            this.f3285p0 = colorForState2;
        }
        d dVar = this.f3280k0.f;
        int colorForState3 = (dVar == null || (colorStateList = dVar.f73j) == null) ? 0 : colorStateList.getColorForState(iArr, this.f3286q0);
        if (this.f3286q0 != colorForState3) {
            this.f3286q0 = colorForState3;
            zOnStateChange = true;
        }
        int[] state2 = getState();
        if (state2 != null) {
            int length = state2.length;
            int i2 = 0;
            while (true) {
                if (i2 < length) {
                    if (state2[i2] != 16842912) {
                        i2++;
                    } else if (this.f3261Q) {
                        z2 = true;
                        break;
                    }
                }
                z2 = false;
                break;
            }
        } else {
            z2 = false;
            break;
        }
        if (this.f3287r0 == z2 || this.f3263S == null) {
            z3 = false;
        } else {
            float fT = t();
            this.f3287r0 = z2;
            if (fT != t()) {
                zOnStateChange = true;
                z3 = true;
            } else {
                zOnStateChange = true;
                z3 = false;
            }
        }
        ColorStateList colorStateList5 = this.f3291w0;
        int colorForState4 = colorStateList5 != null ? colorStateList5.getColorForState(iArr, this.f3288s0) : 0;
        if (this.f3288s0 != colorForState4) {
            this.f3288s0 = colorForState4;
            ColorStateList colorStateList6 = this.f3291w0;
            PorterDuff.Mode mode = this.f3293x0;
            this.v0 = (colorStateList6 == null || mode == null) ? null : new PorterDuffColorFilter(colorStateList6.getColorForState(getState(), 0), mode);
        } else {
            state = zOnStateChange;
        }
        if (x(this.f3251G)) {
            state |= this.f3251G.setState(iArr);
        }
        if (x(this.f3263S)) {
            state |= this.f3263S.setState(iArr);
        }
        if (x(this.f3256L)) {
            int[] iArr3 = new int[iArr.length + iArr2.length];
            System.arraycopy(iArr, 0, iArr3, 0, iArr.length);
            System.arraycopy(iArr2, 0, iArr3, iArr.length, iArr2.length);
            state |= this.f3256L.setState(iArr3);
        }
        int[] iArr4 = a.f78a;
        if (x(this.f3257M)) {
            state |= this.f3257M.setState(iArr2);
        }
        if (state) {
            invalidateSelf();
        }
        if (z3) {
            y();
        }
        return state;
    }
}
