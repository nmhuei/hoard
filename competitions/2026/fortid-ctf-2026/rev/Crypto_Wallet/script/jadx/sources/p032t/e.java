package p032t;

import H0.n;
import K.C0018j;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import p030s.g;
import p030s.i;
import p034u.b;
import p034u.c;
import p034u.j;
import p034u.l;
import p034u.m;
import p036v.f;

/* JADX INFO: loaded from: classes.dex */
public final class e extends d {

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public ArrayList f3109d0 = new ArrayList();

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public final C0018j f3110e0 = new C0018j(this);

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public final p034u.e f3111f0;
    public f g0;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public boolean f3112h0;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public final p030s.e f3113i0;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public int f3114j0;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public int f3115k0;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public int f3116l0;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public int f3117m0;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public b[] f3118n0;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public b[] f3119o0;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public int f3120p0;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public boolean f3121q0;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public boolean f3122r0;

    public e() {
        p034u.e eVar = new p034u.e();
        eVar.b = true;
        eVar.f3211c = true;
        eVar.f3213e = new ArrayList();
        new ArrayList();
        eVar.f = null;
        eVar.g = new b();
        eVar.f3214h = new ArrayList();
        eVar.f3210a = this;
        eVar.f3212d = this;
        this.f3111f0 = eVar;
        this.g0 = null;
        this.f3112h0 = false;
        this.f3113i0 = new p030s.e();
        this.f3116l0 = 0;
        this.f3117m0 = 0;
        this.f3118n0 = new b[4];
        this.f3119o0 = new b[4];
        this.f3120p0 = 263;
        this.f3121q0 = false;
        this.f3122r0 = false;
    }

    public final void B(d dVar, int i2) {
        if (i2 == 0) {
            int i3 = this.f3116l0 + 1;
            b[] bVarArr = this.f3119o0;
            if (i3 >= bVarArr.length) {
                this.f3119o0 = (b[]) Arrays.copyOf(bVarArr, bVarArr.length * 2);
            }
            b[] bVarArr2 = this.f3119o0;
            int i4 = this.f3116l0;
            bVarArr2[i4] = new b(dVar, 0, this.f3112h0);
            this.f3116l0 = i4 + 1;
            return;
        }
        if (i2 == 1) {
            int i5 = this.f3117m0 + 1;
            b[] bVarArr3 = this.f3118n0;
            if (i5 >= bVarArr3.length) {
                this.f3118n0 = (b[]) Arrays.copyOf(bVarArr3, bVarArr3.length * 2);
            }
            b[] bVarArr4 = this.f3118n0;
            int i6 = this.f3117m0;
            bVarArr4[i6] = new b(dVar, 1, this.f3112h0);
            this.f3117m0 = i6 + 1;
        }
    }

    public final void C(p030s.e eVar) {
        a(eVar);
        int size = this.f3109d0.size();
        boolean z2 = false;
        for (int i2 = 0; i2 < size; i2++) {
            d dVar = (d) this.f3109d0.get(i2);
            boolean[] zArr = dVar.f3064H;
            zArr[0] = false;
            zArr[1] = false;
            if (dVar instanceof a) {
                z2 = true;
            }
        }
        if (z2) {
            for (int i3 = 0; i3 < size; i3++) {
                d dVar2 = (d) this.f3109d0.get(i3);
                if (dVar2 instanceof a) {
                    a aVar = (a) dVar2;
                    for (int i4 = 0; i4 < aVar.f3176e0; i4++) {
                        d dVar3 = aVar.f3175d0[i4];
                        int i5 = aVar.f3038f0;
                        if (i5 == 0 || i5 == 1) {
                            dVar3.f3064H[0] = true;
                        } else if (i5 == 2 || i5 == 3) {
                            dVar3.f3064H[1] = true;
                        }
                    }
                }
            }
        }
        for (int i6 = 0; i6 < size; i6++) {
            d dVar4 = (d) this.f3109d0.get(i6);
            dVar4.getClass();
            if ((dVar4 instanceof g) || (dVar4 instanceof h)) {
                dVar4.a(eVar);
            }
        }
        for (int i7 = 0; i7 < size; i7++) {
            d dVar5 = (d) this.f3109d0.get(i7);
            if (dVar5 instanceof e) {
                int[] iArr = dVar5.f3087c0;
                int i8 = iArr[0];
                int i9 = iArr[1];
                if (i8 == 2) {
                    dVar5.w(1);
                }
                if (i9 == 2) {
                    dVar5.x(1);
                }
                dVar5.a(eVar);
                if (i8 == 2) {
                    dVar5.w(i8);
                }
                if (i9 == 2) {
                    dVar5.x(i9);
                }
            } else {
                dVar5.f3090h = -1;
                dVar5.f3091i = -1;
                int[] iArr2 = this.f3087c0;
                int i10 = iArr2[0];
                int[] iArr3 = dVar5.f3087c0;
                if (i10 != 2 && iArr3[0] == 4) {
                    c cVar = dVar5.f3106x;
                    int i11 = cVar.f3057e;
                    int iL = l();
                    c cVar2 = dVar5.f3108z;
                    int i12 = iL - cVar2.f3057e;
                    cVar.g = eVar.j(cVar);
                    cVar2.g = eVar.j(cVar2);
                    eVar.d(cVar.g, i11);
                    eVar.d(cVar2.g, i12);
                    dVar5.f3090h = 2;
                    dVar5.f3070N = i11;
                    int i13 = i12 - i11;
                    dVar5.f3066J = i13;
                    int i14 = dVar5.f3073Q;
                    if (i13 < i14) {
                        dVar5.f3066J = i14;
                    }
                }
                if (iArr2[1] != 2 && iArr3[1] == 4) {
                    c cVar3 = dVar5.f3107y;
                    int i15 = cVar3.f3057e;
                    int i16 = i();
                    c cVar4 = dVar5.f3058A;
                    int i17 = i16 - cVar4.f3057e;
                    cVar3.g = eVar.j(cVar3);
                    cVar4.g = eVar.j(cVar4);
                    eVar.d(cVar3.g, i15);
                    eVar.d(cVar4.g, i17);
                    if (dVar5.f3072P > 0 || dVar5.f3078V == 8) {
                        c cVar5 = dVar5.f3059B;
                        i iVarJ = eVar.j(cVar5);
                        cVar5.g = iVarJ;
                        eVar.d(iVarJ, dVar5.f3072P + i15);
                    }
                    dVar5.f3091i = 2;
                    dVar5.f3071O = i15;
                    int i18 = i17 - i15;
                    dVar5.f3067K = i18;
                    int i19 = dVar5.f3074R;
                    if (i18 < i19) {
                        dVar5.f3067K = i19;
                    }
                }
                if (!(dVar5 instanceof g) && !(dVar5 instanceof h)) {
                    dVar5.a(eVar);
                }
            }
        }
        if (this.f3116l0 > 0) {
            j.a(this, eVar, 0);
        }
        if (this.f3117m0 > 0) {
            j.a(this, eVar, 1);
        }
    }

    /* JADX WARN: Code duplicated, block: B:35:0x009f A[PHI: r14
      0x009f: PHI (r14v3 boolean) = (r14v0 boolean), (r14v4 boolean) binds: [B:33:0x009c, B:28:0x0083] A[DONT_GENERATE, DONT_INLINE]] */
    public final boolean D(int i2, boolean z2) {
        boolean z3;
        boolean z4;
        boolean z5;
        boolean z6;
        p034u.e eVar = this.f3111f0;
        e eVar2 = eVar.f3210a;
        int iH = eVar2.h(0);
        int iH2 = eVar2.h(1);
        int iM = eVar2.m();
        int iN = eVar2.n();
        ArrayList<m> arrayList = eVar.f3213e;
        l lVar = eVar2.f3089e;
        j jVar = eVar2.f3088d;
        if (z2 && (iH == 2 || iH2 == 2)) {
            Iterator it = arrayList.iterator();
            while (true) {
                if (!it.hasNext()) {
                    z6 = z2;
                    break;
                }
                m mVar = (m) it.next();
                if (mVar.f == i2 && !mVar.k()) {
                    z6 = false;
                    break;
                }
            }
            if (i2 == 0) {
                if (z6 && iH == 2) {
                    eVar2.w(1);
                    eVar2.y(eVar.d(eVar2, 0));
                    jVar.f3232e.d(eVar2.l());
                }
            } else if (z6 && iH2 == 2) {
                eVar2.x(1);
                eVar2.v(eVar.d(eVar2, 1));
                lVar.f3232e.d(eVar2.i());
            }
        }
        int[] iArr = eVar2.f3087c0;
        if (i2 == 0) {
            z3 = false;
            int i3 = iArr[0];
            if (i3 == 1 || i3 == 4) {
                int iL = eVar2.l() + iM;
                jVar.f3234i.d(iL);
                jVar.f3232e.d(iL - iM);
                z4 = true;
            } else {
                z4 = z3;
            }
        } else {
            z3 = false;
            int i4 = iArr[1];
            if (i4 == 1 || i4 == 4) {
                int i5 = eVar2.i() + iN;
                lVar.f3234i.d(i5);
                lVar.f3232e.d(i5 - iN);
                z4 = true;
            } else {
                z4 = z3;
            }
        }
        eVar.g();
        for (m mVar2 : arrayList) {
            if (mVar2.f == i2 && (mVar2.b != eVar2 || mVar2.g)) {
                mVar2.e();
            }
        }
        for (m mVar3 : arrayList) {
            if (mVar3.f == i2 && (z4 || mVar3.b != eVar2)) {
                if (!mVar3.f3233h.f3221j || !mVar3.f3234i.f3221j || (!(mVar3 instanceof c) && !mVar3.f3232e.f3221j)) {
                    z5 = z3;
                    eVar2.w(iH);
                    eVar2.x(iH2);
                    return z5;
                }
            }
        }
        z5 = true;
        eVar2.w(iH);
        eVar2.x(iH2);
        return z5;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r0v17 */
    /* JADX WARN: Type inference failed for: r0v18 */
    /* JADX WARN: Type inference failed for: r0v19 */
    /* JADX WARN: Type inference failed for: r0v21 */
    /* JADX WARN: Type inference failed for: r0v22 */
    /* JADX WARN: Type inference failed for: r0v23 */
    /* JADX WARN: Type inference failed for: r0v48 */
    /* JADX WARN: Type inference failed for: r0v49 */
    /* JADX WARN: Type inference failed for: r0v50 */
    /* JADX WARN: Type inference failed for: r0v51 */
    /* JADX WARN: Type inference failed for: r0v52 */
    /* JADX WARN: Type inference failed for: r0v53 */
    /* JADX WARN: Type inference failed for: r0v54 */
    /* JADX WARN: Type inference failed for: r0v55 */
    /* JADX WARN: Type inference failed for: r0v56 */
    /* JADX WARN: Type inference failed for: r11v6 */
    /* JADX WARN: Type inference failed for: r14v8 */
    /* JADX WARN: Type inference failed for: r15v0 */
    /* JADX WARN: Type inference failed for: r15v1 */
    /* JADX WARN: Type inference failed for: r15v11 */
    /* JADX WARN: Type inference failed for: r15v12 */
    /* JADX WARN: Type inference failed for: r15v2 */
    /* JADX WARN: Type inference failed for: r15v3 */
    /* JADX WARN: Type inference failed for: r15v4 */
    /* JADX WARN: Type inference failed for: r15v6 */
    /* JADX WARN: Type inference failed for: r15v7 */
    /* JADX WARN: Type inference failed for: r15v8 */
    /* JADX WARN: Type inference failed for: r15v9 */
    /* JADX WARN: Type inference failed for: r16v0 */
    /* JADX WARN: Type inference failed for: r16v1 */
    /* JADX WARN: Type inference failed for: r16v2 */
    /* JADX WARN: Type inference failed for: r2v10 */
    /* JADX WARN: Type inference failed for: r2v11, types: [boolean] */
    /* JADX WARN: Type inference failed for: r2v13 */
    /* JADX WARN: Type inference failed for: r7v2, types: [int[]] */
    /* JADX WARN: Type inference failed for: r8v0 */
    /* JADX WARN: Type inference failed for: r9v0 */
    public final void E() {
        boolean z2;
        int i2;
        boolean z3;
        ?? r2;
        ?? r16;
        boolean z4;
        ?? r1;
        char c2;
        ?? r3;
        ?? r15;
        ?? r4;
        ?? r5;
        int i3 = 0;
        this.f3070N = 0;
        this.f3071O = 0;
        int iMax = Math.max(0, l());
        int iMax2 = Math.max(0, i());
        this.f3121q0 = false;
        this.f3122r0 = false;
        int i4 = this.f3120p0;
        boolean z5 = ((i4 & 64) == 64) || (i4 & 128) == 128;
        p030s.e eVar = this.f3113i0;
        eVar.getClass();
        eVar.f = false;
        if (this.f3120p0 != 0 && z5) {
            eVar.f = true;
        }
        ?? r7 = this.f3087c0;
        ?? r8 = r7[1];
        ?? r9 = r7[0];
        ArrayList arrayList = this.f3109d0;
        boolean z6 = r9 == 2 || r8 == 2;
        this.f3116l0 = 0;
        this.f3117m0 = 0;
        int size = arrayList.size();
        for (int i5 = 0; i5 < size; i5++) {
            d dVar = (d) this.f3109d0.get(i5);
            if (dVar instanceof e) {
                ((e) dVar).E();
            }
        }
        int i6 = 0;
        ?? r17 = 0;
        boolean z7 = true;
        while (z7) {
            int i7 = i6 + 1;
            try {
                eVar.r();
                this.f3116l0 = i3;
                this.f3117m0 = i3;
                f(eVar);
                for (int i8 = i3; i8 < size; i8++) {
                    ((d) this.f3109d0.get(i8)).f(eVar);
                }
                C(eVar);
                try {
                    g gVar = eVar.b;
                    if (eVar.f) {
                        int i9 = i3;
                        while (true) {
                            if (i9 >= eVar.f3007i) {
                                for (int i10 = i3; i10 < eVar.f3007i; i10++) {
                                    p030s.c cVar = eVar.f3005e[i10];
                                    cVar.f2996a.f3019e = cVar.b;
                                }
                                break;
                            }
                            if (!eVar.f3005e[i9].f2999e) {
                                eVar.o(gVar);
                                break;
                            }
                            i9++;
                        }
                    } else {
                        eVar.o(gVar);
                    }
                    z2 = true;
                } catch (Exception e2) {
                    e = e2;
                    z7 = true;
                    e.printStackTrace();
                    z2 = z7;
                    System.out.println("EXCEPTION : " + e);
                }
            } catch (Exception e3) {
                e = e3;
            }
            boolean[] zArr = j.f3177a;
            if (z2) {
                zArr[2] = false;
                A(eVar);
                int size2 = this.f3109d0.size();
                for (int i11 = 0; i11 < size2; i11++) {
                    ((d) this.f3109d0.get(i11)).A(eVar);
                }
            } else {
                A(eVar);
                for (int i12 = 0; i12 < size; i12++) {
                    ((d) this.f3109d0.get(i12)).A(eVar);
                }
            }
            if (z6 && i7 < 8 && zArr[2]) {
                int i13 = 0;
                int iMax3 = 0;
                int iMax4 = 0;
                while (i13 < size) {
                    d dVar2 = (d) this.f3109d0.get(i13);
                    iMax3 = Math.max(iMax3, dVar2.l() + dVar2.f3070N);
                    iMax4 = Math.max(iMax4, dVar2.i() + dVar2.f3071O);
                    i13++;
                    i7 = i7;
                }
                i2 = i7;
                int iMax5 = Math.max(this.f3073Q, iMax3);
                int iMax6 = Math.max(this.f3074R, iMax4);
                if (r9 != 2 || l() >= iMax5) {
                    z3 = false;
                    r17 = r17;
                } else {
                    y(iMax5);
                    r7[0] = 2;
                    z3 = true;
                    r17 = 1;
                }
                if (r8 == 2 && i() < iMax6) {
                    v(iMax6);
                    r7[1] = 2;
                    z3 = true;
                    r17 = 1;
                }
            } else {
                i2 = i7;
                z3 = false;
            }
            int iMax7 = Math.max(this.f3073Q, l());
            if (iMax7 > l()) {
                y(iMax7);
                r2 = 1;
                r7[0] = 1;
                z3 = true;
                r16 = 1;
            } else {
                r2 = 1;
                r16 = r17;
            }
            int iMax8 = Math.max(this.f3074R, i());
            if (iMax8 > i()) {
                v(iMax8);
                r7[r2] = r2;
                r5 = r2;
                z4 = r5 == true ? 1 : 0;
            } else {
                z4 = z3;
                r1 = r16;
            }
            if (r1 == 0) {
                if (r7[0] == 2 && iMax > 0) {
                    r4 = r1;
                    if (l() > iMax) {
                        this.f3121q0 = r2;
                        r7[0] = r2;
                        y(iMax);
                        ?? r6 = r2;
                        z4 = r6 == true ? 1 : 0;
                        r4 = r6;
                    }
                }
                r1 = r5;
                r4 = r1;
                r4 = r1;
                c2 = 2;
                r3 = r4;
                r3 = r4;
                if (r7[r2] == 2 && iMax2 > 0 && i() > iMax2) {
                    r3 = r4;
                    this.f3122r0 = r2;
                    r7[r2] = r2;
                    v(iMax2);
                    z4 = true;
                    r15 = 1;
                }
                i6 = i2;
                i3 = 0;
                z7 = z4;
                r17 = r15;
            } else {
                r1 = r5;
                c2 = 2;
                r3 = r1;
            }
            r3 = r4;
            r15 = r3;
            i6 = i2;
            i3 = 0;
            z7 = z4;
            r17 = r15;
        }
        this.f3109d0 = arrayList;
        if (r17 != 0) {
            r7[0] = r9;
            r7[1] = r8;
        }
        u(eVar.f3009k);
    }

    @Override // p032t.d
    public final void s() {
        this.f3113i0.r();
        this.f3114j0 = 0;
        this.f3115k0 = 0;
        this.f3109d0.clear();
        super.s();
    }

    @Override // p032t.d
    public final void u(n nVar) {
        super.u(nVar);
        int size = this.f3109d0.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((d) this.f3109d0.get(i2)).u(nVar);
        }
    }

    @Override // p032t.d
    public final void z(boolean z2, boolean z3) {
        super.z(z2, z3);
        int size = this.f3109d0.size();
        for (int i2 = 0; i2 < size; i2++) {
            ((d) this.f3109d0.get(i2)).z(z2, z3);
        }
    }
}
