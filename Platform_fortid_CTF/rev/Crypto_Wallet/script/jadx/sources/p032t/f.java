package p032t;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3123a;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public c f3125d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public c f3126e;
    public c f;
    public c g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f3127h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f3128i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f3129j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f3130k;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f3136q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final /* synthetic */ g f3137r;
    public d b = null;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f3124c = 0;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f3131l = 0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f3132m = 0;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f3133n = 0;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f3134o = 0;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f3135p = 0;

    public f(g gVar, int i2, c cVar, c cVar2, c cVar3, c cVar4, int i3) {
        this.f3137r = gVar;
        this.f3127h = 0;
        this.f3128i = 0;
        this.f3129j = 0;
        this.f3130k = 0;
        this.f3136q = 0;
        this.f3123a = i2;
        this.f3125d = cVar;
        this.f3126e = cVar2;
        this.f = cVar3;
        this.g = cVar4;
        this.f3127h = gVar.f3155j0;
        this.f3128i = gVar.f3152f0;
        this.f3129j = gVar.f3156k0;
        this.f3130k = gVar.g0;
        this.f3136q = i3;
    }

    public final void a(d dVar) {
        int i2 = this.f3123a;
        g gVar = this.f3137r;
        if (i2 == 0) {
            int iD = gVar.D(dVar, this.f3136q);
            if (dVar.f3087c0[0] == 3) {
                this.f3135p++;
                iD = 0;
            }
            this.f3131l = iD + (dVar.f3078V != 8 ? gVar.f3139C0 : 0) + this.f3131l;
            int iC = gVar.C(dVar, this.f3136q);
            if (this.b == null || this.f3124c < iC) {
                this.b = dVar;
                this.f3124c = iC;
                this.f3132m = iC;
            }
        } else {
            int iD2 = gVar.D(dVar, this.f3136q);
            int iC2 = gVar.C(dVar, this.f3136q);
            if (dVar.f3087c0[1] == 3) {
                this.f3135p++;
                iC2 = 0;
            }
            this.f3132m = iC2 + (dVar.f3078V != 8 ? gVar.f3140D0 : 0) + this.f3132m;
            if (this.b == null || this.f3124c < iD2) {
                this.b = dVar;
                this.f3124c = iD2;
                this.f3131l = iD2;
            }
        }
        this.f3134o++;
    }

    public final void b(int i2, boolean z2, boolean z3) {
        g gVar;
        int i3;
        d dVar;
        char c2;
        int i4;
        int i5;
        int i6;
        int i7 = this.f3134o;
        int i8 = 0;
        while (true) {
            gVar = this.f3137r;
            if (i8 >= i7 || (i6 = this.f3133n + i8) >= gVar.f3151O0) {
                break;
            }
            d dVar2 = gVar.f3150N0[i6];
            if (dVar2 != null) {
                dVar2.t();
            }
            i8++;
        }
        if (i7 == 0 || this.b == null) {
            return;
        }
        boolean z4 = z3 && i2 == 0;
        int i9 = -1;
        int i10 = -1;
        for (int i11 = 0; i11 < i7; i11++) {
            int i12 = this.f3133n + (z2 ? (i7 - 1) - i11 : i11);
            if (i12 >= gVar.f3151O0) {
                break;
            }
            if (gVar.f3150N0[i12].f3078V == 0) {
                if (i9 == -1) {
                    i9 = i11;
                }
                i10 = i11;
            }
        }
        if (this.f3123a != 0) {
            d dVar3 = this.b;
            dVar3.f3080X = gVar.f3162q0;
            int i13 = this.f3127h;
            if (i2 > 0) {
                i13 += gVar.f3139C0;
            }
            c cVar = dVar3.f3106x;
            c cVar2 = dVar3.f3108z;
            if (z2) {
                cVar2.a(this.f, i13);
                if (z3) {
                    cVar.a(this.f3125d, this.f3129j);
                }
                if (i2 > 0) {
                    this.f.b.f3106x.a(cVar2, 0);
                }
            } else {
                cVar.a(this.f3125d, i13);
                if (z3) {
                    cVar2.a(this.f, this.f3129j);
                }
                if (i2 > 0) {
                    this.f3125d.b.f3108z.a(cVar, 0);
                }
            }
            int i14 = 0;
            d dVar4 = null;
            while (i14 < i7) {
                int i15 = this.f3133n + i14;
                if (i15 >= gVar.f3151O0) {
                    return;
                }
                d dVar5 = gVar.f3150N0[i15];
                if (i14 == 0) {
                    dVar5.e(dVar5.f3107y, this.f3126e, this.f3128i);
                    int i16 = gVar.f3163r0;
                    float f = gVar.f3168x0;
                    if (this.f3133n == 0) {
                        int i17 = gVar.f3165t0;
                        i3 = -1;
                        if (i17 != -1) {
                            f = gVar.f3170z0;
                        }
                        i16 = i17;
                        dVar5.f3081Y = i16;
                        dVar5.f3076T = f;
                    } else {
                        i3 = -1;
                    }
                    if (z3 && (i17 = gVar.v0) != i3) {
                        f = gVar.f3138B0;
                        i16 = i17;
                    }
                    dVar5.f3081Y = i16;
                    dVar5.f3076T = f;
                }
                if (i14 == i7 - 1) {
                    dVar5.e(dVar5.f3058A, this.g, this.f3130k);
                }
                if (dVar4 != null) {
                    c cVar3 = dVar5.f3107y;
                    int i18 = gVar.f3140D0;
                    c cVar4 = dVar4.f3058A;
                    cVar3.a(cVar4, i18);
                    c cVar5 = dVar5.f3107y;
                    if (i14 == i9) {
                        int i19 = this.f3128i;
                        if (cVar5.f()) {
                            cVar5.f = i19;
                        }
                    }
                    cVar4.a(cVar5, 0);
                    if (i14 == i10 + 1) {
                        int i20 = this.f3130k;
                        if (cVar4.f()) {
                            cVar4.f = i20;
                        }
                    }
                }
                if (dVar5 != dVar3) {
                    if (z2) {
                        int i21 = gVar.f3141E0;
                        if (i21 == 0) {
                            dVar5.f3108z.a(cVar2, 0);
                        } else if (i21 == 1) {
                            dVar5.f3106x.a(cVar, 0);
                        } else if (i21 == 2) {
                            dVar5.f3106x.a(cVar, 0);
                            dVar5.f3108z.a(cVar2, 0);
                        }
                    } else {
                        int i22 = gVar.f3141E0;
                        if (i22 == 0) {
                            dVar5.f3106x.a(cVar, 0);
                        } else if (i22 == 1) {
                            dVar5.f3108z.a(cVar2, 0);
                        } else if (i22 == 2) {
                            if (z4) {
                                dVar5.f3106x.a(this.f3125d, this.f3127h);
                                dVar5.f3108z.a(this.f, this.f3129j);
                            } else {
                                dVar5.f3106x.a(cVar, 0);
                                dVar5.f3108z.a(cVar2, 0);
                            }
                        }
                    }
                }
                i14++;
                dVar4 = dVar5;
            }
            return;
        }
        d dVar6 = this.b;
        dVar6.f3081Y = gVar.f3163r0;
        int i23 = this.f3128i;
        if (i2 > 0) {
            i23 += gVar.f3140D0;
        }
        c cVar6 = this.f3126e;
        c cVar7 = dVar6.f3107y;
        cVar7.a(cVar6, i23);
        c cVar8 = dVar6.f3058A;
        if (z3) {
            cVar8.a(this.g, this.f3130k);
        }
        if (i2 > 0) {
            this.f3126e.b.f3058A.a(cVar7, 0);
        }
        if (gVar.f3142F0 != 3 || dVar6.f3105w) {
            dVar = dVar6;
            break;
        }
        int i24 = 0;
        while (true) {
            if (i24 < i7) {
                int i25 = this.f3133n + (z2 ? (i7 - 1) - i24 : i24);
                if (i25 < gVar.f3151O0) {
                    dVar = gVar.f3150N0[i25];
                    if (dVar.f3105w) {
                        break;
                    } else {
                        i24++;
                    }
                }
            }
            dVar = dVar6;
            break;
        }
        int i26 = 0;
        d dVar7 = null;
        while (i26 < i7) {
            int i27 = z2 ? (i7 - 1) - i26 : i26;
            int i28 = this.f3133n + i27;
            if (i28 >= gVar.f3151O0) {
                return;
            }
            d dVar8 = gVar.f3150N0[i28];
            if (i26 == 0) {
                dVar8.e(dVar8.f3106x, this.f3125d, this.f3127h);
            }
            if (i27 == 0) {
                int i29 = gVar.f3162q0;
                float f2 = gVar.f3167w0;
                if (this.f3133n == 0) {
                    int i30 = gVar.f3164s0;
                    i4 = -1;
                    if (i30 != -1) {
                        f2 = gVar.f3169y0;
                    }
                    i5 = i30;
                    dVar8.f3080X = i5;
                    dVar8.f3075S = f2;
                } else {
                    i4 = -1;
                }
                if (!z3 || (i30 = gVar.f3166u0) == i4) {
                    i5 = i29;
                } else {
                    f2 = gVar.A0;
                    i5 = i30;
                }
                dVar8.f3080X = i5;
                dVar8.f3075S = f2;
            }
            if (i26 == i7 - 1) {
                dVar8.e(dVar8.f3108z, this.f, this.f3129j);
            }
            if (dVar7 != null) {
                c cVar9 = dVar8.f3106x;
                int i31 = gVar.f3139C0;
                c cVar10 = dVar7.f3108z;
                cVar9.a(cVar10, i31);
                c cVar11 = dVar8.f3106x;
                if (i26 == i9) {
                    int i32 = this.f3127h;
                    if (cVar11.f()) {
                        cVar11.f = i32;
                    }
                }
                cVar10.a(cVar11, 0);
                if (i26 == i10 + 1) {
                    int i33 = this.f3129j;
                    if (cVar10.f()) {
                        cVar10.f = i33;
                    }
                }
            }
            if (dVar8 != dVar6) {
                int i34 = gVar.f3142F0;
                c2 = 3;
                if (i34 == 3 && dVar.f3105w && dVar8 != dVar && dVar8.f3105w) {
                    dVar8.f3059B.a(dVar.f3059B, 0);
                } else if (i34 == 0) {
                    dVar8.f3107y.a(cVar7, 0);
                } else if (i34 == 1) {
                    dVar8.f3058A.a(cVar8, 0);
                } else if (z4) {
                    dVar8.f3107y.a(this.f3126e, this.f3128i);
                    dVar8.f3058A.a(this.g, this.f3130k);
                } else {
                    dVar8.f3107y.a(cVar7, 0);
                    dVar8.f3058A.a(cVar8, 0);
                }
            } else {
                c2 = 3;
            }
            i26++;
            dVar7 = dVar8;
        }
    }

    public final int c() {
        return this.f3123a == 1 ? this.f3132m - this.f3137r.f3140D0 : this.f3132m;
    }

    public final int d() {
        return this.f3123a == 0 ? this.f3131l - this.f3137r.f3139C0 : this.f3131l;
    }

    public final void e(int i2) {
        g gVar;
        int i3;
        int i4 = this.f3135p;
        if (i4 == 0) {
            return;
        }
        int i5 = this.f3134o;
        int i6 = i2 / i4;
        int i7 = 0;
        while (true) {
            gVar = this.f3137r;
            if (i7 >= i5 || (i3 = this.f3133n + i7) >= gVar.f3151O0) {
                break;
            }
            d dVar = gVar.f3150N0[i3];
            if (this.f3123a == 0) {
                if (dVar != null) {
                    int[] iArr = dVar.f3087c0;
                    if (iArr[0] == 3 && dVar.f3092j == 0) {
                        gVar.E(1, i6, iArr[1], dVar.i(), dVar);
                    }
                }
            } else if (dVar != null) {
                int[] iArr2 = dVar.f3087c0;
                if (iArr2[1] == 3 && dVar.f3093k == 0) {
                    gVar.E(iArr2[0], dVar.l(), 1, i6, dVar);
                }
            }
            i7++;
        }
        this.f3131l = 0;
        this.f3132m = 0;
        this.b = null;
        this.f3124c = 0;
        int i8 = this.f3134o;
        for (int i9 = 0; i9 < i8; i9++) {
            int i10 = this.f3133n + i9;
            if (i10 >= gVar.f3151O0) {
                return;
            }
            d dVar2 = gVar.f3150N0[i10];
            if (this.f3123a == 0) {
                int iL = dVar2.l();
                int i11 = gVar.f3139C0;
                if (dVar2.f3078V == 8) {
                    i11 = 0;
                }
                this.f3131l = iL + i11 + this.f3131l;
                int iC = gVar.C(dVar2, this.f3136q);
                if (this.b == null || this.f3124c < iC) {
                    this.b = dVar2;
                    this.f3124c = iC;
                    this.f3132m = iC;
                }
            } else {
                int iD = gVar.D(dVar2, this.f3136q);
                int iC2 = gVar.C(dVar2, this.f3136q);
                int i12 = gVar.f3140D0;
                if (dVar2.f3078V == 8) {
                    i12 = 0;
                }
                this.f3132m = iC2 + i12 + this.f3132m;
                if (this.b == null || this.f3124c < iD) {
                    this.b = dVar2;
                    this.f3124c = iD;
                    this.f3131l = iD;
                }
            }
        }
    }

    public final void f(int i2, c cVar, c cVar2, c cVar3, c cVar4, int i3, int i4, int i5, int i6, int i7) {
        this.f3123a = i2;
        this.f3125d = cVar;
        this.f3126e = cVar2;
        this.f = cVar3;
        this.g = cVar4;
        this.f3127h = i3;
        this.f3128i = i4;
        this.f3129j = i5;
        this.f3130k = i6;
        this.f3136q = i7;
    }
}
