package p030s;

import H0.n;
import X.d;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class j implements b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3025a = 16;
    public final int[] b = new int[16];

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int[] f3026c = new int[16];

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int[] f3027d = new int[16];

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float[] f3028e = new float[16];
    public int[] f = new int[16];
    public int[] g = new int[16];

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3029h = 0;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f3030i = -1;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final d f3031j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final n f3032k;

    public j(d dVar, n nVar) {
        this.f3031j = dVar;
        this.f3032k = nVar;
        clear();
    }

    @Override // p030s.b
    public final float a(int i2) {
        int i3 = this.f3029h;
        int i4 = this.f3030i;
        for (int i5 = 0; i5 < i3; i5++) {
            if (i5 == i2) {
                return this.f3028e[i4];
            }
            i4 = this.g[i4];
            if (i4 == -1) {
                return 0.0f;
            }
        }
        return 0.0f;
    }

    @Override // p030s.b
    public final i b(int i2) {
        int i3 = this.f3029h;
        if (i3 == 0) {
            return null;
        }
        int i4 = this.f3030i;
        for (int i5 = 0; i5 < i3; i5++) {
            if (i5 == i2 && i4 != -1) {
                return ((i[]) this.f3032k.f262d)[this.f3027d[i4]];
            }
            i4 = this.g[i4];
            if (i4 == -1) {
                break;
            }
        }
        return null;
    }

    @Override // p030s.b
    public final float c(i iVar) {
        int iN = n(iVar);
        if (iN != -1) {
            return this.f3028e[iN];
        }
        return 0.0f;
    }

    @Override // p030s.b
    public final void clear() {
        int i2 = this.f3029h;
        for (int i3 = 0; i3 < i2; i3++) {
            i iVarB = b(i3);
            if (iVarB != null) {
                iVarB.b(this.f3031j);
            }
        }
        for (int i4 = 0; i4 < this.f3025a; i4++) {
            this.f3027d[i4] = -1;
            this.f3026c[i4] = -1;
        }
        for (int i5 = 0; i5 < 16; i5++) {
            this.b[i5] = -1;
        }
        this.f3029h = 0;
        this.f3030i = -1;
    }

    @Override // p030s.b
    public final float d(c cVar, boolean z2) {
        float fC = c(cVar.f2996a);
        h(cVar.f2996a, z2);
        j jVar = (j) cVar.f2998d;
        int i2 = jVar.f3029h;
        int i3 = 0;
        int i4 = 0;
        while (i3 < i2) {
            int i5 = jVar.f3027d[i4];
            if (i5 != -1) {
                g(((i[]) this.f3032k.f262d)[i5], jVar.f3028e[i4] * fC, z2);
                i3++;
            }
            i4++;
        }
        return fC;
    }

    @Override // p030s.b
    public final boolean e(i iVar) {
        return n(iVar) != -1;
    }

    @Override // p030s.b
    public final void f(float f) {
        int i2 = this.f3029h;
        int i3 = this.f3030i;
        for (int i4 = 0; i4 < i2; i4++) {
            float[] fArr = this.f3028e;
            fArr[i3] = fArr[i3] / f;
            i3 = this.g[i3];
            if (i3 == -1) {
                return;
            }
        }
    }

    @Override // p030s.b
    public final void g(i iVar, float f, boolean z2) {
        if (f <= -0.001f || f >= 0.001f) {
            int iN = n(iVar);
            if (iN == -1) {
                i(iVar, f);
                return;
            }
            float[] fArr = this.f3028e;
            float f2 = fArr[iN] + f;
            fArr[iN] = f2;
            if (f2 <= -0.001f || f2 >= 0.001f) {
                return;
            }
            fArr[iN] = 0.0f;
            h(iVar, z2);
        }
    }

    @Override // p030s.b
    public final float h(i iVar, boolean z2) {
        int[] iArr;
        int i2;
        int iN = n(iVar);
        if (iN == -1) {
            return 0.0f;
        }
        int i3 = iVar.b;
        int i4 = i3 % 16;
        int[] iArr2 = this.b;
        int i5 = iArr2[i4];
        if (i5 != -1) {
            if (this.f3027d[i5] == i3) {
                int[] iArr3 = this.f3026c;
                iArr2[i4] = iArr3[i5];
                iArr3[i5] = -1;
            } else {
                while (true) {
                    iArr = this.f3026c;
                    i2 = iArr[i5];
                    if (i2 == -1 || this.f3027d[i2] == i3) {
                        break;
                    }
                    i5 = i2;
                }
                if (i2 != -1 && this.f3027d[i2] == i3) {
                    iArr[i5] = iArr[i2];
                    iArr[i2] = -1;
                }
            }
        }
        float f = this.f3028e[iN];
        if (this.f3030i == iN) {
            this.f3030i = this.g[iN];
        }
        this.f3027d[iN] = -1;
        int[] iArr4 = this.f;
        int i6 = iArr4[iN];
        if (i6 != -1) {
            int[] iArr5 = this.g;
            iArr5[i6] = iArr5[iN];
        }
        int i7 = this.g[iN];
        if (i7 != -1) {
            iArr4[i7] = iArr4[iN];
        }
        this.f3029h--;
        iVar.f3023k--;
        if (z2) {
            iVar.b(this.f3031j);
        }
        return f;
    }

    @Override // p030s.b
    public final void i(i iVar, float f) {
        if (f > -0.001f && f < 0.001f) {
            h(iVar, true);
            return;
        }
        int i2 = 0;
        if (this.f3029h == 0) {
            m(0, iVar, f);
            l(iVar, 0);
            this.f3030i = 0;
            return;
        }
        int iN = n(iVar);
        if (iN != -1) {
            this.f3028e[iN] = f;
            return;
        }
        int i3 = this.f3029h + 1;
        int i4 = this.f3025a;
        if (i3 >= i4) {
            int i5 = i4 * 2;
            this.f3027d = Arrays.copyOf(this.f3027d, i5);
            this.f3028e = Arrays.copyOf(this.f3028e, i5);
            this.f = Arrays.copyOf(this.f, i5);
            this.g = Arrays.copyOf(this.g, i5);
            this.f3026c = Arrays.copyOf(this.f3026c, i5);
            for (int i6 = this.f3025a; i6 < i5; i6++) {
                this.f3027d[i6] = -1;
                this.f3026c[i6] = -1;
            }
            this.f3025a = i5;
        }
        int i7 = this.f3029h;
        int i8 = this.f3030i;
        int i9 = -1;
        for (int i10 = 0; i10 < i7; i10++) {
            int i11 = this.f3027d[i8];
            int i12 = iVar.b;
            if (i11 == i12) {
                this.f3028e[i8] = f;
                return;
            }
            if (i11 < i12) {
                i9 = i8;
            }
            i8 = this.g[i8];
            if (i8 == -1) {
                break;
            }
        }
        while (true) {
            if (i2 >= this.f3025a) {
                i2 = -1;
                break;
            } else if (this.f3027d[i2] == -1) {
                break;
            } else {
                i2++;
            }
        }
        m(i2, iVar, f);
        if (i9 != -1) {
            this.f[i2] = i9;
            int[] iArr = this.g;
            iArr[i2] = iArr[i9];
            iArr[i9] = i2;
        } else {
            this.f[i2] = -1;
            if (this.f3029h > 0) {
                this.g[i2] = this.f3030i;
                this.f3030i = i2;
            } else {
                this.g[i2] = -1;
            }
        }
        int i13 = this.g[i2];
        if (i13 != -1) {
            this.f[i13] = i2;
        }
        l(iVar, i2);
    }

    @Override // p030s.b
    public final void j() {
        int i2 = this.f3029h;
        int i3 = this.f3030i;
        for (int i4 = 0; i4 < i2; i4++) {
            float[] fArr = this.f3028e;
            fArr[i3] = fArr[i3] * (-1.0f);
            i3 = this.g[i3];
            if (i3 == -1) {
                return;
            }
        }
    }

    @Override // p030s.b
    public final int k() {
        return this.f3029h;
    }

    public final void l(i iVar, int i2) {
        int[] iArr;
        int i3 = iVar.b % 16;
        int[] iArr2 = this.b;
        int i4 = iArr2[i3];
        if (i4 == -1) {
            iArr2[i3] = i2;
        } else {
            while (true) {
                iArr = this.f3026c;
                int i5 = iArr[i4];
                if (i5 == -1) {
                    break;
                } else {
                    i4 = i5;
                }
            }
            iArr[i4] = i2;
        }
        this.f3026c[i2] = -1;
    }

    public final void m(int i2, i iVar, float f) {
        this.f3027d[i2] = iVar.b;
        this.f3028e[i2] = f;
        this.f[i2] = -1;
        this.g[i2] = -1;
        iVar.a(this.f3031j);
        iVar.f3023k++;
        this.f3029h++;
    }

    public final int n(i iVar) {
        if (this.f3029h == 0) {
            return -1;
        }
        int i2 = iVar.b;
        int i3 = this.b[i2 % 16];
        if (i3 == -1) {
            return -1;
        }
        if (this.f3027d[i3] == i2) {
            return i3;
        }
        do {
            i3 = this.f3026c[i3];
            if (i3 == -1) {
                break;
            }
        } while (this.f3027d[i3] != i2);
        if (i3 != -1 && this.f3027d[i3] == i2) {
            return i3;
        }
        return -1;
    }

    public final String toString() {
        String strE = hashCode() + " { ";
        int i2 = this.f3029h;
        for (int i3 = 0; i3 < i2; i3++) {
            i iVarB = b(i3);
            if (iVarB != null) {
                String str = strE + iVarB + " = " + a(i3) + " ";
                int iN = n(iVarB);
                String strE2 = d.e(str, "[p: ");
                int i4 = this.f[iN];
                n nVar = this.f3032k;
                String strE3 = d.e(i4 != -1 ? strE2 + ((i[]) nVar.f262d)[this.f3027d[this.f[iN]]] : d.e(strE2, "none"), ", n: ");
                strE = d.e(this.g[iN] != -1 ? strE3 + ((i[]) nVar.f262d)[this.f3027d[this.g[iN]]] : d.e(strE3, "none"), "]");
            }
        }
        return d.e(strE, " }");
    }
}
