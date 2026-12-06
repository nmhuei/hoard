package p007e0;

import A.a;
import C.f;

/* JADX INFO: loaded from: classes.dex */
public abstract class l extends k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public f[] f2274a;
    public String b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f2275c;

    public l() {
        this.f2274a = null;
        this.f2275c = 0;
    }

    public f[] getPathData() {
        return this.f2274a;
    }

    public String getPathName() {
        return this.b;
    }

    public void setPathData(f[] fVarArr) {
        f[] fVarArr2 = this.f2274a;
        boolean z2 = false;
        if (fVarArr2 != null && fVarArr != null && fVarArr2.length == fVarArr.length) {
            int i2 = 0;
            while (true) {
                if (i2 >= fVarArr2.length) {
                    z2 = true;
                    break;
                }
                f fVar = fVarArr2[i2];
                char c2 = fVar.f49a;
                f fVar2 = fVarArr[i2];
                if (c2 != fVar2.f49a || fVar.b.length != fVar2.b.length) {
                    break;
                } else {
                    i2++;
                }
            }
        }
        if (!z2) {
            this.f2274a = a.z(fVarArr);
            return;
        }
        f[] fVarArr3 = this.f2274a;
        for (int i3 = 0; i3 < fVarArr.length; i3++) {
            fVarArr3[i3].f49a = fVarArr[i3].f49a;
            int i4 = 0;
            while (true) {
                float[] fArr = fVarArr[i3].b;
                if (i4 < fArr.length) {
                    fVarArr3[i3].b[i4] = fArr[i4];
                    i4++;
                }
            }
        }
    }

    public l(l lVar) {
        this.f2274a = null;
        this.f2275c = 0;
        this.b = lVar.b;
        this.f2274a = a.z(lVar.f2274a);
    }
}
