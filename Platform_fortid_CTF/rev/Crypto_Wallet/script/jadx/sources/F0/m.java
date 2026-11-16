package F0;

import android.graphics.Matrix;
import android.graphics.Path;
import android.graphics.PointF;
import android.graphics.RectF;
import java.util.ArrayList;
import java.util.BitSet;

/* JADX INFO: loaded from: classes.dex */
public final class m {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final u[] f144a = new u[4];
    public final Matrix[] b = new Matrix[4];

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Matrix[] f145c = new Matrix[4];

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final PointF f146d = new PointF();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final Path f147e = new Path();
    public final Path f = new Path();
    public final u g = new u();

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final float[] f148h = new float[2];

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final float[] f149i = new float[2];

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final Path f150j = new Path();

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final Path f151k = new Path();

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final boolean f152l = true;

    public m() {
        for (int i2 = 0; i2 < 4; i2++) {
            this.f144a[i2] = new u();
            this.b[i2] = new Matrix();
            this.f145c[i2] = new Matrix();
        }
    }

    public final void a(k kVar, float f, RectF rectF, C.g gVar, Path path) {
        Matrix[] matrixArr;
        Matrix[] matrixArr2;
        u[] uVarArr;
        int i2;
        float[] fArr;
        e eVar;
        c cVar;
        A.a aVar;
        m mVar = this;
        path.rewind();
        Path path2 = mVar.f147e;
        path2.rewind();
        Path path3 = mVar.f;
        path3.rewind();
        path3.addRect(rectF, Path.Direction.CW);
        int i3 = 0;
        while (true) {
            matrixArr = mVar.f145c;
            matrixArr2 = mVar.b;
            uVarArr = mVar.f144a;
            i2 = 4;
            fArr = mVar.f148h;
            if (i3 >= 4) {
                break;
            }
            if (i3 == 1) {
                cVar = kVar.g;
            } else if (i3 != 2) {
                cVar = i3 != 3 ? kVar.f : kVar.f137e;
            } else {
                cVar = kVar.f138h;
            }
            if (i3 == 1) {
                aVar = kVar.f135c;
            } else if (i3 != 2) {
                aVar = i3 != 3 ? kVar.b : kVar.f134a;
            } else {
                aVar = kVar.f136d;
            }
            u uVar = uVarArr[i3];
            aVar.getClass();
            aVar.G(uVar, f, cVar.a(rectF));
            int i4 = i3 + 1;
            float f2 = (i4 % 4) * 90;
            matrixArr2[i3].reset();
            PointF pointF = mVar.f146d;
            if (i3 == 1) {
                pointF.set(rectF.right, rectF.bottom);
            } else if (i3 == 2) {
                pointF.set(rectF.left, rectF.bottom);
            } else if (i3 != 3) {
                pointF.set(rectF.right, rectF.top);
            } else {
                pointF.set(rectF.left, rectF.top);
            }
            matrixArr2[i3].setTranslate(pointF.x, pointF.y);
            matrixArr2[i3].preRotate(f2);
            u uVar2 = uVarArr[i3];
            fArr[0] = uVar2.b;
            fArr[1] = uVar2.f167c;
            matrixArr2[i3].mapPoints(fArr);
            matrixArr[i3].reset();
            matrixArr[i3].setTranslate(fArr[0], fArr[1]);
            matrixArr[i3].preRotate(f2);
            i3 = i4;
        }
        int i5 = 0;
        while (i5 < i2) {
            u uVar3 = uVarArr[i5];
            uVar3.getClass();
            fArr[0] = 0.0f;
            fArr[1] = uVar3.f166a;
            matrixArr2[i5].mapPoints(fArr);
            if (i5 == 0) {
                path.moveTo(fArr[0], fArr[1]);
            } else {
                path.lineTo(fArr[0], fArr[1]);
            }
            uVarArr[i5].b(matrixArr2[i5], path);
            if (gVar != null) {
                u uVar4 = uVarArr[i5];
                Matrix matrix = matrixArr2[i5];
                g gVar2 = (g) gVar.b;
                BitSet bitSet = gVar2.f107d;
                uVar4.getClass();
                bitSet.set(i5, false);
                uVar4.a(uVar4.f169e);
                gVar2.b[i5] = new n(new ArrayList(uVar4.g), new Matrix(matrix));
            }
            int i6 = i5 + 1;
            int i7 = i6 % 4;
            u uVar5 = uVarArr[i5];
            fArr[0] = uVar5.b;
            fArr[1] = uVar5.f167c;
            matrixArr2[i5].mapPoints(fArr);
            u uVar6 = uVarArr[i7];
            uVar6.getClass();
            float[] fArr2 = mVar.f149i;
            fArr2[0] = 0.0f;
            fArr2[1] = uVar6.f166a;
            matrixArr2[i7].mapPoints(fArr2);
            float fMax = Math.max(((float) Math.hypot(fArr[0] - fArr2[0], fArr[1] - fArr2[1])) - 0.001f, 0.0f);
            u uVar7 = uVarArr[i5];
            fArr[0] = uVar7.b;
            fArr[1] = uVar7.f167c;
            matrixArr2[i5].mapPoints(fArr);
            if (i5 == 1 || i5 == 3) {
                Math.abs(rectF.centerX() - fArr[0]);
            } else {
                Math.abs(rectF.centerY() - fArr[1]);
            }
            u uVar8 = mVar.g;
            uVar8.d(0.0f, 270.0f, 0.0f);
            if (i5 == 1) {
                eVar = kVar.f141k;
            } else if (i5 != 2) {
                eVar = i5 != 3 ? kVar.f140j : kVar.f139i;
            } else {
                eVar = kVar.f142l;
            }
            eVar.getClass();
            uVar8.c(fMax, 0.0f);
            Path path4 = mVar.f150j;
            path4.reset();
            uVar8.b(matrixArr[i5], path4);
            if (mVar.f152l && (mVar.b(path4, i5) || mVar.b(path4, i7))) {
                path4.op(path4, path3, Path.Op.DIFFERENCE);
                fArr[0] = 0.0f;
                fArr[1] = uVar8.f166a;
                matrixArr[i5].mapPoints(fArr);
                path2.moveTo(fArr[0], fArr[1]);
                uVar8.b(matrixArr[i5], path2);
            } else {
                uVar8.b(matrixArr[i5], path);
            }
            if (gVar != null) {
                Matrix matrix2 = matrixArr[i5];
                g gVar3 = (g) gVar.b;
                gVar3.f107d.set(i5 + 4, false);
                uVar8.a(uVar8.f169e);
                gVar3.f106c[i5] = new n(new ArrayList(uVar8.g), new Matrix(matrix2));
            }
            i2 = 4;
            mVar = this;
            i5 = i6;
        }
        path.close();
        path2.close();
        if (path2.isEmpty()) {
            return;
        }
        path.op(path2, Path.Op.UNION);
    }

    public final boolean b(Path path, int i2) {
        Path path2 = this.f151k;
        path2.reset();
        this.f144a[i2].b(this.b[i2], path2);
        RectF rectF = new RectF();
        path.computeBounds(rectF, true);
        path2.computeBounds(rectF, true);
        path.op(path2, Path.Op.INTERSECT);
        path.computeBounds(rectF, true);
        if (rectF.isEmpty()) {
            return rectF.width() > 1.0f && rectF.height() > 1.0f;
        }
        return true;
    }
}
