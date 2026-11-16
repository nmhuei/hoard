package p007e0;

import A.a;
import B.b;
import B.c;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.ColorFilter;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.PorterDuff;
import android.graphics.PorterDuffColorFilter;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.util.Log;
import android.util.TypedValue;
import java.io.IOException;
import java.util.ArrayDeque;
import org.xmlpull.v1.XmlPullParser;
import org.xmlpull.v1.XmlPullParserException;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public final class p extends g {

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public static final PorterDuff.Mode f2299j = PorterDuff.Mode.SRC_IN;
    public n b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public PorterDuffColorFilter f2300c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ColorFilter f2301d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f2302e;
    public boolean f;
    public final float[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Matrix f2303h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final Rect f2304i;

    public p() {
        this.f = true;
        this.g = new float[9];
        this.f2303h = new Matrix();
        this.f2304i = new Rect();
        n nVar = new n();
        nVar.f2290c = null;
        nVar.f2291d = f2299j;
        nVar.b = new m();
        this.b = nVar;
    }

    public final PorterDuffColorFilter a(ColorStateList colorStateList, PorterDuff.Mode mode) {
        if (colorStateList == null || mode == null) {
            return null;
        }
        return new PorterDuffColorFilter(colorStateList.getColorForState(getState(), 0), mode);
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean canApplyTheme() {
        Drawable drawable = this.f2256a;
        if (drawable == null) {
            return false;
        }
        drawable.canApplyTheme();
        return false;
    }

    @Override // android.graphics.drawable.Drawable
    public final void draw(Canvas canvas) {
        Paint paint;
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.draw(canvas);
            return;
        }
        Rect rect = this.f2304i;
        copyBounds(rect);
        if (rect.width() <= 0 || rect.height() <= 0) {
            return;
        }
        ColorFilter colorFilter = this.f2301d;
        if (colorFilter == null) {
            colorFilter = this.f2300c;
        }
        Matrix matrix = this.f2303h;
        canvas.getMatrix(matrix);
        float[] fArr = this.g;
        matrix.getValues(fArr);
        float fAbs = Math.abs(fArr[0]);
        float fAbs2 = Math.abs(fArr[4]);
        float fAbs3 = Math.abs(fArr[1]);
        float fAbs4 = Math.abs(fArr[3]);
        if (fAbs3 != 0.0f || fAbs4 != 0.0f) {
            fAbs = 1.0f;
            fAbs2 = 1.0f;
        }
        int iWidth = (int) (rect.width() * fAbs);
        int iHeight = (int) (rect.height() * fAbs2);
        int iMin = Math.min(2048, iWidth);
        int iMin2 = Math.min(2048, iHeight);
        if (iMin <= 0 || iMin2 <= 0) {
            return;
        }
        int iSave = canvas.save();
        canvas.translate(rect.left, rect.top);
        if (isAutoMirrored() && getLayoutDirection() == 1) {
            canvas.translate(rect.width(), 0.0f);
            canvas.scale(-1.0f, 1.0f);
        }
        rect.offsetTo(0, 0);
        n nVar = this.b;
        Bitmap bitmap = nVar.f;
        if (bitmap == null || iMin != bitmap.getWidth() || iMin2 != nVar.f.getHeight()) {
            nVar.f = Bitmap.createBitmap(iMin, iMin2, Bitmap.Config.ARGB_8888);
            nVar.f2296k = true;
        }
        if (this.f) {
            n nVar2 = this.b;
            if (nVar2.f2296k || nVar2.g != nVar2.f2290c || nVar2.f2293h != nVar2.f2291d || nVar2.f2295j != nVar2.f2292e || nVar2.f2294i != nVar2.b.getRootAlpha()) {
                n nVar3 = this.b;
                nVar3.f.eraseColor(0);
                Canvas canvas2 = new Canvas(nVar3.f);
                m mVar = nVar3.b;
                mVar.a(mVar.g, m.f2276p, canvas2, iMin, iMin2);
                n nVar4 = this.b;
                nVar4.g = nVar4.f2290c;
                nVar4.f2293h = nVar4.f2291d;
                nVar4.f2294i = nVar4.b.getRootAlpha();
                nVar4.f2295j = nVar4.f2292e;
                nVar4.f2296k = false;
            }
        } else {
            n nVar5 = this.b;
            nVar5.f.eraseColor(0);
            Canvas canvas3 = new Canvas(nVar5.f);
            m mVar2 = nVar5.b;
            mVar2.a(mVar2.g, m.f2276p, canvas3, iMin, iMin2);
        }
        n nVar6 = this.b;
        if (nVar6.b.getRootAlpha() >= 255 && colorFilter == null) {
            paint = null;
        } else {
            if (nVar6.f2297l == null) {
                Paint paint2 = new Paint();
                nVar6.f2297l = paint2;
                paint2.setFilterBitmap(true);
            }
            nVar6.f2297l.setAlpha(nVar6.b.getRootAlpha());
            nVar6.f2297l.setColorFilter(colorFilter);
            paint = nVar6.f2297l;
        }
        canvas.drawBitmap(nVar6.f, (Rect) null, rect, paint);
        canvas.restoreToCount(iSave);
    }

    @Override // android.graphics.drawable.Drawable
    public final int getAlpha() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.getAlpha() : this.b.b.getRootAlpha();
    }

    @Override // android.graphics.drawable.Drawable
    public final int getChangingConfigurations() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.getChangingConfigurations() : super.getChangingConfigurations() | this.b.getChangingConfigurations();
    }

    @Override // android.graphics.drawable.Drawable
    public final ColorFilter getColorFilter() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.getColorFilter() : this.f2301d;
    }

    @Override // android.graphics.drawable.Drawable
    public final Drawable.ConstantState getConstantState() {
        if (this.f2256a != null) {
            return new o(this.f2256a.getConstantState());
        }
        this.b.f2289a = getChangingConfigurations();
        return this.b;
    }

    @Override // android.graphics.drawable.Drawable
    public final int getIntrinsicHeight() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.getIntrinsicHeight() : (int) this.b.b.f2282i;
    }

    @Override // android.graphics.drawable.Drawable
    public final int getIntrinsicWidth() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.getIntrinsicWidth() : (int) this.b.b.f2281h;
    }

    @Override // android.graphics.drawable.Drawable
    public final int getOpacity() {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            return drawable.getOpacity();
        }
        return -3;
    }

    @Override // android.graphics.drawable.Drawable
    public final void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet) throws XmlPullParserException, IOException {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.inflate(resources, xmlPullParser, attributeSet);
        } else {
            inflate(resources, xmlPullParser, attributeSet, null);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void invalidateSelf() {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.invalidateSelf();
        } else {
            super.invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean isAutoMirrored() {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.isAutoMirrored() : this.b.f2292e;
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean isStateful() {
        ColorStateList colorStateList;
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            return drawable.isStateful();
        }
        if (!super.isStateful()) {
            n nVar = this.b;
            if (nVar != null) {
                m mVar = nVar.b;
                if (mVar.f2287n == null) {
                    mVar.f2287n = Boolean.valueOf(mVar.g.a());
                }
                if (mVar.f2287n.booleanValue() || ((colorStateList = this.b.f2290c) != null && colorStateList.isStateful())) {
                }
            }
            return false;
        }
        return true;
    }

    @Override // android.graphics.drawable.Drawable
    public final Drawable mutate() {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.mutate();
            return this;
        }
        if (!this.f2302e && super.mutate() == this) {
            n nVar = this.b;
            n nVar2 = new n();
            nVar2.f2290c = null;
            nVar2.f2291d = f2299j;
            if (nVar != null) {
                nVar2.f2289a = nVar.f2289a;
                m mVar = new m(nVar.b);
                nVar2.b = mVar;
                if (nVar.b.f2280e != null) {
                    mVar.f2280e = new Paint(nVar.b.f2280e);
                }
                if (nVar.b.f2279d != null) {
                    nVar2.b.f2279d = new Paint(nVar.b.f2279d);
                }
                nVar2.f2290c = nVar.f2290c;
                nVar2.f2291d = nVar.f2291d;
                nVar2.f2292e = nVar.f2292e;
            }
            this.b = nVar2;
            this.f2302e = true;
        }
        return this;
    }

    @Override // android.graphics.drawable.Drawable
    public final void onBoundsChange(Rect rect) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setBounds(rect);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean onStateChange(int[] iArr) {
        boolean z2;
        PorterDuff.Mode mode;
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            return drawable.setState(iArr);
        }
        n nVar = this.b;
        ColorStateList colorStateList = nVar.f2290c;
        if (colorStateList == null || (mode = nVar.f2291d) == null) {
            z2 = false;
        } else {
            this.f2300c = a(colorStateList, mode);
            invalidateSelf();
            z2 = true;
        }
        m mVar = nVar.b;
        if (mVar.f2287n == null) {
            mVar.f2287n = Boolean.valueOf(mVar.g.a());
        }
        if (mVar.f2287n.booleanValue()) {
            boolean zB = nVar.b.g.b(iArr);
            nVar.f2296k |= zB;
            if (zB) {
                invalidateSelf();
                return true;
            }
        }
        return z2;
    }

    @Override // android.graphics.drawable.Drawable
    public final void scheduleSelf(Runnable runnable, long j2) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.scheduleSelf(runnable, j2);
        } else {
            super.scheduleSelf(runnable, j2);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setAlpha(int i2) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setAlpha(i2);
        } else if (this.b.b.getRootAlpha() != i2) {
            this.b.b.setRootAlpha(i2);
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setAutoMirrored(boolean z2) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setAutoMirrored(z2);
        } else {
            this.b.f2292e = z2;
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setColorFilter(ColorFilter colorFilter) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setColorFilter(colorFilter);
        } else {
            this.f2301d = colorFilter;
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTint(int i2) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            a.w0(drawable, i2);
        } else {
            setTintList(ColorStateList.valueOf(i2));
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTintList(ColorStateList colorStateList) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setTintList(colorStateList);
            return;
        }
        n nVar = this.b;
        if (nVar.f2290c != colorStateList) {
            nVar.f2290c = colorStateList;
            this.f2300c = a(colorStateList, nVar.f2291d);
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void setTintMode(PorterDuff.Mode mode) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.setTintMode(mode);
            return;
        }
        n nVar = this.b;
        if (nVar.f2291d != mode) {
            nVar.f2291d = mode;
            this.f2300c = a(nVar.f2290c, mode);
            invalidateSelf();
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final boolean setVisible(boolean z2, boolean z3) {
        Drawable drawable = this.f2256a;
        return drawable != null ? drawable.setVisible(z2, z3) : super.setVisible(z2, z3);
    }

    @Override // android.graphics.drawable.Drawable
    public final void unscheduleSelf(Runnable runnable) {
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.unscheduleSelf(runnable);
        } else {
            super.unscheduleSelf(runnable);
        }
    }

    @Override // android.graphics.drawable.Drawable
    public final void inflate(Resources resources, XmlPullParser xmlPullParser, AttributeSet attributeSet, Resources.Theme theme) throws XmlPullParserException, IOException {
        m mVar;
        int i2;
        int i3;
        boolean z2;
        int i4;
        boolean z3;
        Paint.Join join;
        Paint.Cap cap;
        Paint.Join join2;
        Drawable drawable = this.f2256a;
        if (drawable != null) {
            drawable.inflate(resources, xmlPullParser, attributeSet, theme);
            return;
        }
        n nVar = this.b;
        nVar.b = new m();
        TypedArray typedArrayF = b.f(resources, theme, attributeSet, a.f2243a);
        n nVar2 = this.b;
        m mVar2 = nVar2.b;
        int i5 = !b.c(xmlPullParser, "tintMode") ? -1 : typedArrayF.getInt(6, -1);
        PorterDuff.Mode mode = PorterDuff.Mode.SRC_IN;
        int i6 = 3;
        if (i5 == 3) {
            mode = PorterDuff.Mode.SRC_OVER;
        } else if (i5 != 5) {
            if (i5 != 9) {
                switch (i5) {
                    case 14:
                        mode = PorterDuff.Mode.MULTIPLY;
                        break;
                    case 15:
                        mode = PorterDuff.Mode.SCREEN;
                        break;
                    case 16:
                        mode = PorterDuff.Mode.ADD;
                        break;
                }
            } else {
                mode = PorterDuff.Mode.SRC_ATOP;
            }
        }
        nVar2.f2291d = mode;
        int i7 = 1;
        ColorStateList colorStateListA = null;
        boolean z4 = false;
        if (b.c(xmlPullParser, "tint")) {
            TypedValue typedValue = new TypedValue();
            typedArrayF.getValue(1, typedValue);
            int i8 = typedValue.type;
            if (i8 == 2) {
                throw new UnsupportedOperationException("Failed to resolve attribute at index 1: " + typedValue);
            }
            if (i8 >= 28 && i8 <= 31) {
                colorStateListA = ColorStateList.valueOf(typedValue.data);
            } else {
                Resources resources2 = typedArrayF.getResources();
                int resourceId = typedArrayF.getResourceId(1, 0);
                ThreadLocal threadLocal = c.f11a;
                try {
                    colorStateListA = c.a(resources2, resources2.getXml(resourceId), theme);
                } catch (Exception e2) {
                    Log.e("CSLCompat", "Failed to inflate ColorStateList.", e2);
                }
            }
        }
        ColorStateList colorStateList = colorStateListA;
        if (colorStateList != null) {
            nVar2.f2290c = colorStateList;
        }
        boolean z5 = nVar2.f2292e;
        if (b.c(xmlPullParser, "autoMirrored")) {
            z5 = typedArrayF.getBoolean(5, z5);
        }
        nVar2.f2292e = z5;
        float f = mVar2.f2283j;
        if (b.c(xmlPullParser, "viewportWidth")) {
            f = typedArrayF.getFloat(7, f);
        }
        mVar2.f2283j = f;
        float f2 = mVar2.f2284k;
        if (b.c(xmlPullParser, "viewportHeight")) {
            f2 = typedArrayF.getFloat(8, f2);
        }
        mVar2.f2284k = f2;
        if (mVar2.f2283j <= 0.0f) {
            throw new XmlPullParserException(typedArrayF.getPositionDescription() + "<vector> tag requires viewportWidth > 0");
        }
        if (f2 > 0.0f) {
            mVar2.f2281h = typedArrayF.getDimension(3, mVar2.f2281h);
            float dimension = typedArrayF.getDimension(2, mVar2.f2282i);
            mVar2.f2282i = dimension;
            if (mVar2.f2281h <= 0.0f) {
                throw new XmlPullParserException(typedArrayF.getPositionDescription() + "<vector> tag requires width > 0");
            }
            if (dimension > 0.0f) {
                float alpha = mVar2.getAlpha();
                if (b.c(xmlPullParser, "alpha")) {
                    alpha = typedArrayF.getFloat(4, alpha);
                }
                mVar2.setAlpha(alpha);
                String string = typedArrayF.getString(0);
                if (string != null) {
                    mVar2.f2286m = string;
                    mVar2.f2288o.put(string, mVar2);
                }
                typedArrayF.recycle();
                nVar.f2289a = getChangingConfigurations();
                nVar.f2296k = true;
                n nVar3 = this.b;
                m mVar3 = nVar3.b;
                ArrayDeque arrayDeque = new ArrayDeque();
                arrayDeque.push(mVar3.g);
                int eventType = xmlPullParser.getEventType();
                int depth = xmlPullParser.getDepth() + 1;
                boolean z6 = true;
                while (eventType != i7 && (xmlPullParser.getDepth() >= depth || eventType != i6)) {
                    if (eventType == 2) {
                        String name = xmlPullParser.getName();
                        j jVar = (j) arrayDeque.peek();
                        boolean zEquals = "path".equals(name);
                        i2 = depth;
                        f fVar = mVar3.f2288o;
                        if (zEquals) {
                            i iVar = new i();
                            iVar.f2258e = 0.0f;
                            iVar.g = 1.0f;
                            iVar.f2259h = 1.0f;
                            iVar.f2260i = 0.0f;
                            iVar.f2261j = 1.0f;
                            iVar.f2262k = 0.0f;
                            Paint.Cap cap2 = Paint.Cap.BUTT;
                            iVar.f2263l = cap2;
                            Paint.Join join3 = Paint.Join.MITER;
                            iVar.f2264m = join3;
                            mVar = mVar3;
                            iVar.f2265n = 4.0f;
                            TypedArray typedArrayF2 = b.f(resources, theme, attributeSet, a.f2244c);
                            if (b.c(xmlPullParser, "pathData")) {
                                String string2 = typedArrayF2.getString(0);
                                if (string2 != null) {
                                    iVar.b = string2;
                                }
                                String string3 = typedArrayF2.getString(2);
                                if (string3 != null) {
                                    iVar.f2274a = a.y(string3);
                                }
                                iVar.f = b.b(typedArrayF2, xmlPullParser, theme, "fillColor", 1);
                                float f3 = iVar.f2259h;
                                if (b.c(xmlPullParser, "fillAlpha")) {
                                    f3 = typedArrayF2.getFloat(12, f3);
                                }
                                iVar.f2259h = f3;
                                int i9 = !b.c(xmlPullParser, "strokeLineCap") ? -1 : typedArrayF2.getInt(8, -1);
                                Paint.Cap cap3 = iVar.f2263l;
                                if (i9 != 0) {
                                    join = join3;
                                    if (i9 != 1) {
                                        cap = i9 != 2 ? cap3 : Paint.Cap.SQUARE;
                                    } else {
                                        cap = Paint.Cap.ROUND;
                                    }
                                } else {
                                    join = join3;
                                    cap = cap2;
                                }
                                iVar.f2263l = cap;
                                int i10 = !b.c(xmlPullParser, "strokeLineJoin") ? -1 : typedArrayF2.getInt(9, -1);
                                Paint.Join join4 = iVar.f2264m;
                                if (i10 == 0) {
                                    join2 = join;
                                } else if (i10 != 1) {
                                    join2 = i10 != 2 ? join4 : Paint.Join.BEVEL;
                                } else {
                                    join2 = Paint.Join.ROUND;
                                }
                                iVar.f2264m = join2;
                                float f4 = iVar.f2265n;
                                if (b.c(xmlPullParser, "strokeMiterLimit")) {
                                    f4 = typedArrayF2.getFloat(10, f4);
                                }
                                iVar.f2265n = f4;
                                iVar.f2257d = b.b(typedArrayF2, xmlPullParser, theme, "strokeColor", 3);
                                float f5 = iVar.g;
                                if (b.c(xmlPullParser, "strokeAlpha")) {
                                    f5 = typedArrayF2.getFloat(11, f5);
                                }
                                iVar.g = f5;
                                float f6 = iVar.f2258e;
                                if (b.c(xmlPullParser, "strokeWidth")) {
                                    f6 = typedArrayF2.getFloat(4, f6);
                                }
                                iVar.f2258e = f6;
                                float f7 = iVar.f2261j;
                                if (b.c(xmlPullParser, "trimPathEnd")) {
                                    f7 = typedArrayF2.getFloat(6, f7);
                                }
                                iVar.f2261j = f7;
                                float f8 = iVar.f2262k;
                                if (b.c(xmlPullParser, "trimPathOffset")) {
                                    f8 = typedArrayF2.getFloat(7, f8);
                                }
                                iVar.f2262k = f8;
                                float f9 = iVar.f2260i;
                                if (b.c(xmlPullParser, "trimPathStart")) {
                                    f9 = typedArrayF2.getFloat(5, f9);
                                }
                                iVar.f2260i = f9;
                                int i11 = iVar.f2275c;
                                if (b.c(xmlPullParser, "fillType")) {
                                    i11 = typedArrayF2.getInt(13, i11);
                                }
                                iVar.f2275c = i11;
                            }
                            typedArrayF2.recycle();
                            jVar.b.add(iVar);
                            if (iVar.getPathName() != null) {
                                fVar.put(iVar.getPathName(), iVar);
                            }
                            nVar3.f2289a = nVar3.f2289a;
                            z3 = false;
                            i3 = 1;
                            z6 = false;
                        } else {
                            mVar = mVar3;
                            if ("clip-path".equals(name)) {
                                h hVar = new h();
                                if (b.c(xmlPullParser, "pathData")) {
                                    TypedArray typedArrayF3 = b.f(resources, theme, attributeSet, a.f2245d);
                                    String string4 = typedArrayF3.getString(0);
                                    if (string4 != null) {
                                        hVar.b = string4;
                                    }
                                    String string5 = typedArrayF3.getString(1);
                                    if (string5 != null) {
                                        hVar.f2274a = a.y(string5);
                                    }
                                    hVar.f2275c = !b.c(xmlPullParser, "fillType") ? 0 : typedArrayF3.getInt(2, 0);
                                    typedArrayF3.recycle();
                                }
                                jVar.b.add(hVar);
                                if (hVar.getPathName() != null) {
                                    fVar.put(hVar.getPathName(), hVar);
                                }
                                nVar3.f2289a = nVar3.f2289a;
                            } else if ("group".equals(name)) {
                                j jVar2 = new j();
                                TypedArray typedArrayF4 = b.f(resources, theme, attributeSet, a.b);
                                float f10 = jVar2.f2267c;
                                if (b.c(xmlPullParser, "rotation")) {
                                    f10 = typedArrayF4.getFloat(5, f10);
                                }
                                jVar2.f2267c = f10;
                                i3 = 1;
                                jVar2.f2268d = typedArrayF4.getFloat(1, jVar2.f2268d);
                                jVar2.f2269e = typedArrayF4.getFloat(2, jVar2.f2269e);
                                float f11 = jVar2.f;
                                if (b.c(xmlPullParser, "scaleX")) {
                                    f11 = typedArrayF4.getFloat(3, f11);
                                }
                                jVar2.f = f11;
                                float f12 = jVar2.g;
                                if (b.c(xmlPullParser, "scaleY")) {
                                    f12 = typedArrayF4.getFloat(4, f12);
                                }
                                jVar2.g = f12;
                                float f13 = jVar2.f2270h;
                                if (b.c(xmlPullParser, "translateX")) {
                                    f13 = typedArrayF4.getFloat(6, f13);
                                }
                                jVar2.f2270h = f13;
                                float f14 = jVar2.f2271i;
                                if (b.c(xmlPullParser, "translateY")) {
                                    f14 = typedArrayF4.getFloat(7, f14);
                                }
                                jVar2.f2271i = f14;
                                z3 = false;
                                String string6 = typedArrayF4.getString(0);
                                if (string6 != null) {
                                    jVar2.f2273k = string6;
                                }
                                jVar2.c();
                                typedArrayF4.recycle();
                                jVar.b.add(jVar2);
                                arrayDeque.push(jVar2);
                                if (jVar2.getGroupName() != null) {
                                    fVar.put(jVar2.getGroupName(), jVar2);
                                }
                                nVar3.f2289a = nVar3.f2289a;
                            }
                            z3 = false;
                            i3 = 1;
                        }
                        z2 = z3;
                        i4 = 3;
                    } else {
                        mVar = mVar3;
                        i2 = depth;
                        i3 = i7;
                        z2 = z4;
                        i4 = 3;
                        if (eventType == 3 && "group".equals(xmlPullParser.getName())) {
                            arrayDeque.pop();
                        }
                    }
                    eventType = xmlPullParser.next();
                    i6 = i4;
                    z4 = z2;
                    i7 = i3;
                    depth = i2;
                    mVar3 = mVar;
                }
                if (!z6) {
                    this.f2300c = a(nVar.f2290c, nVar.f2291d);
                    return;
                }
                throw new XmlPullParserException("no path defined");
            }
            throw new XmlPullParserException(typedArrayF.getPositionDescription() + "<vector> tag requires height > 0");
        }
        throw new XmlPullParserException(typedArrayF.getPositionDescription() + "<vector> tag requires viewportHeight > 0");
    }

    public p(n nVar) {
        this.f = true;
        this.g = new float[9];
        this.f2303h = new Matrix();
        this.f2304i = new Rect();
        this.b = nVar;
        this.f2300c = a(nVar.f2290c, nVar.f2291d);
    }
}
