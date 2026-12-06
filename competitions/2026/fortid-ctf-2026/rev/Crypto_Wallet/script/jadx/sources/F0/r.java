package F0;

import android.graphics.Matrix;
import android.graphics.Path;

/* JADX INFO: loaded from: classes.dex */
public final class r extends s {
    public float b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public float f163c;

    @Override // F0.s
    public final void a(Matrix matrix, Path path) {
        Matrix matrix2 = this.f164a;
        matrix.invert(matrix2);
        path.transform(matrix2);
        path.lineTo(this.b, this.f163c);
        path.transform(matrix);
    }
}
