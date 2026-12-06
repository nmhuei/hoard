package p030s;

import H0.n;
import X.d;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class a implements b {
    public final c b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final n f2990c;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f2989a = 0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f2991d = 8;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int[] f2992e = new int[8];
    public int[] f = new int[8];
    public float[] g = new float[8];

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f2993h = -1;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f2994i = -1;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f2995j = false;

    public a(c cVar, n nVar) {
        this.b = cVar;
        this.f2990c = nVar;
    }

    @Override // p030s.b
    public final float a(int i2) {
        int i3 = this.f2993h;
        for (int i4 = 0; i3 != -1 && i4 < this.f2989a; i4++) {
            if (i4 == i2) {
                return this.g[i3];
            }
            i3 = this.f[i3];
        }
        return 0.0f;
    }

    @Override // p030s.b
    public final i b(int i2) {
        int i3 = this.f2993h;
        for (int i4 = 0; i3 != -1 && i4 < this.f2989a; i4++) {
            if (i4 == i2) {
                return ((i[]) this.f2990c.f262d)[this.f2992e[i3]];
            }
            i3 = this.f[i3];
        }
        return null;
    }

    @Override // p030s.b
    public final float c(i iVar) {
        int i2 = this.f2993h;
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            if (this.f2992e[i2] == iVar.b) {
                return this.g[i2];
            }
            i2 = this.f[i2];
        }
        return 0.0f;
    }

    @Override // p030s.b
    public final void clear() {
        int i2 = this.f2993h;
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            i iVar = ((i[]) this.f2990c.f262d)[this.f2992e[i2]];
            if (iVar != null) {
                iVar.b(this.b);
            }
            i2 = this.f[i2];
        }
        this.f2993h = -1;
        this.f2994i = -1;
        this.f2995j = false;
        this.f2989a = 0;
    }

    @Override // p030s.b
    public final float d(c cVar, boolean z2) {
        float fC = c(cVar.f2996a);
        h(cVar.f2996a, z2);
        b bVar = cVar.f2998d;
        int iK = bVar.k();
        for (int i2 = 0; i2 < iK; i2++) {
            i iVarB = bVar.b(i2);
            g(iVarB, bVar.c(iVarB) * fC, z2);
        }
        return fC;
    }

    @Override // p030s.b
    public final boolean e(i iVar) {
        int i2 = this.f2993h;
        if (i2 == -1) {
            return false;
        }
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            if (this.f2992e[i2] == iVar.b) {
                return true;
            }
            i2 = this.f[i2];
        }
        return false;
    }

    @Override // p030s.b
    public final void f(float f) {
        int i2 = this.f2993h;
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            float[] fArr = this.g;
            fArr[i2] = fArr[i2] / f;
            i2 = this.f[i2];
        }
    }

    @Override // p030s.b
    public final void g(i iVar, float f, boolean z2) {
        if (f <= -0.001f || f >= 0.001f) {
            int i2 = this.f2993h;
            c cVar = this.b;
            if (i2 == -1) {
                this.f2993h = 0;
                this.g[0] = f;
                this.f2992e[0] = iVar.b;
                this.f[0] = -1;
                iVar.f3023k++;
                iVar.a(cVar);
                this.f2989a++;
                if (this.f2995j) {
                    return;
                }
                int i3 = this.f2994i + 1;
                this.f2994i = i3;
                int[] iArr = this.f2992e;
                if (i3 >= iArr.length) {
                    this.f2995j = true;
                    this.f2994i = iArr.length - 1;
                    return;
                }
                return;
            }
            int i4 = -1;
            for (int i5 = 0; i2 != -1 && i5 < this.f2989a; i5++) {
                int i6 = this.f2992e[i2];
                int i7 = iVar.b;
                if (i6 == i7) {
                    float[] fArr = this.g;
                    float f2 = fArr[i2] + f;
                    if (f2 > -0.001f && f2 < 0.001f) {
                        f2 = 0.0f;
                    }
                    fArr[i2] = f2;
                    if (f2 == 0.0f) {
                        if (i2 == this.f2993h) {
                            this.f2993h = this.f[i2];
                        } else {
                            int[] iArr2 = this.f;
                            iArr2[i4] = iArr2[i2];
                        }
                        if (z2) {
                            iVar.b(cVar);
                        }
                        if (this.f2995j) {
                            this.f2994i = i2;
                        }
                        iVar.f3023k--;
                        this.f2989a--;
                        return;
                    }
                    return;
                }
                if (i6 < i7) {
                    i4 = i2;
                }
                i2 = this.f[i2];
            }
            int length = this.f2994i;
            int i8 = length + 1;
            if (this.f2995j) {
                int[] iArr3 = this.f2992e;
                if (iArr3[length] != -1) {
                    length = iArr3.length;
                }
            } else {
                length = i8;
            }
            int[] iArr4 = this.f2992e;
            if (length >= iArr4.length && this.f2989a < iArr4.length) {
                int i9 = 0;
                while (true) {
                    int[] iArr5 = this.f2992e;
                    if (i9 >= iArr5.length) {
                        break;
                    }
                    if (iArr5[i9] == -1) {
                        length = i9;
                        break;
                    }
                    i9++;
                }
            }
            int[] iArr6 = this.f2992e;
            if (length >= iArr6.length) {
                length = iArr6.length;
                int i10 = this.f2991d * 2;
                this.f2991d = i10;
                this.f2995j = false;
                this.f2994i = length - 1;
                this.g = Arrays.copyOf(this.g, i10);
                this.f2992e = Arrays.copyOf(this.f2992e, this.f2991d);
                this.f = Arrays.copyOf(this.f, this.f2991d);
            }
            this.f2992e[length] = iVar.b;
            this.g[length] = f;
            if (i4 != -1) {
                int[] iArr7 = this.f;
                iArr7[length] = iArr7[i4];
                iArr7[i4] = length;
            } else {
                this.f[length] = this.f2993h;
                this.f2993h = length;
            }
            iVar.f3023k++;
            iVar.a(cVar);
            this.f2989a++;
            if (!this.f2995j) {
                this.f2994i++;
            }
            int i11 = this.f2994i;
            int[] iArr8 = this.f2992e;
            if (i11 >= iArr8.length) {
                this.f2995j = true;
                this.f2994i = iArr8.length - 1;
            }
        }
    }

    @Override // p030s.b
    public final float h(i iVar, boolean z2) {
        int i2 = this.f2993h;
        if (i2 == -1) {
            return 0.0f;
        }
        int i3 = 0;
        int i4 = -1;
        while (i2 != -1 && i3 < this.f2989a) {
            if (this.f2992e[i2] == iVar.b) {
                if (i2 == this.f2993h) {
                    this.f2993h = this.f[i2];
                } else {
                    int[] iArr = this.f;
                    iArr[i4] = iArr[i2];
                }
                if (z2) {
                    iVar.b(this.b);
                }
                iVar.f3023k--;
                this.f2989a--;
                this.f2992e[i2] = -1;
                if (this.f2995j) {
                    this.f2994i = i2;
                }
                return this.g[i2];
            }
            i3++;
            i4 = i2;
            i2 = this.f[i2];
        }
        return 0.0f;
    }

    @Override // p030s.b
    public final void i(i iVar, float f) {
        if (f == 0.0f) {
            h(iVar, true);
            return;
        }
        int i2 = this.f2993h;
        c cVar = this.b;
        if (i2 == -1) {
            this.f2993h = 0;
            this.g[0] = f;
            this.f2992e[0] = iVar.b;
            this.f[0] = -1;
            iVar.f3023k++;
            iVar.a(cVar);
            this.f2989a++;
            if (this.f2995j) {
                return;
            }
            int i3 = this.f2994i + 1;
            this.f2994i = i3;
            int[] iArr = this.f2992e;
            if (i3 >= iArr.length) {
                this.f2995j = true;
                this.f2994i = iArr.length - 1;
                return;
            }
            return;
        }
        int i4 = -1;
        for (int i5 = 0; i2 != -1 && i5 < this.f2989a; i5++) {
            int i6 = this.f2992e[i2];
            int i7 = iVar.b;
            if (i6 == i7) {
                this.g[i2] = f;
                return;
            }
            if (i6 < i7) {
                i4 = i2;
            }
            i2 = this.f[i2];
        }
        int length = this.f2994i;
        int i8 = length + 1;
        if (this.f2995j) {
            int[] iArr2 = this.f2992e;
            if (iArr2[length] != -1) {
                length = iArr2.length;
            }
        } else {
            length = i8;
        }
        int[] iArr3 = this.f2992e;
        if (length >= iArr3.length && this.f2989a < iArr3.length) {
            int i9 = 0;
            while (true) {
                int[] iArr4 = this.f2992e;
                if (i9 >= iArr4.length) {
                    break;
                }
                if (iArr4[i9] == -1) {
                    length = i9;
                    break;
                }
                i9++;
            }
        }
        int[] iArr5 = this.f2992e;
        if (length >= iArr5.length) {
            length = iArr5.length;
            int i10 = this.f2991d * 2;
            this.f2991d = i10;
            this.f2995j = false;
            this.f2994i = length - 1;
            this.g = Arrays.copyOf(this.g, i10);
            this.f2992e = Arrays.copyOf(this.f2992e, this.f2991d);
            this.f = Arrays.copyOf(this.f, this.f2991d);
        }
        this.f2992e[length] = iVar.b;
        this.g[length] = f;
        if (i4 != -1) {
            int[] iArr6 = this.f;
            iArr6[length] = iArr6[i4];
            iArr6[i4] = length;
        } else {
            this.f[length] = this.f2993h;
            this.f2993h = length;
        }
        iVar.f3023k++;
        iVar.a(cVar);
        int i11 = this.f2989a + 1;
        this.f2989a = i11;
        if (!this.f2995j) {
            this.f2994i++;
        }
        int[] iArr7 = this.f2992e;
        if (i11 >= iArr7.length) {
            this.f2995j = true;
        }
        if (this.f2994i >= iArr7.length) {
            this.f2995j = true;
            this.f2994i = iArr7.length - 1;
        }
    }

    @Override // p030s.b
    public final void j() {
        int i2 = this.f2993h;
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            float[] fArr = this.g;
            fArr[i2] = fArr[i2] * (-1.0f);
            i2 = this.f[i2];
        }
    }

    @Override // p030s.b
    public final int k() {
        return this.f2989a;
    }

    public final String toString() {
        int i2 = this.f2993h;
        String str = "";
        for (int i3 = 0; i2 != -1 && i3 < this.f2989a; i3++) {
            str = (d.e(str, " -> ") + this.g[i2] + " : ") + ((i[]) this.f2990c.f262d)[this.f2992e[i2]];
            i2 = this.f[i2];
        }
        return str;
    }
}
