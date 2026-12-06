package F0;

import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;

/* JADX INFO: loaded from: classes.dex */
public final class p extends t {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final r f156c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final float f157d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f158e;

    public p(r rVar, float f, float f2) {
        this.f156c = rVar;
        this.f157d = f;
        this.f158e = f2;
    }

    @Override // F0.t
    public final void a(Matrix matrix, E0.a aVar, int i2, Canvas canvas) {
        r rVar = this.f156c;
        float f = rVar.f163c;
        float f2 = this.f158e;
        float f3 = rVar.b;
        float f4 = this.f157d;
        RectF rectF = new RectF(0.0f, 0.0f, (float) Math.hypot(f - f2, f3 - f4), 0.0f);
        Matrix matrix2 = this.f165a;
        matrix2.set(matrix);
        matrix2.preTranslate(f4, f2);
        matrix2.preRotate(b());
        aVar.getClass();
        rectF.bottom += i2;
        rectF.offset(0.0f, -i2);
        int[] iArr = E0.a.f79i;
        iArr[0] = aVar.f;
        iArr[1] = aVar.f86e;
        iArr[2] = aVar.f85d;
        Paint paint = aVar.f84c;
        float f5 = rectF.left;
        paint.setShader(new LinearGradient(f5, rectF.top, f5, rectF.bottom, iArr, E0.a.f80j, Shader.TileMode.CLAMP));
        canvas.save();
        canvas.concat(matrix2);
        canvas.drawRect(rectF, paint);
        canvas.restore();
    }

    public final float b() {
        r rVar = this.f156c;
        return (float) Math.toDegrees(Math.atan((rVar.f163c - this.f158e) / (rVar.b - this.f157d)));
    }
}
