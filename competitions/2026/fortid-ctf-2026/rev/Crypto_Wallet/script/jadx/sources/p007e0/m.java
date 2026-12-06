package p007e0;

import B.d;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.PathMeasure;
import android.graphics.PorterDuff;
import android.graphics.Shader;
import java.util.ArrayList;
import p023o.f;

/* JADX INFO: loaded from: classes.dex */
public final class m {

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public static final Matrix f2276p = new Matrix();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Path f2277a;
    public final Path b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Matrix f2278c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Paint f2279d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public Paint f2280e;
    public PathMeasure f;
    public final j g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public float f2281h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public float f2282i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public float f2283j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public float f2284k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f2285l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public String f2286m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public Boolean f2287n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final f f2288o;

    public m() {
        this.f2278c = new Matrix();
        this.f2281h = 0.0f;
        this.f2282i = 0.0f;
        this.f2283j = 0.0f;
        this.f2284k = 0.0f;
        this.f2285l = 255;
        this.f2286m = null;
        this.f2287n = null;
        this.f2288o = new f(0);
        this.g = new j();
        this.f2277a = new Path();
        this.b = new Path();
    }

    /* JADX WARN: Code duplicated, block: B:46:0x0139  */
    /* JADX WARN: Code duplicated, block: B:50:0x0146  */
    /* JADX WARN: Code duplicated, block: B:52:0x014a  */
    /* JADX WARN: Code duplicated, block: B:55:0x015f  */
    /* JADX WARN: Code duplicated, block: B:56:0x0170  */
    /* JADX WARN: Code duplicated, block: B:59:0x0191  */
    /* JADX WARN: Code duplicated, block: B:60:0x0194  */
    /* JADX WARN: Code duplicated, block: B:67:0x01a9  */
    /* JADX WARN: Code duplicated, block: B:69:0x01ad  */
    /* JADX WARN: Code duplicated, block: B:72:0x01c0  */
    /* JADX WARN: Code duplicated, block: B:75:0x01c7  */
    /* JADX WARN: Code duplicated, block: B:78:0x01d5  */
    /* JADX WARN: Code duplicated, block: B:79:0x01e6  */
    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r11v0 */
    /* JADX WARN: Type inference failed for: r11v1, types: [boolean] */
    /* JADX WARN: Type inference failed for: r11v18 */
    /* JADX WARN: Type inference failed for: r5v13 */
    /* JADX WARN: Type inference failed for: r5v14 */
    /* JADX WARN: Type inference failed for: r5v25 */
    /* JADX WARN: Type inference failed for: r9v8, types: [android.graphics.PathMeasure] */
    public final void a(j jVar, Matrix matrix, Canvas canvas, int i2, int i3) {
        int i4;
        float f;
        float f2;
        d dVar;
        ?? r5;
        d dVar2;
        Paint paint;
        Paint.Join join;
        Paint.Cap cap;
        Shader shader;
        Paint paint2;
        Shader shader2;
        Path.FillType fillType;
        int i5 = 1;
        jVar.f2266a.set(matrix);
        Matrix matrix2 = jVar.f2266a;
        matrix2.preConcat(jVar.f2272j);
        canvas.save();
        ?? r11 = 0;
        int i6 = 0;
        while (true) {
            ArrayList arrayList = jVar.b;
            if (i6 >= arrayList.size()) {
                canvas.restore();
                return;
            }
            k kVar = (k) arrayList.get(i6);
            if (kVar instanceof j) {
                a((j) kVar, matrix2, canvas, i2, i3);
                i4 = i5;
            } else if (kVar instanceof l) {
                l lVar = (l) kVar;
                float f3 = i2 / this.f2283j;
                float f4 = i3 / this.f2284k;
                float fMin = Math.min(f3, f4);
                Matrix matrix3 = this.f2278c;
                matrix3.set(matrix2);
                matrix3.postScale(f3, f4);
                float[] fArr = {0.0f, 1.0f, 1.0f, 0.0f};
                matrix2.mapVectors(fArr);
                float fHypot = (float) Math.hypot(fArr[r11], fArr[i5]);
                float fHypot2 = (float) Math.hypot(fArr[2], fArr[3]);
                float f5 = (fArr[r11] * fArr[3]) - (fArr[1] * fArr[2]);
                float fMax = Math.max(fHypot, fHypot2);
                float fAbs = fMax > 0.0f ? Math.abs(f5) / fMax : 0.0f;
                if (fAbs != 0.0f) {
                    lVar.getClass();
                    Path path = this.f2277a;
                    path.reset();
                    C.f[] fVarArr = lVar.f2274a;
                    if (fVarArr != null) {
                        C.f.b(fVarArr, path);
                    }
                    Path path2 = this.b;
                    path2.reset();
                    if (lVar instanceof h) {
                        path2.setFillType(lVar.f2275c == 0 ? Path.FillType.WINDING : Path.FillType.EVEN_ODD);
                        path2.addPath(path, matrix3);
                        canvas.clipPath(path2);
                    } else {
                        i iVar = (i) lVar;
                        float f6 = iVar.f2260i;
                        if (f6 == 0.0f) {
                            f = 1.0f;
                            if (iVar.f2261j != 1.0f) {
                            }
                            path2.addPath(path, matrix3);
                            dVar = iVar.f;
                            if (((Shader) dVar.b) != null && dVar.f12a == 0) {
                                r5 = r11;
                            } else {
                                r5 = 1;
                            }
                            if (r5 != 0) {
                                if (this.f2280e == null) {
                                    Paint paint3 = new Paint(1);
                                    this.f2280e = paint3;
                                    paint3.setStyle(Paint.Style.FILL);
                                }
                                paint2 = this.f2280e;
                                shader2 = (Shader) dVar.b;
                                if (shader2 != null) {
                                    shader2.setLocalMatrix(matrix3);
                                    paint2.setShader(shader2);
                                    paint2.setAlpha(Math.round(iVar.f2259h * 255.0f));
                                } else {
                                    paint2.setShader(null);
                                    paint2.setAlpha(255);
                                    int i7 = dVar.f12a;
                                    float f7 = iVar.f2259h;
                                    PorterDuff.Mode mode = p.f2299j;
                                    paint2.setColor((i7 & 16777215) | (((int) (Color.alpha(i7) * f7)) << 24));
                                }
                                paint2.setColorFilter(null);
                                if (iVar.f2275c == 0) {
                                    fillType = Path.FillType.WINDING;
                                } else {
                                    fillType = Path.FillType.EVEN_ODD;
                                }
                                path2.setFillType(fillType);
                                canvas.drawPath(path2, paint2);
                            }
                            dVar2 = iVar.f2257d;
                            if (((Shader) dVar2.b) == null || dVar2.f12a != 0) {
                                if (this.f2279d == null) {
                                    Paint paint4 = new Paint(1);
                                    this.f2279d = paint4;
                                    paint4.setStyle(Paint.Style.STROKE);
                                }
                                paint = this.f2279d;
                                join = iVar.f2264m;
                                if (join != null) {
                                    paint.setStrokeJoin(join);
                                }
                                cap = iVar.f2263l;
                                if (cap != null) {
                                    paint.setStrokeCap(cap);
                                }
                                paint.setStrokeMiter(iVar.f2265n);
                                shader = (Shader) dVar2.b;
                                if (shader != null) {
                                    shader.setLocalMatrix(matrix3);
                                    paint.setShader(shader);
                                    paint.setAlpha(Math.round(iVar.g * 255.0f));
                                } else {
                                    paint.setShader(null);
                                    paint.setAlpha(255);
                                    int i8 = dVar2.f12a;
                                    float f8 = iVar.g;
                                    PorterDuff.Mode mode2 = p.f2299j;
                                    paint.setColor((i8 & 16777215) | (((int) (Color.alpha(i8) * f8)) << 24));
                                }
                                paint.setColorFilter(null);
                                paint.setStrokeWidth(iVar.f2258e * fAbs * fMin);
                                canvas.drawPath(path2, paint);
                            }
                        } else {
                            f = 1.0f;
                        }
                        float f9 = iVar.f2262k;
                        float f10 = (f6 + f9) % f;
                        float f11 = (iVar.f2261j + f9) % f;
                        if (this.f == null) {
                            this.f = new PathMeasure();
                        }
                        this.f.setPath(path, r11);
                        float length = this.f.getLength();
                        float f12 = f10 * length;
                        float f13 = f11 * length;
                        path.reset();
                        if (f12 > f13) {
                            this.f.getSegment(f12, length, path, true);
                            f2 = 0.0f;
                            this.f.getSegment(0.0f, f13, path, true);
                        } else {
                            f2 = 0.0f;
                            this.f.getSegment(f12, f13, path, true);
                        }
                        path.rLineTo(f2, f2);
                        path2.addPath(path, matrix3);
                        dVar = iVar.f;
                        if (((Shader) dVar.b) != null) {
                            r5 = 1;
                        } else {
                            r5 = r11;
                        }
                        if (r5 != 0) {
                            if (this.f2280e == null) {
                                Paint paint5 = new Paint(1);
                                this.f2280e = paint5;
                                paint5.setStyle(Paint.Style.FILL);
                            }
                            paint2 = this.f2280e;
                            shader2 = (Shader) dVar.b;
                            if (shader2 != null) {
                                shader2.setLocalMatrix(matrix3);
                                paint2.setShader(shader2);
                                paint2.setAlpha(Math.round(iVar.f2259h * 255.0f));
                            } else {
                                paint2.setShader(null);
                                paint2.setAlpha(255);
                                int i9 = dVar.f12a;
                                float f14 = iVar.f2259h;
                                PorterDuff.Mode mode3 = p.f2299j;
                                paint2.setColor((i9 & 16777215) | (((int) (Color.alpha(i9) * f14)) << 24));
                            }
                            paint2.setColorFilter(null);
                            if (iVar.f2275c == 0) {
                                fillType = Path.FillType.WINDING;
                            } else {
                                fillType = Path.FillType.EVEN_ODD;
                            }
                            path2.setFillType(fillType);
                            canvas.drawPath(path2, paint2);
                        }
                        dVar2 = iVar.f2257d;
                        if (((Shader) dVar2.b) == null) {
                            if (this.f2279d == null) {
                                Paint paint6 = new Paint(1);
                                this.f2279d = paint6;
                                paint6.setStyle(Paint.Style.STROKE);
                            }
                            paint = this.f2279d;
                            join = iVar.f2264m;
                            if (join != null) {
                                paint.setStrokeJoin(join);
                            }
                            cap = iVar.f2263l;
                            if (cap != null) {
                                paint.setStrokeCap(cap);
                            }
                            paint.setStrokeMiter(iVar.f2265n);
                            shader = (Shader) dVar2.b;
                            if (shader != null) {
                                shader.setLocalMatrix(matrix3);
                                paint.setShader(shader);
                                paint.setAlpha(Math.round(iVar.g * 255.0f));
                            } else {
                                paint.setShader(null);
                                paint.setAlpha(255);
                                int i10 = dVar2.f12a;
                                float f15 = iVar.g;
                                PorterDuff.Mode mode4 = p.f2299j;
                                paint.setColor((i10 & 16777215) | (((int) (Color.alpha(i10) * f15)) << 24));
                            }
                            paint.setColorFilter(null);
                            paint.setStrokeWidth(iVar.f2258e * fAbs * fMin);
                            canvas.drawPath(path2, paint);
                        } else {
                            if (this.f2279d == null) {
                                Paint paint7 = new Paint(1);
                                this.f2279d = paint7;
                                paint7.setStyle(Paint.Style.STROKE);
                            }
                            paint = this.f2279d;
                            join = iVar.f2264m;
                            if (join != null) {
                                paint.setStrokeJoin(join);
                            }
                            cap = iVar.f2263l;
                            if (cap != null) {
                                paint.setStrokeCap(cap);
                            }
                            paint.setStrokeMiter(iVar.f2265n);
                            shader = (Shader) dVar2.b;
                            if (shader != null) {
                                shader.setLocalMatrix(matrix3);
                                paint.setShader(shader);
                                paint.setAlpha(Math.round(iVar.g * 255.0f));
                            } else {
                                paint.setShader(null);
                                paint.setAlpha(255);
                                int i11 = dVar2.f12a;
                                float f16 = iVar.g;
                                PorterDuff.Mode mode5 = p.f2299j;
                                paint.setColor((i11 & 16777215) | (((int) (Color.alpha(i11) * f16)) << 24));
                            }
                            paint.setColorFilter(null);
                            paint.setStrokeWidth(iVar.f2258e * fAbs * fMin);
                            canvas.drawPath(path2, paint);
                        }
                    }
                }
                i4 = 1;
            } else {
                i4 = i5;
            }
            i6 += i4;
            i5 = i4;
            matrix2 = matrix2;
            r11 = 0;
        }
    }

    public float getAlpha() {
        return getRootAlpha() / 255.0f;
    }

    public int getRootAlpha() {
        return this.f2285l;
    }

    public void setAlpha(float f) {
        setRootAlpha((int) (f * 255.0f));
    }

    public void setRootAlpha(int i2) {
        this.f2285l = i2;
    }

    public m(m mVar) {
        this.f2278c = new Matrix();
        this.f2281h = 0.0f;
        this.f2282i = 0.0f;
        this.f2283j = 0.0f;
        this.f2284k = 0.0f;
        this.f2285l = 255;
        this.f2286m = null;
        this.f2287n = null;
        f fVar = new f(0);
        this.f2288o = fVar;
        this.g = new j(mVar.g, fVar);
        this.f2277a = new Path(mVar.f2277a);
        this.b = new Path(mVar.b);
        this.f2281h = mVar.f2281h;
        this.f2282i = mVar.f2282i;
        this.f2283j = mVar.f2283j;
        this.f2284k = mVar.f2284k;
        this.f2285l = mVar.f2285l;
        this.f2286m = mVar.f2286m;
        String str = mVar.f2286m;
        if (str != null) {
            fVar.put(str, this);
        }
        this.f2287n = mVar.f2287n;
    }
}
