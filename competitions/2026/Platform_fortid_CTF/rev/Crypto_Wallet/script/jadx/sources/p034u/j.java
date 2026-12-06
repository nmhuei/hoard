package p034u;

import java.util.ArrayList;
import p030s.h;
import p032t.c;
import p032t.d;
import p032t.i;

/* JADX INFO: loaded from: classes.dex */
public final class j extends m {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public static final int[] f3225k = new int[2];

    public static void m(int[] iArr, int i2, int i3, int i4, int i5, float f, int i6) {
        int i7 = i3 - i2;
        int i8 = i5 - i4;
        if (i6 != -1) {
            if (i6 == 0) {
                iArr[0] = (int) ((i8 * f) + 0.5f);
                iArr[1] = i8;
                return;
            } else {
                if (i6 != 1) {
                    return;
                }
                iArr[0] = i7;
                iArr[1] = (int) ((i7 * f) + 0.5f);
                return;
            }
        }
        int i9 = (int) ((i8 * f) + 0.5f);
        int i10 = (int) ((i7 / f) + 0.5f);
        if (i9 <= i7) {
            iArr[0] = i9;
            iArr[1] = i8;
        } else if (i10 <= i8) {
            iArr[0] = i7;
            iArr[1] = i10;
        }
    }

    /* JADX WARN: Code duplicated, block: B:118:0x0267  */
    /* JADX WARN: Code duplicated, block: B:120:0x0276  */
    @Override // p034u.d
    public final void a(d dVar) {
        int iG;
        int i2;
        int iG2;
        float f;
        float f2;
        float f3;
        int i3;
        if (h.a(this.f3235j) == 3) {
            d dVar2 = this.b;
            l(dVar2.f3106x, dVar2.f3108z, 0);
            return;
        }
        g gVar = this.f3232e;
        boolean z2 = gVar.f3221j;
        f fVar = this.f3233h;
        f fVar2 = this.f3234i;
        if (!z2 && this.f3231d == 3) {
            d dVar3 = this.b;
            int i4 = dVar3.f3092j;
            if (i4 == 2) {
                d dVar4 = dVar3.f3065I;
                if (dVar4 != null) {
                    g gVar2 = dVar4.f3088d.f3232e;
                    if (gVar2.f3221j) {
                        gVar.d((int) ((gVar2.g * dVar3.f3097o) + 0.5f));
                    }
                }
            } else if (i4 == 3) {
                int i5 = dVar3.f3093k;
                if (i5 == 0 || i5 == 3) {
                    l lVar = dVar3.f3089e;
                    f fVar3 = lVar.f3233h;
                    f fVar4 = lVar.f3234i;
                    boolean z3 = dVar3.f3106x.f3056d != null;
                    boolean z4 = dVar3.f3107y.f3056d != null;
                    boolean z5 = dVar3.f3108z.f3056d != null;
                    boolean z6 = dVar3.f3058A.f3056d != null;
                    int i6 = dVar3.f3069M;
                    if (z3 && z4 && z5 && z6) {
                        float f4 = dVar3.f3068L;
                        boolean z7 = fVar3.f3221j;
                        int[] iArr = f3225k;
                        if (z7 && fVar4.f3221j) {
                            if (fVar.f3216c && fVar2.f3216c) {
                                m(iArr, ((f) fVar.f3223l.get(0)).g + fVar.f, ((f) fVar2.f3223l.get(0)).g - fVar2.f, fVar3.g + fVar3.f, fVar4.g - fVar4.f, f4, i6);
                                gVar.d(iArr[0]);
                                this.b.f3089e.f3232e.d(iArr[1]);
                                return;
                            }
                            return;
                        }
                        boolean z8 = fVar.f3221j;
                        ArrayList arrayList = fVar3.f3223l;
                        if (z8 && fVar2.f3221j) {
                            if (!fVar3.f3216c || !fVar4.f3216c) {
                                return;
                            }
                            m(iArr, fVar.g + fVar.f, fVar2.g - fVar2.f, ((f) arrayList.get(0)).g + fVar3.f, ((f) fVar4.f3223l.get(0)).g - fVar4.f, f4, i6);
                            gVar.d(iArr[0]);
                            this.b.f3089e.f3232e.d(iArr[1]);
                        }
                        if (!fVar.f3216c || !fVar2.f3216c || !fVar3.f3216c || !fVar4.f3216c) {
                            return;
                        }
                        m(iArr, ((f) fVar.f3223l.get(0)).g + fVar.f, ((f) fVar2.f3223l.get(0)).g - fVar2.f, ((f) arrayList.get(0)).g + fVar3.f, ((f) fVar4.f3223l.get(0)).g - fVar4.f, f4, i6);
                        gVar.d(iArr[0]);
                        this.b.f3089e.f3232e.d(iArr[1]);
                    } else if (z3 && z5) {
                        if (!fVar.f3216c || !fVar2.f3216c) {
                            return;
                        }
                        float f5 = dVar3.f3068L;
                        int i7 = ((f) fVar.f3223l.get(0)).g + fVar.f;
                        int i8 = ((f) fVar2.f3223l.get(0)).g - fVar2.f;
                        if (i6 == -1 || i6 == 0) {
                            int iG3 = g(i8 - i7, 0);
                            int i9 = (int) ((iG3 * f5) + 0.5f);
                            int iG4 = g(i9, 1);
                            if (i9 != iG4) {
                                iG3 = (int) ((iG4 / f5) + 0.5f);
                            }
                            gVar.d(iG3);
                            this.b.f3089e.f3232e.d(iG4);
                        } else if (i6 == 1) {
                            int iG5 = g(i8 - i7, 0);
                            int i10 = (int) ((iG5 / f5) + 0.5f);
                            int iG6 = g(i10, 1);
                            if (i10 != iG6) {
                                iG5 = (int) ((iG6 * f5) + 0.5f);
                            }
                            gVar.d(iG5);
                            this.b.f3089e.f3232e.d(iG6);
                        }
                    } else if (z4 && z6) {
                        if (!fVar3.f3216c || !fVar4.f3216c) {
                            return;
                        }
                        float f6 = dVar3.f3068L;
                        int i11 = ((f) fVar3.f3223l.get(0)).g + fVar3.f;
                        int i12 = ((f) fVar4.f3223l.get(0)).g - fVar4.f;
                        if (i6 == -1) {
                            iG = g(i12 - i11, 1);
                            i2 = (int) ((iG / f6) + 0.5f);
                            iG2 = g(i2, 0);
                            if (i2 != iG2) {
                                iG = (int) ((iG2 * f6) + 0.5f);
                            }
                            gVar.d(iG2);
                            this.b.f3089e.f3232e.d(iG);
                        } else if (i6 == 0) {
                            int iG7 = g(i12 - i11, 1);
                            int i13 = (int) ((iG7 * f6) + 0.5f);
                            int iG8 = g(i13, 0);
                            if (i13 != iG8) {
                                iG7 = (int) ((iG8 / f6) + 0.5f);
                            }
                            gVar.d(iG8);
                            this.b.f3089e.f3232e.d(iG7);
                        } else if (i6 == 1) {
                            iG = g(i12 - i11, 1);
                            i2 = (int) ((iG / f6) + 0.5f);
                            iG2 = g(i2, 0);
                            if (i2 != iG2) {
                                iG = (int) ((iG2 * f6) + 0.5f);
                            }
                            gVar.d(iG2);
                            this.b.f3089e.f3232e.d(iG);
                        }
                    }
                } else {
                    int i14 = dVar3.f3069M;
                    if (i14 != -1) {
                        if (i14 == 0) {
                            f3 = dVar3.f3089e.f3232e.g / dVar3.f3068L;
                            i3 = (int) (f3 + 0.5f);
                        } else if (i14 != 1) {
                            i3 = 0;
                        } else {
                            f = dVar3.f3089e.f3232e.g;
                            f2 = dVar3.f3068L;
                        }
                        gVar.d(i3);
                    } else {
                        f = dVar3.f3089e.f3232e.g;
                        f2 = dVar3.f3068L;
                    }
                    f3 = f * f2;
                    i3 = (int) (f3 + 0.5f);
                    gVar.d(i3);
                }
            }
        }
        if (fVar.f3216c && fVar2.f3216c) {
            if (fVar.f3221j && fVar2.f3221j && gVar.f3221j) {
                return;
            }
            if (!gVar.f3221j && this.f3231d == 3) {
                d dVar5 = this.b;
                if (dVar5.f3092j == 0 && !dVar5.q()) {
                    f fVar5 = (f) fVar.f3223l.get(0);
                    f fVar6 = (f) fVar2.f3223l.get(0);
                    int i15 = fVar5.g + fVar.f;
                    int i16 = fVar6.g + fVar2.f;
                    fVar.d(i15);
                    fVar2.d(i16);
                    gVar.d(i16 - i15);
                    return;
                }
            }
            if (!gVar.f3221j && this.f3231d == 3 && this.f3229a == 1 && fVar.f3223l.size() > 0 && fVar2.f3223l.size() > 0) {
                int iMin = Math.min((((f) fVar2.f3223l.get(0)).g + fVar2.f) - (((f) fVar.f3223l.get(0)).g + fVar.f), gVar.f3224m);
                d dVar6 = this.b;
                int i17 = dVar6.f3096n;
                int iMax = Math.max(dVar6.f3095m, iMin);
                if (i17 > 0) {
                    iMax = Math.min(i17, iMax);
                }
                gVar.d(iMax);
            }
            if (gVar.f3221j) {
                f fVar7 = (f) fVar.f3223l.get(0);
                f fVar8 = (f) fVar2.f3223l.get(0);
                int i18 = fVar7.g;
                int i19 = fVar.f + i18;
                int i20 = fVar8.g;
                int i21 = fVar2.f + i20;
                float f7 = this.b.f3075S;
                if (fVar7 == fVar8) {
                    f7 = 0.5f;
                } else {
                    i18 = i19;
                    i20 = i21;
                }
                fVar.d((int) ((((i20 - i18) - gVar.g) * f7) + i18 + 0.5f));
                fVar2.d(fVar.g + gVar.g);
            }
        }
    }

    @Override // p034u.m
    public final void d() {
        d dVar;
        d dVar2;
        d dVar3;
        d dVar4;
        d dVar5 = this.b;
        boolean z2 = dVar5.f3083a;
        g gVar = this.f3232e;
        if (z2) {
            gVar.d(dVar5.l());
        }
        boolean z3 = gVar.f3221j;
        f fVar = this.f3234i;
        f fVar2 = this.f3233h;
        if (!z3) {
            d dVar6 = this.b;
            int i2 = dVar6.f3087c0[0];
            this.f3231d = i2;
            if (i2 != 3) {
                if (i2 == 4 && (((dVar4 = dVar6.f3065I) != null && dVar4.f3087c0[0] == 1) || dVar4.f3087c0[0] == 4)) {
                    int iL = (dVar4.l() - this.b.f3106x.c()) - this.b.f3108z.c();
                    j jVar = dVar4.f3088d;
                    m.b(fVar2, jVar.f3233h, this.b.f3106x.c());
                    m.b(fVar, jVar.f3234i, -this.b.f3108z.c());
                    gVar.d(iL);
                    return;
                }
                if (i2 == 1) {
                    gVar.d(dVar6.l());
                }
            }
        } else if (this.f3231d == 4 && (((dVar2 = (dVar = this.b).f3065I) != null && dVar2.f3087c0[0] == 1) || dVar2.f3087c0[0] == 4)) {
            m.b(fVar2, dVar2.f3088d.f3233h, dVar.f3106x.c());
            m.b(fVar, dVar2.f3088d.f3234i, -this.b.f3108z.c());
            return;
        }
        if (gVar.f3221j) {
            d dVar7 = this.b;
            if (dVar7.f3083a) {
                c[] cVarArr = dVar7.F;
                c cVar = cVarArr[0];
                c cVar2 = cVar.f3056d;
                if (cVar2 != null && cVarArr[1].f3056d != null) {
                    if (dVar7.q()) {
                        fVar2.f = this.b.F[0].c();
                        fVar.f = -this.b.F[1].c();
                        return;
                    }
                    f fVarH = m.h(this.b.F[0]);
                    if (fVarH != null) {
                        m.b(fVar2, fVarH, this.b.F[0].c());
                    }
                    f fVarH2 = m.h(this.b.F[1]);
                    if (fVarH2 != null) {
                        m.b(fVar, fVarH2, -this.b.F[1].c());
                    }
                    fVar2.b = true;
                    fVar.b = true;
                    return;
                }
                if (cVar2 != null) {
                    f fVarH3 = m.h(cVar);
                    if (fVarH3 != null) {
                        m.b(fVar2, fVarH3, this.b.F[0].c());
                        m.b(fVar, fVar2, gVar.g);
                        return;
                    }
                    return;
                }
                c cVar3 = cVarArr[1];
                if (cVar3.f3056d != null) {
                    f fVarH4 = m.h(cVar3);
                    if (fVarH4 != null) {
                        m.b(fVar, fVarH4, -this.b.F[1].c());
                        m.b(fVar2, fVar, -gVar.g);
                        return;
                    }
                    return;
                }
                if ((dVar7 instanceof i) || dVar7.f3065I == null || dVar7.g(7).f3056d != null) {
                    return;
                }
                d dVar8 = this.b;
                m.b(fVar2, dVar8.f3065I.f3088d.f3233h, dVar8.m());
                m.b(fVar, fVar2, gVar.g);
                return;
            }
        }
        if (this.f3231d == 3) {
            d dVar9 = this.b;
            int i3 = dVar9.f3092j;
            if (i3 == 2) {
                d dVar10 = dVar9.f3065I;
                if (dVar10 != null) {
                    g gVar2 = dVar10.f3089e.f3232e;
                    gVar.f3223l.add(gVar2);
                    gVar2.f3222k.add(gVar);
                    gVar.b = true;
                    gVar.f3222k.add(fVar2);
                    gVar.f3222k.add(fVar);
                }
            } else if (i3 == 3) {
                if (dVar9.f3093k == 3) {
                    fVar2.f3215a = this;
                    fVar.f3215a = this;
                    l lVar = dVar9.f3089e;
                    lVar.f3233h.f3215a = this;
                    lVar.f3234i.f3215a = this;
                    gVar.f3215a = this;
                    if (dVar9.r()) {
                        gVar.f3223l.add(this.b.f3089e.f3232e);
                        this.b.f3089e.f3232e.f3222k.add(gVar);
                        l lVar2 = this.b.f3089e;
                        lVar2.f3232e.f3215a = this;
                        gVar.f3223l.add(lVar2.f3233h);
                        gVar.f3223l.add(this.b.f3089e.f3234i);
                        this.b.f3089e.f3233h.f3222k.add(gVar);
                        this.b.f3089e.f3234i.f3222k.add(gVar);
                    } else if (this.b.q()) {
                        this.b.f3089e.f3232e.f3223l.add(gVar);
                        gVar.f3222k.add(this.b.f3089e.f3232e);
                    } else {
                        this.b.f3089e.f3232e.f3223l.add(gVar);
                    }
                } else {
                    g gVar3 = dVar9.f3089e.f3232e;
                    gVar.f3223l.add(gVar3);
                    gVar3.f3222k.add(gVar);
                    this.b.f3089e.f3233h.f3222k.add(gVar);
                    this.b.f3089e.f3234i.f3222k.add(gVar);
                    gVar.b = true;
                    gVar.f3222k.add(fVar2);
                    gVar.f3222k.add(fVar);
                    fVar2.f3223l.add(gVar);
                    fVar.f3223l.add(gVar);
                }
            }
        }
        d dVar11 = this.b;
        c[] cVarArr2 = dVar11.F;
        c cVar4 = cVarArr2[0];
        c cVar5 = cVar4.f3056d;
        if (cVar5 != null && cVarArr2[1].f3056d != null) {
            if (dVar11.q()) {
                fVar2.f = this.b.F[0].c();
                fVar.f = -this.b.F[1].c();
                return;
            }
            f fVarH5 = m.h(this.b.F[0]);
            f fVarH6 = m.h(this.b.F[1]);
            fVarH5.b(this);
            fVarH6.b(this);
            this.f3235j = 4;
            return;
        }
        if (cVar5 != null) {
            f fVarH7 = m.h(cVar4);
            if (fVarH7 != null) {
                m.b(fVar2, fVarH7, this.b.F[0].c());
                c(fVar, fVar2, 1, gVar);
                return;
            }
            return;
        }
        c cVar6 = cVarArr2[1];
        if (cVar6.f3056d != null) {
            f fVarH8 = m.h(cVar6);
            if (fVarH8 != null) {
                m.b(fVar, fVarH8, -this.b.F[1].c());
                c(fVar2, fVar, -1, gVar);
                return;
            }
            return;
        }
        if ((dVar11 instanceof i) || (dVar3 = dVar11.f3065I) == null) {
            return;
        }
        m.b(fVar2, dVar3.f3088d.f3233h, dVar11.m());
        c(fVar, fVar2, 1, gVar);
    }

    @Override // p034u.m
    public final void e() {
        f fVar = this.f3233h;
        if (fVar.f3221j) {
            this.b.f3070N = fVar.g;
        }
    }

    @Override // p034u.m
    public final void f() {
        this.f3230c = null;
        this.f3233h.c();
        this.f3234i.c();
        this.f3232e.c();
        this.g = false;
    }

    @Override // p034u.m
    public final boolean k() {
        return this.f3231d != 3 || this.b.f3092j == 0;
    }

    public final void n() {
        this.g = false;
        f fVar = this.f3233h;
        fVar.c();
        fVar.f3221j = false;
        f fVar2 = this.f3234i;
        fVar2.c();
        fVar2.f3221j = false;
        this.f3232e.f3221j = false;
    }

    public final String toString() {
        return "HorizontalRun " + this.b.f3079W;
    }
}
