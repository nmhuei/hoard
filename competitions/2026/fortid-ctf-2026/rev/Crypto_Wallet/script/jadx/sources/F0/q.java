package F0;

import android.graphics.Matrix;
import android.graphics.Path;
import android.graphics.RectF;

/* JADX INFO: loaded from: classes.dex */
public final class q extends s {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public static final RectF f159h = new RectF();
    public final float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final float f160c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final float f161d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f162e;
    public float f;
    public float g;

    public q(float f, float f2, float f3, float f4) {
        this.b = f;
        this.f160c = f2;
        this.f161d = f3;
        this.f162e = f4;
    }

    @Override // F0.s
    public final void a(Matrix matrix, Path path) {
        Matrix matrix2 = this.f164a;
        matrix.invert(matrix2);
        path.transform(matrix2);
        RectF rectF = f159h;
        rectF.set(this.b, this.f160c, this.f161d, this.f162e);
        path.arcTo(rectF, this.f, this.g, false);
        path.transform(matrix);
    }
}
