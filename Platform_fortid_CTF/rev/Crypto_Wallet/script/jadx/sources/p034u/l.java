package p034u;

import p030s.h;
import p032t.c;
import p032t.d;
import p032t.i;

/* JADX INFO: loaded from: classes.dex */
public final class l extends m {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public f f3227k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public a f3228l;

    @Override // p034u.d
    public final void a(d dVar) {
        float f;
        float f2;
        float f3;
        int i2;
        if (h.a(this.f3235j) == 3) {
            d dVar2 = this.b;
            l(dVar2.f3107y, dVar2.f3058A, 1);
            return;
        }
        g gVar = this.f3232e;
        if (gVar.f3216c && !gVar.f3221j && this.f3231d == 3) {
            d dVar3 = this.b;
            int i3 = dVar3.f3093k;
            if (i3 == 2) {
                d dVar4 = dVar3.f3065I;
                if (dVar4 != null) {
                    g gVar2 = dVar4.f3089e.f3232e;
                    if (gVar2.f3221j) {
                        gVar.d((int) ((gVar2.g * dVar3.f3100r) + 0.5f));
                    }
                }
            } else if (i3 == 3) {
                g gVar3 = dVar3.f3088d.f3232e;
                if (gVar3.f3221j) {
                    int i4 = dVar3.f3069M;
                    if (i4 != -1) {
                        if (i4 == 0) {
                            f3 = gVar3.g * dVar3.f3068L;
                            i2 = (int) (f3 + 0.5f);
                        } else if (i4 != 1) {
                            i2 = 0;
                        } else {
                            f = gVar3.g;
                            f2 = dVar3.f3068L;
                        }
                        gVar.d(i2);
                    } else {
                        f = gVar3.g;
                        f2 = dVar3.f3068L;
                    }
                    f3 = f / f2;
                    i2 = (int) (f3 + 0.5f);
                    gVar.d(i2);
                }
            }
        }
        f fVar = this.f3233h;
        if (fVar.f3216c) {
            f fVar2 = this.f3234i;
            if (fVar2.f3216c) {
                if (fVar.f3221j && fVar2.f3221j && gVar.f3221j) {
                    return;
                }
                if (!gVar.f3221j && this.f3231d == 3) {
                    d dVar5 = this.b;
                    if (dVar5.f3092j == 0 && !dVar5.r()) {
                        f fVar3 = (f) fVar.f3223l.get(0);
                        f fVar4 = (f) fVar2.f3223l.get(0);
                        int i5 = fVar3.g + fVar.f;
                        int i6 = fVar4.g + fVar2.f;
                        fVar.d(i5);
                        fVar2.d(i6);
                        gVar.d(i6 - i5);
                        return;
                    }
                }
                if (!gVar.f3221j && this.f3231d == 3 && this.f3229a == 1 && fVar.f3223l.size() > 0 && fVar2.f3223l.size() > 0) {
                    f fVar5 = (f) fVar.f3223l.get(0);
                    int i7 = (((f) fVar2.f3223l.get(0)).g + fVar2.f) - (fVar5.g + fVar.f);
                    int i8 = gVar.f3224m;
                    if (i7 < i8) {
                        gVar.d(i7);
                    } else {
                        gVar.d(i8);
                    }
                }
                if (gVar.f3221j && fVar.f3223l.size() > 0 && fVar2.f3223l.size() > 0) {
                    f fVar6 = (f) fVar.f3223l.get(0);
                    f fVar7 = (f) fVar2.f3223l.get(0);
                    int i9 = fVar6.g;
                    int i10 = fVar.f + i9;
                    int i11 = fVar7.g;
                    int i12 = fVar2.f + i11;
                    float f4 = this.b.f3076T;
                    if (fVar6 == fVar7) {
                        f4 = 0.5f;
                    } else {
                        i9 = i10;
                        i11 = i12;
                    }
                    fVar.d((int) ((((i11 - i9) - gVar.g) * f4) + i9 + 0.5f));
                    fVar2.d(fVar.g + gVar.g);
                }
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
            gVar.d(dVar5.i());
        }
        boolean z3 = gVar.f3221j;
        f fVar = this.f3234i;
        f fVar2 = this.f3233h;
        if (!z3) {
            d dVar6 = this.b;
            this.f3231d = dVar6.f3087c0[1];
            if (dVar6.f3105w) {
                this.f3228l = new a(this);
            }
            int i2 = this.f3231d;
            if (i2 != 3) {
                if (i2 == 4 && (dVar4 = this.b.f3065I) != null && dVar4.f3087c0[1] == 1) {
                    int i3 = (dVar4.i() - this.b.f3107y.c()) - this.b.f3058A.c();
                    l lVar = dVar4.f3089e;
                    m.b(fVar2, lVar.f3233h, this.b.f3107y.c());
                    m.b(fVar, lVar.f3234i, -this.b.f3058A.c());
                    gVar.d(i3);
                    return;
                }
                if (i2 == 1) {
                    gVar.d(this.b.i());
                }
            }
        } else if (this.f3231d == 4 && (dVar2 = (dVar = this.b).f3065I) != null && dVar2.f3087c0[1] == 1) {
            l lVar2 = dVar2.f3089e;
            m.b(fVar2, lVar2.f3233h, dVar.f3107y.c());
            m.b(fVar, lVar2.f3234i, -this.b.f3058A.c());
            return;
        }
        boolean z4 = gVar.f3221j;
        f fVar3 = this.f3227k;
        if (z4) {
            d dVar7 = this.b;
            if (dVar7.f3083a) {
                c[] cVarArr = dVar7.F;
                c cVar = cVarArr[2];
                c cVar2 = cVar.f3056d;
                if (cVar2 != null && cVarArr[3].f3056d != null) {
                    if (dVar7.r()) {
                        fVar2.f = this.b.F[2].c();
                        fVar.f = -this.b.F[3].c();
                    } else {
                        f fVarH = m.h(this.b.F[2]);
                        if (fVarH != null) {
                            m.b(fVar2, fVarH, this.b.F[2].c());
                        }
                        f fVarH2 = m.h(this.b.F[3]);
                        if (fVarH2 != null) {
                            m.b(fVar, fVarH2, -this.b.F[3].c());
                        }
                        fVar2.b = true;
                        fVar.b = true;
                    }
                    d dVar8 = this.b;
                    if (dVar8.f3105w) {
                        m.b(fVar3, fVar2, dVar8.f3072P);
                        return;
                    }
                    return;
                }
                if (cVar2 != null) {
                    f fVarH3 = m.h(cVar);
                    if (fVarH3 != null) {
                        m.b(fVar2, fVarH3, this.b.F[2].c());
                        m.b(fVar, fVar2, gVar.g);
                        d dVar9 = this.b;
                        if (dVar9.f3105w) {
                            m.b(fVar3, fVar2, dVar9.f3072P);
                            return;
                        }
                        return;
                    }
                    return;
                }
                c cVar3 = cVarArr[3];
                if (cVar3.f3056d != null) {
                    f fVarH4 = m.h(cVar3);
                    if (fVarH4 != null) {
                        m.b(fVar, fVarH4, -this.b.F[3].c());
                        m.b(fVar2, fVar, -gVar.g);
                    }
                    d dVar10 = this.b;
                    if (dVar10.f3105w) {
                        m.b(fVar3, fVar2, dVar10.f3072P);
                        return;
                    }
                    return;
                }
                c cVar4 = cVarArr[4];
                if (cVar4.f3056d != null) {
                    f fVarH5 = m.h(cVar4);
                    if (fVarH5 != null) {
                        m.b(fVar3, fVarH5, 0);
                        m.b(fVar2, fVar3, -this.b.f3072P);
                        m.b(fVar, fVar2, gVar.g);
                        return;
                    }
                    return;
                }
                if ((dVar7 instanceof i) || dVar7.f3065I == null || dVar7.g(7).f3056d != null) {
                    return;
                }
                d dVar11 = this.b;
                m.b(fVar2, dVar11.f3065I.f3089e.f3233h, dVar11.n());
                m.b(fVar, fVar2, gVar.g);
                d dVar12 = this.b;
                if (dVar12.f3105w) {
                    m.b(fVar3, fVar2, dVar12.f3072P);
                    return;
                }
                return;
            }
        }
        if (z4 || this.f3231d != 3) {
            gVar.b(this);
        } else {
            d dVar13 = this.b;
            int i4 = dVar13.f3093k;
            if (i4 == 2) {
                d dVar14 = dVar13.f3065I;
                if (dVar14 != null) {
                    g gVar2 = dVar14.f3089e.f3232e;
                    gVar.f3223l.add(gVar2);
                    gVar2.f3222k.add(gVar);
                    gVar.b = true;
                    gVar.f3222k.add(fVar2);
                    gVar.f3222k.add(fVar);
                }
            } else if (i4 == 3 && !dVar13.r()) {
                d dVar15 = this.b;
                if (dVar15.f3092j != 3) {
                    g gVar3 = dVar15.f3088d.f3232e;
                    gVar.f3223l.add(gVar3);
                    gVar3.f3222k.add(gVar);
                    gVar.b = true;
                    gVar.f3222k.add(fVar2);
                    gVar.f3222k.add(fVar);
                }
            }
        }
        d dVar16 = this.b;
        c[] cVarArr2 = dVar16.F;
        c cVar5 = cVarArr2[2];
        c cVar6 = cVar5.f3056d;
        if (cVar6 != null && cVarArr2[3].f3056d != null) {
            if (dVar16.r()) {
                fVar2.f = this.b.F[2].c();
                fVar.f = -this.b.F[3].c();
            } else {
                f fVarH6 = m.h(this.b.F[2]);
                f fVarH7 = m.h(this.b.F[3]);
                fVarH6.b(this);
                fVarH7.b(this);
                this.f3235j = 4;
            }
            if (this.b.f3105w) {
                c(fVar3, fVar2, 1, this.f3228l);
            }
        } else if (cVar6 != null) {
            f fVarH8 = m.h(cVar5);
            if (fVarH8 != null) {
                m.b(fVar2, fVarH8, this.b.F[2].c());
                c(fVar, fVar2, 1, gVar);
                if (this.b.f3105w) {
                    c(fVar3, fVar2, 1, this.f3228l);
                }
                if (this.f3231d == 3) {
                    d dVar17 = this.b;
                    if (dVar17.f3068L > 0.0f) {
                        j jVar = dVar17.f3088d;
                        if (jVar.f3231d == 3) {
                            jVar.f3232e.f3222k.add(gVar);
                            gVar.f3223l.add(this.b.f3088d.f3232e);
                            gVar.f3215a = this;
                        }
                    }
                }
            }
        } else {
            c cVar7 = cVarArr2[3];
            if (cVar7.f3056d != null) {
                f fVarH9 = m.h(cVar7);
                if (fVarH9 != null) {
                    m.b(fVar, fVarH9, -this.b.F[3].c());
                    c(fVar2, fVar, -1, gVar);
                    if (this.b.f3105w) {
                        c(fVar3, fVar2, 1, this.f3228l);
                    }
                }
            } else {
                c cVar8 = cVarArr2[4];
                if (cVar8.f3056d != null) {
                    f fVarH10 = m.h(cVar8);
                    if (fVarH10 != null) {
                        m.b(fVar3, fVarH10, 0);
                        c(fVar2, fVar3, -1, this.f3228l);
                        c(fVar, fVar2, 1, gVar);
                    }
                } else if (!(dVar16 instanceof i) && (dVar3 = dVar16.f3065I) != null) {
                    m.b(fVar2, dVar3.f3089e.f3233h, dVar16.n());
                    c(fVar, fVar2, 1, gVar);
                    if (this.b.f3105w) {
                        c(fVar3, fVar2, 1, this.f3228l);
                    }
                    if (this.f3231d == 3) {
                        d dVar18 = this.b;
                        if (dVar18.f3068L > 0.0f) {
                            j jVar2 = dVar18.f3088d;
                            if (jVar2.f3231d == 3) {
                                jVar2.f3232e.f3222k.add(gVar);
                                gVar.f3223l.add(this.b.f3088d.f3232e);
                                gVar.f3215a = this;
                            }
                        }
                    }
                }
            }
        }
        if (gVar.f3223l.size() == 0) {
            gVar.f3216c = true;
        }
    }

    @Override // p034u.m
    public final void e() {
        f fVar = this.f3233h;
        if (fVar.f3221j) {
            this.b.f3071O = fVar.g;
        }
    }

    @Override // p034u.m
    public final void f() {
        this.f3230c = null;
        this.f3233h.c();
        this.f3234i.c();
        this.f3227k.c();
        this.f3232e.c();
        this.g = false;
    }

    @Override // p034u.m
    public final boolean k() {
        return this.f3231d != 3 || this.b.f3093k == 0;
    }

    public final void m() {
        this.g = false;
        f fVar = this.f3233h;
        fVar.c();
        fVar.f3221j = false;
        f fVar2 = this.f3234i;
        fVar2.c();
        fVar2.f3221j = false;
        f fVar3 = this.f3227k;
        fVar3.c();
        fVar3.f3221j = false;
        this.f3232e.f3221j = false;
    }

    public final String toString() {
        return "VerticalRun " + this.b.f3079W;
    }
}
