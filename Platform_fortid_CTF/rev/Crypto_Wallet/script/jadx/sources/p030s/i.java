package p030s;

import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class i {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f3016a;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float f3019e;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f3024l;
    public int b = -1;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f3017c = -1;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f3018d = 0;
    public boolean f = false;
    public final float[] g = new float[9];

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final float[] f3020h = new float[9];

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public c[] f3021i = new c[16];

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f3022j = 0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f3023k = 0;

    public i(int i2) {
        this.f3024l = i2;
    }

    public final void a(c cVar) {
        int i2 = 0;
        while (true) {
            int i3 = this.f3022j;
            if (i2 >= i3) {
                c[] cVarArr = this.f3021i;
                if (i3 >= cVarArr.length) {
                    this.f3021i = (c[]) Arrays.copyOf(cVarArr, cVarArr.length * 2);
                }
                c[] cVarArr2 = this.f3021i;
                int i4 = this.f3022j;
                cVarArr2[i4] = cVar;
                this.f3022j = i4 + 1;
                return;
            }
            if (this.f3021i[i2] == cVar) {
                return;
            } else {
                i2++;
            }
        }
    }

    public final void b(c cVar) {
        int i2 = this.f3022j;
        int i3 = 0;
        while (i3 < i2) {
            if (this.f3021i[i3] == cVar) {
                while (i3 < i2 - 1) {
                    c[] cVarArr = this.f3021i;
                    int i4 = i3 + 1;
                    cVarArr[i3] = cVarArr[i4];
                    i3 = i4;
                }
                this.f3022j--;
                return;
            }
            i3++;
        }
    }

    public final void c() {
        this.f3024l = 5;
        this.f3018d = 0;
        this.b = -1;
        this.f3017c = -1;
        this.f3019e = 0.0f;
        this.f = false;
        int i2 = this.f3022j;
        for (int i3 = 0; i3 < i2; i3++) {
            this.f3021i[i3] = null;
        }
        this.f3022j = 0;
        this.f3023k = 0;
        this.f3016a = false;
        Arrays.fill(this.f3020h, 0.0f);
    }

    public final void d(c cVar) {
        int i2 = this.f3022j;
        for (int i3 = 0; i3 < i2; i3++) {
            this.f3021i[i3].h(cVar, false);
        }
        this.f3022j = 0;
    }

    public final String toString() {
        return "" + this.b;
    }
}
