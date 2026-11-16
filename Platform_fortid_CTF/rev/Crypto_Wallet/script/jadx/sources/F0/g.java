package F0;

import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.ColorFilter;
import android.graphics.Matrix;
import android.graphics.Outline;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.PorterDuffXfermode;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.Region;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.Looper;
import android.util.AttributeSet;
import android.util.Log;
import java.util.BitSet;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public class g extends Drawable implements v {

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public static final Paint f104w;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public f f105a;
    public final t[] b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final t[] f106c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final BitSet f107d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f108e;
    public final Matrix f;
    public final Path g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Path f109h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final RectF f110i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final RectF f111j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final Region f112k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final Region f113l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public k f114m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final Paint f115n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final Paint f116o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final E0.a f117p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final C.g f118q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final m f119r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public PorterDuffColorFilter f120s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public PorterDuffColorFilter f121t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final RectF f122u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public boolean f123v;

    static {
        Paint paint = new Paint(1);
        f104w = paint;
        paint.setColor(-1);
        paint.setXfermode(new PorterDuffXfermode(PorterDuff.Mode.DST_OUT));
    }

    public g() {
        this(new k());
    }

    public final void a(RectF rectF, Path path) {
        f fVar = this.f105a;
        this.f119r.a(fVar.f91a, fVar.f96i, rectF, this.f118q, path);
        if (this.f105a.f95h != 1.0f) {
            Matrix matrix = this.f;
            matrix.reset();
            float f = this.f105a.f95h;
            matrix.setScale(f, f, rectF.width() / 2.0f, rectF.height() / 2.0f);
            path.transform(matrix);
        }
        path.computeBounds(this.f122u, true);
    }

    public final int b(int i2) {
        int i3;
        f fVar = this.f105a;
        float f = fVar.f100m + 0.0f + fVar.f99l;
        p042y0.a aVar = fVar.b;
        if (aVar == null || !aVar.f3488a || C.a.d(i2, 255) != aVar.f3490d) {
            return i2;
        }
        float f2 = aVar.f3491e;
        float fMin = (f2 <= 0.0f || f <= 0.0f) ? 0.0f : Math.min(((((float) Math.log1p(f / f2)) * 4.5f) + 2.0f) / 100.0f, 1.0f);
        int iAlpha = Color.alpha(i2);
        int iH = p015k.c.h(C.a.d(i2, 255), aVar.b, fMin);
        if (fMin > 0.0f && (i3 = aVar.f3489c) != 0) {
            iH = C.a.b(C.a.d(i3, p042y0.a.f), iH);
        }
        return C.a.d(iH, iAlpha);
    }

    public final void c(Canvas canvas) {
        if (this.f107d.cardinality() > 0) {
            Log.w("g", "Compatibility shadow requested but can't be drawn for all operations in this shape.");
        }
        int i2 = this.f105a.f102o;
        Path path = this.g;
        E0.a aVar = this.f117p;
        if (i2 != 0) {
            canvas.drawPath(path, aVar.f83a);
        }
        for (int i3 = 0; i3 < 4; i3++) {
            t tVar = this.b[i3];
            int i4 = this.f105a.f101n;
            Matrix matrix = t.b;
            tVar.a(matrix, aVar, i4, canvas);
            this.f106c[i3].a(matrix, aVar, this.f105a.f101n, canvas);
        }
        if (this.f123v) {
            double d2 = 0;
            int iSin = (int) (Math.sin(Math.toRadians(d2)) * ((double) this.f105a.f102o));
            int iCos = (int) (Math.cos(Math.toRadians(d2)) * ((double) this.f105a.f102o));
            canvas.translate(-iSin, -iCos);
            canvas.drawPath(path, f104w);
            canvas.translate(iSin, iCos);
        }
    }

    public final void d(Canvas canvas, Paint paint, Path path, k kVar, RectF rectF) {
        if (!kVar.d(rectF)) {
            canvas.drawPath(path, paint);
        } else {
            float fA = kVar.f.a(rectF) * this.f105a.f96i;
            canvas.drawRoundRect(rectF, fA, fA, paint);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public void draw(Canvas canvas) {
        Paint paint = this.f115n;
        paint.setColorFilter(this.f120s);
        int alpha = paint.getAlpha();
        int i2 = this.f105a.f98k;
        paint.setAlpha(((i2 + (i2 >>> 7)) * alpha) >>> 8);
        Paint paint2 = this.f116o;
        paint2.setColorFilter(this.f121t);
        paint2.setStrokeWidth(this.f105a.f97j);
        int alpha2 = paint2.getAlpha();
        int i3 = this.f105a.f98k;
        paint2.setAlpha(((i3 + (i3 >>> 7)) * alpha2) >>> 8);
        boolean z2 = this.f108e;
        Path path = this.g;
        if (z2) {
            float f = -(h() ? paint2.getStrokeWidth() / 2.0f : 0.0f);
            k kVar = this.f105a.f91a;
            j jVarE = kVar.e();
            c bVar = kVar.f137e;
            if (!(bVar instanceof h)) {
                bVar = new b(f, bVar);
            }
            jVarE.f128e = bVar;
            c bVar2 = kVar.f;
            if (!(bVar2 instanceof h)) {
                bVar2 = new b(f, bVar2);
            }
            jVarE.f = bVar2;
            c bVar3 = kVar.f138h;
            if (!(bVar3 instanceof h)) {
                bVar3 = new b(f, bVar3);
            }
            jVarE.f129h = bVar3;
            c bVar4 = kVar.g;
            if (!(bVar4 instanceof h)) {
                bVar4 = new b(f, bVar4);
            }
            jVarE.g = bVar4;
            k kVarA = jVarE.a();
            this.f114m = kVarA;
            float f2 = this.f105a.f96i;
            RectF rectF = this.f111j;
            rectF.set(f());
            float strokeWidth = h() ? paint2.getStrokeWidth() / 2.0f : 0.0f;
            rectF.inset(strokeWidth, strokeWidth);
            this.f119r.a(kVarA, f2, rectF, null, this.f109h);
            a(f(), path);
            this.f108e = false;
        }
        f fVar = this.f105a;
        fVar.getClass();
        if (fVar.f101n > 0) {
            int i4 = Build.VERSION.SDK_INT;
            if (!j() && !path.isConvex() && i4 < 29) {
                canvas.save();
                double d2 = 0;
                canvas.translate((int) (Math.sin(Math.toRadians(d2)) * ((double) this.f105a.f102o)), (int) (Math.cos(Math.toRadians(d2)) * ((double) this.f105a.f102o)));
                if (this.f123v) {
                    RectF rectF2 = this.f122u;
                    int iWidth = (int) (rectF2.width() - getBounds().width());
                    int iHeight = (int) (rectF2.height() - getBounds().height());
                    if (iWidth < 0 || iHeight < 0) {
                        throw new IllegalStateException("Invalid shadow bounds. Check that the treatments result in a valid path.");
                    }
                    Bitmap bitmapCreateBitmap = Bitmap.createBitmap((this.f105a.f101n * 2) + ((int) rectF2.width()) + iWidth, (this.f105a.f101n * 2) + ((int) rectF2.height()) + iHeight, Bitmap.Config.ARGB_8888);
                    Canvas canvas2 = new Canvas(bitmapCreateBitmap);
                    float f3 = (getBounds().left - this.f105a.f101n) - iWidth;
                    float f4 = (getBounds().top - this.f105a.f101n) - iHeight;
                    canvas2.translate(-f3, -f4);
                    c(canvas2);
                    canvas.drawBitmap(bitmapCreateBitmap, f3, f4, (Paint) null);
                    bitmapCreateBitmap.recycle();
                    canvas.restore();
                } else {
                    c(canvas);
                    canvas.restore();
                }
            }
        }
        f fVar2 = this.f105a;
        Paint.Style style = fVar2.f103p;
        if (style == Paint.Style.FILL_AND_STROKE || style == Paint.Style.FILL) {
            d(canvas, paint, path, fVar2.f91a, f());
        }
        if (h()) {
            e(canvas);
        }
        paint.setAlpha(alpha);
        paint2.setAlpha(alpha2);
    }

    public void e(Canvas canvas) {
        Paint paint = this.f116o;
        Path path = this.f109h;
        k kVar = this.f114m;
        RectF rectF = this.f111j;
        rectF.set(f());
        float strokeWidth = h() ? paint.getStrokeWidth() / 2.0f : 0.0f;
        rectF.inset(strokeWidth, strokeWidth);
        d(canvas, paint, path, kVar, rectF);
    }

    public final RectF f() {
        RectF rectF = this.f110i;
        rectF.set(getBounds());
        return rectF;
    }

    public final float g() {
        return this.f105a.f91a.f137e.a(f());
    }

    @Override // android.graphics.drawable.Drawable
    public int getAlpha() {
        return this.f105a.f98k;
    }

    @Override // android.graphics.drawable.Drawable
    public final Drawable.ConstantState getConstantState() {
        return this.f105a;
    }

    @Override // android.graphics.drawable.Drawable
    public int getOpacity() {
        return -3;
    }

    @Override // android.graphics.drawable.Drawable
    public void getOutline(Outline outline) {
        this.f105a.getClass();
        if (j()) {
            outline.setRoundRect(getBounds(), g() * this.f105a.f96i);
            return;
        }
        RectF rectFF = f();
        Path path = this.g;
        a(rectFF, path);
        int i2 = Build.VERSION.SDK_INT;
        if (i2 >= 30) {
            p040x0.c.a(outline, path);
            return;
        }
        if (i2 >= 29) {
            try {
                p040x0.a.a(outline, path);
            } catch (IllegalArgumentException unused) {
            }
        } else if (path.isConvex()) {
            p040x0.a.a(outline, path);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean getPadding(Rect rect) {
        Rect rect2 = this.f105a.g;
        if (rect2 == null) {
            return super.getPadding(rect);
        }
        rect.set(rect2);
        return true;
    }

    @Override // android.graphics.drawable.Drawable
    public final Region getTransparentRegion() {
        Rect bounds = getBounds();
        Region region = this.f112k;
        region.set(bounds);
        RectF rectFF = f();
        Path path = this.g;
        a(rectFF, path);
        Region region2 = this.f113l;
        region2.setPath(path, region);
        region.op(region2, Region.Op.DIFFERENCE);
        return region;
    }

    public final boolean h() {
        Paint.Style style = this.f105a.f103p;
        return (style == Paint.Style.FILL_AND_STROKE || style == Paint.Style.STROKE) && this.f116o.getStrokeWidth() > 0.0f;
    }

    public final void i(Context context) {
        this.f105a.b = new p042y0.a(context);
        q();
    }

    @Override // android.graphics.drawable.Drawable
    public final void invalidateSelf() {
        this.f108e = true;
        super.invalidateSelf();
    }

    @Override // android.graphics.drawable.Drawable
    public boolean isStateful() {
        ColorStateList colorStateList;
        ColorStateList colorStateList2;
        if (!super.isStateful() && ((colorStateList = this.f105a.f94e) == null || !colorStateList.isStateful())) {
            this.f105a.getClass();
            ColorStateList colorStateList3 = this.f105a.f93d;
            if ((colorStateList3 == null || !colorStateList3.isStateful()) && ((colorStateList2 = this.f105a.f92c) == null || !colorStateList2.isStateful())) {
                return false;
            }
        }
        return true;
    }

    public final boolean j() {
        return this.f105a.f91a.d(f());
    }

    public final void k(float f) {
        f fVar = this.f105a;
        if (fVar.f100m != f) {
            fVar.f100m = f;
            q();
        }
    }

    public final void l(ColorStateList colorStateList) {
        f fVar = this.f105a;
        if (fVar.f92c != colorStateList) {
            fVar.f92c = colorStateList;
            onStateChange(getState());
        }
    }

    public final void m(float f) {
        f fVar = this.f105a;
        if (fVar.f96i != f) {
            fVar.f96i = f;
            this.f108e = true;
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public Drawable mutate() {
        this.f105a = new f(this.f105a);
        return this;
    }

    public final void n() {
        this.f117p.a(-12303292);
        this.f105a.getClass();
        super.invalidateSelf();
    }

    public final boolean o(int[] iArr) {
        boolean z2;
        Paint paint;
        int color;
        int colorForState;
        Paint paint2;
        int color2;
        int colorForState2;
        if (this.f105a.f92c == null || color2 == (colorForState2 = this.f105a.f92c.getColorForState(iArr, (color2 = (paint2 = this.f115n).getColor())))) {
            z2 = false;
        } else {
            paint2.setColor(colorForState2);
            z2 = true;
        }
        if (this.f105a.f93d == null || color == (colorForState = this.f105a.f93d.getColorForState(iArr, (color = (paint = this.f116o).getColor())))) {
            return z2;
        }
        paint.setColor(colorForState);
        return true;
    }

    @Override // android.graphics.drawable.Drawable
    public final void onBoundsChange(Rect rect) {
        this.f108e = true;
        super.onBoundsChange(rect);
    }

    @Override // android.graphics.drawable.Drawable
    public boolean onStateChange(int[] iArr) {
        boolean z2 = o(iArr) || p();
        if (z2) {
            invalidateSelf();
        }
        return z2;
    }

    public final boolean p() {
        PorterDuffColorFilter porterDuffColorFilter;
        PorterDuffColorFilter porterDuffColorFilter2 = this.f120s;
        PorterDuffColorFilter porterDuffColorFilter3 = this.f121t;
        f fVar = this.f105a;
        ColorStateList colorStateList = fVar.f94e;
        PorterDuff.Mode mode = fVar.f;
        Paint paint = this.f115n;
        if (colorStateList == null || mode == null) {
            int color = paint.getColor();
            int iB = b(color);
            porterDuffColorFilter = iB != color ? new PorterDuffColorFilter(iB, PorterDuff.Mode.SRC_IN) : null;
        } else {
            porterDuffColorFilter = new PorterDuffColorFilter(b(colorStateList.getColorForState(getState(), 0)), mode);
        }
        this.f120s = porterDuffColorFilter;
        this.f105a.getClass();
        this.f121t = null;
        this.f105a.getClass();
        return (Objects.equals(porterDuffColorFilter2, this.f120s) && Objects.equals(porterDuffColorFilter3, this.f121t)) ? false : true;
    }

    public final void q() {
        f fVar = this.f105a;
        float f = fVar.f100m + 0.0f;
        fVar.f101n = (int) Math.ceil(0.75f * f);
        this.f105a.f102o = (int) Math.ceil(f * 0.25f);
        p();
        super.invalidateSelf();
    }

    @Override // android.graphics.drawable.Drawable
    public void setAlpha(int i2) {
        f fVar = this.f105a;
        if (fVar.f98k != i2) {
            fVar.f98k = i2;
            super.invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public void setColorFilter(ColorFilter colorFilter) {
        this.f105a.getClass();
        super.invalidateSelf();
    }

    @Override // F0.v
    public final void setShapeAppearanceModel(k kVar) {
        this.f105a.f91a = kVar;
        invalidateSelf();
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTint(int i2) {
        setTintList(ColorStateList.valueOf(i2));
    }

    @Override // android.graphics.drawable.Drawable
    public void setTintList(ColorStateList colorStateList) {
        this.f105a.f94e = colorStateList;
        p();
        super.invalidateSelf();
    }

    @Override // android.graphics.drawable.Drawable
    public void setTintMode(PorterDuff.Mode mode) {
        f fVar = this.f105a;
        if (fVar.f != mode) {
            fVar.f = mode;
            p();
            super.invalidateSelf();
        }
    }

    public g(Context context, AttributeSet attributeSet, int i2, int i3) {
        this(k.b(context, attributeSet, i2, i3).a());
    }

    public g(k kVar) {
        this(new f(kVar));
    }

    public g(f fVar) {
        m mVar;
        this.b = new t[4];
        this.f106c = new t[4];
        this.f107d = new BitSet(8);
        this.f = new Matrix();
        this.g = new Path();
        this.f109h = new Path();
        this.f110i = new RectF();
        this.f111j = new RectF();
        this.f112k = new Region();
        this.f113l = new Region();
        Paint paint = new Paint(1);
        this.f115n = paint;
        Paint paint2 = new Paint(1);
        this.f116o = paint2;
        this.f117p = new E0.a();
        if (Looper.getMainLooper().getThread() == Thread.currentThread()) {
            mVar = l.f143a;
        } else {
            mVar = new m();
        }
        this.f119r = mVar;
        this.f122u = new RectF();
        this.f123v = true;
        this.f105a = fVar;
        paint2.setStyle(Paint.Style.STROKE);
        paint.setStyle(Paint.Style.FILL);
        p();
        o(getState());
        this.f118q = new C.g(1, this);
    }
}
