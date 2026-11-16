package p030s;

import Z.C0047n;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class g extends c {
    public i[] f;
    public i[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3014h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public f f3015i;

    @Override // p030s.c
    public final i d(boolean[] zArr) {
        int i2 = -1;
        for (int i3 = 0; i3 < this.f3014h; i3++) {
            i[] iVarArr = this.f;
            i iVar = iVarArr[i3];
            if (!zArr[iVar.b]) {
                f fVar = this.f3015i;
                fVar.g = iVar;
                int i4 = 8;
                if (i2 != -1) {
                    i iVar2 = iVarArr[i2];
                    while (i4 >= 0) {
                        float f = iVar2.f3020h[i4];
                        float f2 = fVar.g.f3020h[i4];
                        if (f2 != f) {
                            if (f2 >= f) {
                                break;
                            }
                            i2 = i3;
                            break;
                            break;
                        }
                        i4--;
                    }
                } else {
                    while (i4 >= 0) {
                        float f3 = fVar.g.f3020h[i4];
                        if (f3 > 0.0f) {
                            break;
                        }
                        if (f3 < 0.0f) {
                            i2 = i3;
                            break;
                        }
                        i4--;
                    }
                }
            }
        }
        if (i2 == -1) {
            return null;
        }
        return this.f[i2];
    }

    @Override // p030s.c
    public final void h(c cVar, boolean z2) {
        i iVar = cVar.f2996a;
        if (iVar == null) {
            return;
        }
        b bVar = cVar.f2998d;
        int iK = bVar.k();
        for (int i2 = 0; i2 < iK; i2++) {
            i iVarB = bVar.b(i2);
            float fA = bVar.a(i2);
            f fVar = this.f3015i;
            fVar.g = iVarB;
            boolean z3 = iVarB.f3016a;
            float[] fArr = iVar.f3020h;
            if (z3) {
                boolean z4 = true;
                for (int i3 = 0; i3 < 9; i3++) {
                    float[] fArr2 = fVar.g.f3020h;
                    float f = (fArr[i3] * fA) + fArr2[i3];
                    fArr2[i3] = f;
                    if (Math.abs(f) < 1.0E-4f) {
                        fVar.g.f3020h[i3] = 0.0f;
                    } else {
                        z4 = false;
                    }
                }
                if (z4) {
                    fVar.f3013h.j(fVar.g);
                }
            } else {
                for (int i4 = 0; i4 < 9; i4++) {
                    float f2 = fArr[i4];
                    if (f2 != 0.0f) {
                        float f3 = f2 * fA;
                        if (Math.abs(f3) < 1.0E-4f) {
                            f3 = 0.0f;
                        }
                        fVar.g.f3020h[i4] = f3;
                    } else {
                        fVar.g.f3020h[i4] = 0.0f;
                    }
                }
                i(iVarB);
            }
            this.b = (cVar.b * fA) + this.b;
        }
        j(iVar);
    }

    public final void i(i iVar) {
        int i2;
        int i3 = this.f3014h + 1;
        i[] iVarArr = this.f;
        if (i3 > iVarArr.length) {
            i[] iVarArr2 = (i[]) Arrays.copyOf(iVarArr, iVarArr.length * 2);
            this.f = iVarArr2;
            this.g = (i[]) Arrays.copyOf(iVarArr2, iVarArr2.length * 2);
        }
        i[] iVarArr3 = this.f;
        int i4 = this.f3014h;
        iVarArr3[i4] = iVar;
        int i5 = i4 + 1;
        this.f3014h = i5;
        if (i5 > 1 && iVarArr3[i4].b > iVar.b) {
            int i6 = 0;
            while (true) {
                i2 = this.f3014h;
                if (i6 >= i2) {
                    break;
                }
                this.g[i6] = this.f[i6];
                i6++;
            }
            Arrays.sort(this.g, 0, i2, new C0047n(1));
            for (int i7 = 0; i7 < this.f3014h; i7++) {
                this.f[i7] = this.g[i7];
            }
        }
        iVar.f3016a = true;
        iVar.a(this);
    }

    public final void j(i iVar) {
        int i2 = 0;
        while (i2 < this.f3014h) {
            if (this.f[i2] == iVar) {
                while (true) {
                    int i3 = this.f3014h;
                    if (i2 >= i3 - 1) {
                        this.f3014h = i3 - 1;
                        iVar.f3016a = false;
                        return;
                    } else {
                        i[] iVarArr = this.f;
                        int i4 = i2 + 1;
                        iVarArr[i2] = iVarArr[i4];
                        i2 = i4;
                    }
                }
            } else {
                i2++;
            }
        }
    }

    @Override // p030s.c
    public final String toString() {
        String str = " goal -> (" + this.b + ") : ";
        for (int i2 = 0; i2 < this.f3014h; i2++) {
            i iVar = this.f[i2];
            f fVar = this.f3015i;
            fVar.g = iVar;
            str = str + fVar + " ";
        }
        return str;
    }
}
