package p032t;

import java.util.ArrayList;
import p030s.e;
import p034u.b;
import p036v.f;

/* JADX INFO: loaded from: classes.dex */
public final class g extends i {
    public float A0;

    /* JADX INFO: renamed from: B0, reason: collision with root package name */
    public float f3138B0;

    /* JADX INFO: renamed from: C0, reason: collision with root package name */
    public int f3139C0;

    /* JADX INFO: renamed from: D0, reason: collision with root package name */
    public int f3140D0;

    /* JADX INFO: renamed from: E0, reason: collision with root package name */
    public int f3141E0;

    /* JADX INFO: renamed from: F0, reason: collision with root package name */
    public int f3142F0;

    /* JADX INFO: renamed from: G0, reason: collision with root package name */
    public int f3143G0;

    /* JADX INFO: renamed from: H0, reason: collision with root package name */
    public int f3144H0;

    /* JADX INFO: renamed from: I0, reason: collision with root package name */
    public int f3145I0;

    /* JADX INFO: renamed from: J0, reason: collision with root package name */
    public ArrayList f3146J0;

    /* JADX INFO: renamed from: K0, reason: collision with root package name */
    public d[] f3147K0;

    /* JADX INFO: renamed from: L0, reason: collision with root package name */
    public d[] f3148L0;

    /* JADX INFO: renamed from: M0, reason: collision with root package name */
    public int[] f3149M0;

    /* JADX INFO: renamed from: N0, reason: collision with root package name */
    public d[] f3150N0;

    /* JADX INFO: renamed from: O0, reason: collision with root package name */
    public int f3151O0;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public int f3152f0;
    public int g0;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public int f3153h0;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public int f3154i0;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public int f3155j0;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public int f3156k0;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public boolean f3157l0;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public int f3158m0;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public int f3159n0;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public b f3160o0;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public f f3161p0;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public int f3162q0;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public int f3163r0;

    /* JADX INFO: renamed from: s0, reason: collision with root package name */
    public int f3164s0;

    /* JADX INFO: renamed from: t0, reason: collision with root package name */
    public int f3165t0;

    /* JADX INFO: renamed from: u0, reason: collision with root package name */
    public int f3166u0;
    public int v0;

    /* JADX INFO: renamed from: w0, reason: collision with root package name */
    public float f3167w0;

    /* JADX INFO: renamed from: x0, reason: collision with root package name */
    public float f3168x0;

    /* JADX INFO: renamed from: y0, reason: collision with root package name */
    public float f3169y0;

    /* JADX INFO: renamed from: z0, reason: collision with root package name */
    public float f3170z0;

    @Override // p032t.i
    public final void B() {
        for (int i2 = 0; i2 < this.f3176e0; i2++) {
            d dVar = this.f3175d0[i2];
        }
    }

    public final int C(d dVar, int i2) {
        if (dVar == null) {
            return 0;
        }
        int[] iArr = dVar.f3087c0;
        if (iArr[1] == 3) {
            int i3 = dVar.f3093k;
            if (i3 == 0) {
                return 0;
            }
            if (i3 == 2) {
                int i4 = (int) (dVar.f3100r * i2);
                if (i4 != dVar.i()) {
                    E(iArr[0], dVar.l(), 1, i4, dVar);
                }
                return i4;
            }
            if (i3 == 1) {
                return dVar.i();
            }
            if (i3 == 3) {
                return (int) ((dVar.l() * dVar.f3068L) + 0.5f);
            }
        }
        return dVar.i();
    }

    public final int D(d dVar, int i2) {
        if (dVar == null) {
            return 0;
        }
        int[] iArr = dVar.f3087c0;
        if (iArr[0] == 3) {
            int i3 = dVar.f3092j;
            if (i3 == 0) {
                return 0;
            }
            if (i3 == 2) {
                int i4 = (int) (dVar.f3097o * i2);
                if (i4 != dVar.l()) {
                    E(1, i4, iArr[1], dVar.i(), dVar);
                }
                return i4;
            }
            if (i3 == 1) {
                return dVar.l();
            }
            if (i3 == 3) {
                return (int) ((dVar.i() * dVar.f3068L) + 0.5f);
            }
        }
        return dVar.l();
    }

    public final void E(int i2, int i3, int i4, int i5, d dVar) {
        f fVar;
        d dVar2;
        while (true) {
            fVar = this.f3161p0;
            if (fVar != null || (dVar2 = this.f3065I) == null) {
                break;
            } else {
                this.f3161p0 = ((e) dVar2).g0;
            }
        }
        b bVar = this.f3160o0;
        bVar.f3201a = i2;
        bVar.b = i4;
        bVar.f3202c = i3;
        bVar.f3203d = i5;
        fVar.a(dVar, bVar);
        dVar.y(bVar.f3204e);
        dVar.v(bVar.f);
        dVar.f3105w = bVar.f3205h;
        int i6 = bVar.g;
        dVar.f3072P = i6;
        dVar.f3105w = i6 > 0;
    }

    @Override // p032t.d
    public final void a(e eVar) {
        d dVar;
        super.a(eVar);
        d dVar2 = this.f3065I;
        boolean z2 = dVar2 != null ? ((e) dVar2).f3112h0 : false;
        int i2 = this.f3143G0;
        ArrayList arrayList = this.f3146J0;
        if (i2 != 0) {
            if (i2 == 1) {
                int size = arrayList.size();
                int i3 = 0;
                while (i3 < size) {
                    ((f) arrayList.get(i3)).b(i3, z2, i3 == size + (-1));
                    i3++;
                }
            } else if (i2 == 2 && this.f3149M0 != null && this.f3148L0 != null && this.f3147K0 != null) {
                for (int i4 = 0; i4 < this.f3151O0; i4++) {
                    this.f3150N0[i4].t();
                }
                int[] iArr = this.f3149M0;
                int i5 = iArr[0];
                int i6 = iArr[1];
                d dVar3 = null;
                for (int i7 = 0; i7 < i5; i7++) {
                    d dVar4 = this.f3148L0[z2 ? (i5 - i7) - 1 : i7];
                    if (dVar4 != null && dVar4.f3078V != 8) {
                        c cVar = dVar4.f3106x;
                        if (i7 == 0) {
                            dVar4.e(cVar, this.f3106x, this.f3155j0);
                            dVar4.f3080X = this.f3162q0;
                            dVar4.f3075S = this.f3167w0;
                        }
                        if (i7 == i5 - 1) {
                            dVar4.e(dVar4.f3108z, this.f3108z, this.f3156k0);
                        }
                        if (i7 > 0) {
                            dVar4.e(cVar, dVar3.f3108z, this.f3139C0);
                            dVar3.e(dVar3.f3108z, cVar, 0);
                        }
                        dVar3 = dVar4;
                    }
                }
                for (int i8 = 0; i8 < i6; i8++) {
                    d dVar5 = this.f3147K0[i8];
                    if (dVar5 != null && dVar5.f3078V != 8) {
                        c cVar2 = dVar5.f3107y;
                        if (i8 == 0) {
                            dVar5.e(cVar2, this.f3107y, this.f3152f0);
                            dVar5.f3081Y = this.f3163r0;
                            dVar5.f3076T = this.f3168x0;
                        }
                        if (i8 == i6 - 1) {
                            dVar5.e(dVar5.f3058A, this.f3058A, this.g0);
                        }
                        if (i8 > 0) {
                            dVar5.e(cVar2, dVar3.f3058A, this.f3140D0);
                            dVar3.e(dVar3.f3058A, cVar2, 0);
                        }
                        dVar3 = dVar5;
                    }
                }
                for (int i9 = 0; i9 < i5; i9++) {
                    for (int i10 = 0; i10 < i6; i10++) {
                        int i11 = (i10 * i5) + i9;
                        if (this.f3145I0 == 1) {
                            i11 = (i9 * i6) + i10;
                        }
                        d[] dVarArr = this.f3150N0;
                        if (i11 < dVarArr.length && (dVar = dVarArr[i11]) != null && dVar.f3078V != 8) {
                            d dVar6 = this.f3148L0[i9];
                            d dVar7 = this.f3147K0[i10];
                            if (dVar != dVar6) {
                                dVar.e(dVar.f3106x, dVar6.f3106x, 0);
                                dVar.e(dVar.f3108z, dVar6.f3108z, 0);
                            }
                            if (dVar != dVar7) {
                                dVar.e(dVar.f3107y, dVar7.f3107y, 0);
                                dVar.e(dVar.f3058A, dVar7.f3058A, 0);
                            }
                        }
                    }
                }
            }
        } else if (arrayList.size() > 0) {
            ((f) arrayList.get(0)).b(0, z2, true);
        }
        this.f3157l0 = false;
    }
}
