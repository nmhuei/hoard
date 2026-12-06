package p030s;

import H0.n;
import J.b;
import java.util.ArrayList;
import java.util.Arrays;
import p032t.c;

/* JADX INFO: loaded from: classes.dex */
public final class e {

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public static int f3000o = 1000;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public static boolean f3001p = true;
    public final g b;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public c[] f3005e;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final n f3009k;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public c f3012n;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3002a = 0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f3003c = 32;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f3004d = 32;
    public boolean f = false;
    public boolean[] g = new boolean[32];

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3006h = 1;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f3007i = 0;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f3008j = 32;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public i[] f3010l = new i[f3000o];

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f3011m = 0;

    public e() {
        this.f3005e = null;
        this.f3005e = new c[32];
        q();
        n nVar = new n();
        nVar.f260a = new b();
        nVar.b = new b();
        nVar.f261c = new b();
        nVar.f262d = new i[32];
        this.f3009k = nVar;
        g gVar = new g(nVar);
        gVar.f = new i[128];
        gVar.g = new i[128];
        gVar.f3014h = 0;
        gVar.f3015i = new f(gVar);
        this.b = gVar;
        if (f3001p) {
            this.f3012n = new d(nVar);
        } else {
            this.f3012n = new c(nVar);
        }
    }

    public static int m(Object obj) {
        i iVar = ((c) obj).g;
        if (iVar != null) {
            return (int) (iVar.f3019e + 0.5f);
        }
        return 0;
    }

    public final i a(int i2) {
        i iVar = (i) ((b) this.f3009k.f261c).a();
        if (iVar == null) {
            iVar = new i(i2);
            iVar.f3024l = i2;
        } else {
            iVar.c();
            iVar.f3024l = i2;
        }
        int i3 = this.f3011m;
        int i4 = f3000o;
        if (i3 >= i4) {
            int i5 = i4 * 2;
            f3000o = i5;
            this.f3010l = (i[]) Arrays.copyOf(this.f3010l, i5);
        }
        i[] iVarArr = this.f3010l;
        int i6 = this.f3011m;
        this.f3011m = i6 + 1;
        iVarArr[i6] = iVar;
        return iVar;
    }

    public final void b(i iVar, i iVar2, int i2, float f, i iVar3, i iVar4, int i3, int i4) {
        c cVarK = k();
        if (iVar2 == iVar3) {
            cVarK.f2998d.i(iVar, 1.0f);
            cVarK.f2998d.i(iVar4, 1.0f);
            cVarK.f2998d.i(iVar2, -2.0f);
        } else if (f == 0.5f) {
            cVarK.f2998d.i(iVar, 1.0f);
            cVarK.f2998d.i(iVar2, -1.0f);
            cVarK.f2998d.i(iVar3, -1.0f);
            cVarK.f2998d.i(iVar4, 1.0f);
            if (i2 > 0 || i3 > 0) {
                cVarK.b = (-i2) + i3;
            }
        } else if (f <= 0.0f) {
            cVarK.f2998d.i(iVar, -1.0f);
            cVarK.f2998d.i(iVar2, 1.0f);
            cVarK.b = i2;
        } else if (f >= 1.0f) {
            cVarK.f2998d.i(iVar4, -1.0f);
            cVarK.f2998d.i(iVar3, 1.0f);
            cVarK.b = -i3;
        } else {
            float f2 = 1.0f - f;
            cVarK.f2998d.i(iVar, f2 * 1.0f);
            cVarK.f2998d.i(iVar2, f2 * (-1.0f));
            cVarK.f2998d.i(iVar3, (-1.0f) * f);
            cVarK.f2998d.i(iVar4, 1.0f * f);
            if (i2 > 0 || i3 > 0) {
                cVarK.b = (i3 * f) + ((-i2) * f2);
            }
        }
        if (i4 != 8) {
            cVarK.a(this, i4);
        }
        c(cVarK);
    }

    /* JADX WARN: Code duplicated, block: B:52:0x00bc  */
    /* JADX WARN: Code duplicated, block: B:70:0x00de  */
    public final void c(c cVar) {
        boolean z2;
        boolean z3;
        i iVarE;
        ArrayList<i> arrayList;
        if (this.f3007i + 1 >= this.f3008j || this.f3006h + 1 >= this.f3004d) {
            n();
        }
        if (cVar.f2999e) {
            z2 = false;
        } else {
            if (this.f3005e.length != 0) {
                boolean z4 = false;
                while (!z4) {
                    int iK = cVar.f2998d.k();
                    int i2 = 0;
                    while (true) {
                        arrayList = cVar.f2997c;
                        if (i2 >= iK) {
                            break;
                        }
                        i iVarB = cVar.f2998d.b(i2);
                        if (iVarB.f3017c != -1 || iVarB.f) {
                            arrayList.add(iVarB);
                        }
                        i2++;
                    }
                    if (arrayList.size() > 0) {
                        for (i iVar : arrayList) {
                            if (iVar.f) {
                                cVar.g(iVar, true);
                            } else {
                                cVar.h(this.f3005e[iVar.f3017c], true);
                            }
                        }
                        arrayList.clear();
                    } else {
                        z4 = true;
                    }
                }
            }
            if (cVar.f2996a == null && cVar.b == 0.0f && cVar.f2998d.k() == 0) {
                return;
            }
            float f = cVar.b;
            if (f < 0.0f) {
                cVar.b = f * (-1.0f);
                cVar.f2998d.j();
            }
            int iK2 = cVar.f2998d.k();
            float f2 = 0.0f;
            float f3 = 0.0f;
            i iVar2 = null;
            i iVar3 = null;
            boolean z5 = false;
            boolean z6 = false;
            for (int i3 = 0; i3 < iK2; i3++) {
                float fA = cVar.f2998d.a(i3);
                i iVarB2 = cVar.f2998d.b(i3);
                if (iVarB2.f3024l == 1) {
                    if (iVar2 == null) {
                        if (iVarB2.f3023k <= 1) {
                            z5 = true;
                        } else {
                            z5 = false;
                        }
                        iVar2 = iVarB2;
                        f2 = fA;
                    } else {
                        if (f2 > fA) {
                            if (iVarB2.f3023k > 1) {
                                z5 = false;
                            }
                            iVar2 = iVarB2;
                            f2 = fA;
                        } else if (z5 || iVarB2.f3023k > 1) {
                        }
                        z5 = true;
                        iVar2 = iVarB2;
                        f2 = fA;
                    }
                } else if (iVar2 == null && fA < 0.0f) {
                    if (iVar3 == null) {
                        if (iVarB2.f3023k <= 1) {
                            z6 = true;
                        } else {
                            z6 = false;
                        }
                        iVar3 = iVarB2;
                        f3 = fA;
                    } else {
                        if (f3 > fA) {
                            if (iVarB2.f3023k > 1) {
                                z6 = false;
                            }
                            iVar3 = iVarB2;
                            f3 = fA;
                        } else if (z6 || iVarB2.f3023k > 1) {
                        }
                        z6 = true;
                        iVar3 = iVarB2;
                        f3 = fA;
                    }
                }
            }
            if (iVar2 == null) {
                iVar2 = iVar3;
            }
            if (iVar2 == null) {
                z3 = true;
            } else {
                cVar.f(iVar2);
                z3 = false;
            }
            if (cVar.f2998d.k() == 0) {
                cVar.f2999e = true;
            }
            if (z3) {
                if (this.f3006h + 1 >= this.f3004d) {
                    n();
                }
                i iVarA = a(3);
                int i4 = this.f3002a + 1;
                this.f3002a = i4;
                this.f3006h++;
                iVarA.b = i4;
                ((i[]) this.f3009k.f262d)[i4] = iVarA;
                cVar.f2996a = iVarA;
                h(cVar);
                c cVar2 = this.f3012n;
                cVar2.f2996a = null;
                cVar2.f2998d.clear();
                for (int i5 = 0; i5 < cVar.f2998d.k(); i5++) {
                    cVar2.f2998d.g(cVar.f2998d.b(i5), cVar.f2998d.a(i5), true);
                }
                p(this.f3012n);
                if (iVarA.f3017c == -1) {
                    if (cVar.f2996a == iVarA && (iVarE = cVar.e(null, iVarA)) != null) {
                        cVar.f(iVarE);
                    }
                    if (!cVar.f2999e) {
                        cVar.f2996a.d(cVar);
                    }
                    this.f3007i--;
                }
                z2 = true;
            } else {
                z2 = false;
            }
            i iVar4 = cVar.f2996a;
            if (iVar4 == null) {
                return;
            }
            if (iVar4.f3024l != 1 && cVar.b < 0.0f) {
                return;
            }
        }
        if (z2) {
            return;
        }
        h(cVar);
    }

    public final void d(i iVar, int i2) {
        int i3 = iVar.f3017c;
        if (i3 == -1) {
            iVar.f3019e = i2;
            iVar.f = true;
            int i4 = iVar.f3022j;
            for (int i5 = 0; i5 < i4; i5++) {
                iVar.f3021i[i5].g(iVar, false);
            }
            iVar.f3022j = 0;
            return;
        }
        if (i3 == -1) {
            c cVarK = k();
            cVarK.f2996a = iVar;
            float f = i2;
            iVar.f3019e = f;
            cVarK.b = f;
            cVarK.f2999e = true;
            c(cVarK);
            return;
        }
        c cVar = this.f3005e[i3];
        if (cVar.f2999e) {
            cVar.b = i2;
            return;
        }
        if (cVar.f2998d.k() == 0) {
            cVar.f2999e = true;
            cVar.b = i2;
            return;
        }
        c cVarK2 = k();
        if (i2 < 0) {
            cVarK2.b = i2 * (-1);
            cVarK2.f2998d.i(iVar, 1.0f);
        } else {
            cVarK2.b = i2;
            cVarK2.f2998d.i(iVar, -1.0f);
        }
        c(cVarK2);
    }

    public final void e(i iVar, i iVar2, int i2, int i3) {
        boolean z2 = false;
        if (i3 == 8 && iVar2.f && iVar.f3017c == -1) {
            iVar.f3019e = iVar2.f3019e + i2;
            iVar.f = true;
            int i4 = iVar.f3022j;
            for (int i5 = 0; i5 < i4; i5++) {
                iVar.f3021i[i5].g(iVar, false);
            }
            iVar.f3022j = 0;
            return;
        }
        c cVarK = k();
        if (i2 != 0) {
            if (i2 < 0) {
                i2 *= -1;
                z2 = true;
            }
            cVarK.b = i2;
        }
        if (z2) {
            cVarK.f2998d.i(iVar, 1.0f);
            cVarK.f2998d.i(iVar2, -1.0f);
        } else {
            cVarK.f2998d.i(iVar, -1.0f);
            cVarK.f2998d.i(iVar2, 1.0f);
        }
        if (i3 != 8) {
            cVarK.a(this, i3);
        }
        c(cVarK);
    }

    public final void f(i iVar, i iVar2, int i2, int i3) {
        c cVarK = k();
        i iVarL = l();
        iVarL.f3018d = 0;
        cVarK.b(iVar, iVar2, iVarL, i2);
        if (i3 != 8) {
            cVarK.f2998d.i(i(i3), (int) (cVarK.f2998d.c(iVarL) * (-1.0f)));
        }
        c(cVarK);
    }

    public final void g(i iVar, i iVar2, int i2, int i3) {
        c cVarK = k();
        i iVarL = l();
        iVarL.f3018d = 0;
        cVarK.c(iVar, iVar2, iVarL, i2);
        if (i3 != 8) {
            cVarK.f2998d.i(i(i3), (int) (cVarK.f2998d.c(iVarL) * (-1.0f)));
        }
        c(cVarK);
    }

    public final void h(c cVar) {
        boolean z2 = f3001p;
        n nVar = this.f3009k;
        if (z2) {
            c cVar2 = this.f3005e[this.f3007i];
            if (cVar2 != null) {
                ((b) nVar.f260a).b(cVar2);
            }
        } else {
            c cVar3 = this.f3005e[this.f3007i];
            if (cVar3 != null) {
                ((b) nVar.b).b(cVar3);
            }
        }
        c[] cVarArr = this.f3005e;
        int i2 = this.f3007i;
        cVarArr[i2] = cVar;
        i iVar = cVar.f2996a;
        iVar.f3017c = i2;
        this.f3007i = i2 + 1;
        iVar.d(cVar);
    }

    public final i i(int i2) {
        if (this.f3006h + 1 >= this.f3004d) {
            n();
        }
        i iVarA = a(4);
        int i3 = this.f3002a + 1;
        this.f3002a = i3;
        this.f3006h++;
        iVarA.b = i3;
        iVarA.f3018d = i2;
        ((i[]) this.f3009k.f262d)[i3] = iVarA;
        g gVar = this.b;
        gVar.f3015i.g = iVarA;
        float[] fArr = iVarA.f3020h;
        Arrays.fill(fArr, 0.0f);
        fArr[iVarA.f3018d] = 1.0f;
        gVar.i(iVarA);
        return iVarA;
    }

    public final i j(Object obj) {
        i iVar = null;
        if (obj == null) {
            return null;
        }
        if (this.f3006h + 1 >= this.f3004d) {
            n();
        }
        if (obj instanceof c) {
            c cVar = (c) obj;
            iVar = cVar.g;
            if (iVar == null) {
                cVar.i();
                iVar = cVar.g;
            }
            int i2 = iVar.b;
            n nVar = this.f3009k;
            if (i2 == -1 || i2 > this.f3002a || ((i[]) nVar.f262d)[i2] == null) {
                if (i2 != -1) {
                    iVar.c();
                }
                int i3 = this.f3002a + 1;
                this.f3002a = i3;
                this.f3006h++;
                iVar.b = i3;
                iVar.f3024l = 1;
                ((i[]) nVar.f262d)[i3] = iVar;
            }
        }
        return iVar;
    }

    public final c k() {
        boolean z2 = f3001p;
        n nVar = this.f3009k;
        if (z2) {
            c cVar = (c) ((b) nVar.f260a).a();
            if (cVar == null) {
                return new d(nVar);
            }
            cVar.f2996a = null;
            cVar.f2998d.clear();
            cVar.b = 0.0f;
            cVar.f2999e = false;
            return cVar;
        }
        c cVar2 = (c) ((b) nVar.b).a();
        if (cVar2 == null) {
            return new c(nVar);
        }
        cVar2.f2996a = null;
        cVar2.f2998d.clear();
        cVar2.b = 0.0f;
        cVar2.f2999e = false;
        return cVar2;
    }

    public final i l() {
        if (this.f3006h + 1 >= this.f3004d) {
            n();
        }
        i iVarA = a(3);
        int i2 = this.f3002a + 1;
        this.f3002a = i2;
        this.f3006h++;
        iVarA.b = i2;
        ((i[]) this.f3009k.f262d)[i2] = iVarA;
        return iVarA;
    }

    public final void n() {
        int i2 = this.f3003c * 2;
        this.f3003c = i2;
        this.f3005e = (c[]) Arrays.copyOf(this.f3005e, i2);
        n nVar = this.f3009k;
        nVar.f262d = (i[]) Arrays.copyOf((i[]) nVar.f262d, this.f3003c);
        int i3 = this.f3003c;
        this.g = new boolean[i3];
        this.f3004d = i3;
        this.f3008j = i3;
    }

    public final void o(g gVar) {
        n nVar;
        for (int i2 = 0; i2 < this.f3007i; i2++) {
            c cVar = this.f3005e[i2];
            int i3 = 1;
            if (cVar.f2996a.f3024l != 1) {
                float f = 0.0f;
                if (cVar.b < 0.0f) {
                    boolean z2 = false;
                    int i4 = 0;
                    while (!z2) {
                        i4 += i3;
                        float f2 = Float.MAX_VALUE;
                        int i5 = -1;
                        int i6 = -1;
                        int i7 = 0;
                        int i8 = 0;
                        while (true) {
                            int i9 = this.f3007i;
                            nVar = this.f3009k;
                            if (i7 >= i9) {
                                break;
                            }
                            c cVar2 = this.f3005e[i7];
                            if (cVar2.f2996a.f3024l != i3 && !cVar2.f2999e && cVar2.b < f) {
                                int i10 = i3;
                                while (i10 < this.f3006h) {
                                    i iVar = ((i[]) nVar.f262d)[i10];
                                    float fC = cVar2.f2998d.c(iVar);
                                    if (fC > f) {
                                        for (int i11 = 0; i11 < 9; i11++) {
                                            float f3 = iVar.g[i11] / fC;
                                            if ((f3 < f2 && i11 == i8) || i11 > i8) {
                                                i8 = i11;
                                                f2 = f3;
                                                i5 = i7;
                                                i6 = i10;
                                            }
                                        }
                                    }
                                    i10++;
                                    f = 0.0f;
                                }
                            }
                            i7++;
                            f = 0.0f;
                            i3 = 1;
                        }
                        if (i5 != -1) {
                            c cVar3 = this.f3005e[i5];
                            cVar3.f2996a.f3017c = -1;
                            cVar3.f(((i[]) nVar.f262d)[i6]);
                            i iVar2 = cVar3.f2996a;
                            iVar2.f3017c = i5;
                            iVar2.d(cVar3);
                        } else {
                            z2 = true;
                        }
                        if (i4 > this.f3006h / 2) {
                            z2 = true;
                        }
                        f = 0.0f;
                        i3 = 1;
                    }
                    break;
                }
            }
        }
        p(gVar);
        for (int i12 = 0; i12 < this.f3007i; i12++) {
            c cVar4 = this.f3005e[i12];
            cVar4.f2996a.f3019e = cVar4.b;
        }
    }

    public final void p(c cVar) {
        for (int i2 = 0; i2 < this.f3006h; i2++) {
            this.g[i2] = false;
        }
        boolean z2 = false;
        int i3 = 0;
        while (!z2) {
            i3++;
            if (i3 >= this.f3006h * 2) {
                return;
            }
            i iVar = cVar.f2996a;
            if (iVar != null) {
                this.g[iVar.b] = true;
            }
            i iVarD = cVar.d(this.g);
            if (iVarD != null) {
                boolean[] zArr = this.g;
                int i4 = iVarD.b;
                if (zArr[i4]) {
                    return;
                } else {
                    zArr[i4] = true;
                }
            }
            if (iVarD != null) {
                float f = Float.MAX_VALUE;
                int i5 = -1;
                for (int i6 = 0; i6 < this.f3007i; i6++) {
                    c cVar2 = this.f3005e[i6];
                    if (cVar2.f2996a.f3024l != 1 && !cVar2.f2999e && cVar2.f2998d.e(iVarD)) {
                        float fC = cVar2.f2998d.c(iVarD);
                        if (fC < 0.0f) {
                            float f2 = (-cVar2.b) / fC;
                            if (f2 < f) {
                                i5 = i6;
                                f = f2;
                            }
                        }
                    }
                }
                if (i5 > -1) {
                    c cVar3 = this.f3005e[i5];
                    cVar3.f2996a.f3017c = -1;
                    cVar3.f(iVarD);
                    i iVar2 = cVar3.f2996a;
                    iVar2.f3017c = i5;
                    iVar2.d(cVar3);
                }
            } else {
                z2 = true;
            }
        }
    }

    public final void q() {
        boolean z2 = f3001p;
        n nVar = this.f3009k;
        int i2 = 0;
        if (z2) {
            while (true) {
                c[] cVarArr = this.f3005e;
                if (i2 >= cVarArr.length) {
                    return;
                }
                c cVar = cVarArr[i2];
                if (cVar != null) {
                    ((b) nVar.f260a).b(cVar);
                }
                this.f3005e[i2] = null;
                i2++;
            }
        } else {
            while (true) {
                c[] cVarArr2 = this.f3005e;
                if (i2 >= cVarArr2.length) {
                    return;
                }
                c cVar2 = cVarArr2[i2];
                if (cVar2 != null) {
                    ((b) nVar.b).b(cVar2);
                }
                this.f3005e[i2] = null;
                i2++;
            }
        }
    }

    public final void r() {
        n nVar;
        int i2 = 0;
        while (true) {
            nVar = this.f3009k;
            i[] iVarArr = (i[]) nVar.f262d;
            if (i2 >= iVarArr.length) {
                break;
            }
            i iVar = iVarArr[i2];
            if (iVar != null) {
                iVar.c();
            }
            i2++;
        }
        b bVar = (b) nVar.f261c;
        i[] iVarArr2 = this.f3010l;
        int length = this.f3011m;
        bVar.getClass();
        if (length > iVarArr2.length) {
            length = iVarArr2.length;
        }
        for (int i3 = 0; i3 < length; i3++) {
            i iVar2 = iVarArr2[i3];
            int i4 = bVar.f394c;
            Object[] objArr = bVar.b;
            if (i4 < objArr.length) {
                objArr[i4] = iVar2;
                bVar.f394c = i4 + 1;
            }
        }
        this.f3011m = 0;
        Arrays.fill((i[]) nVar.f262d, (Object) null);
        this.f3002a = 0;
        g gVar = this.b;
        gVar.f3014h = 0;
        gVar.b = 0.0f;
        this.f3006h = 1;
        for (int i5 = 0; i5 < this.f3007i; i5++) {
            this.f3005e[i5].getClass();
        }
        q();
        this.f3007i = 0;
        if (f3001p) {
            this.f3012n = new d(nVar);
        } else {
            this.f3012n = new c(nVar);
        }
    }
}
