package p005d0;

import android.graphics.Matrix;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class D extends C {
    @Override // P.e
    public final void U(View view, float f) {
        view.setTransitionAlpha(f);
    }

    @Override // p005d0.C, P.e
    public final void V(View view, int i2) {
        view.setTransitionVisibility(i2);
    }

    @Override // p005d0.C
    public final void Z(View view, int i2, int i3, int i4, int i5) {
        view.setLeftTopRightBottom(i2, i3, i4, i5);
    }

    @Override // p005d0.C
    public final void a0(View view, Matrix matrix) {
        view.transformMatrixToGlobal(matrix);
    }

    @Override // p005d0.C
    public final void b0(View view, Matrix matrix) {
        view.transformMatrixToLocal(matrix);
    }

    @Override // P.e
    public final float w(View view) {
        return view.getTransitionAlpha();
    }
}
