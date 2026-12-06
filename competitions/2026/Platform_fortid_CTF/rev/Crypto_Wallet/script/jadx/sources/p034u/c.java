package p034u;

import java.util.ArrayList;
import java.util.Iterator;
import p032t.d;
import p032t.e;

/* JADX INFO: loaded from: classes.dex */
public final class c extends m {

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final ArrayList f3208k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f3209l;

    public c(d dVar, int i2) {
        d dVar2;
        super(dVar);
        this.f3208k = new ArrayList();
        this.f = i2;
        d dVar3 = this.b;
        d dVarK = dVar3.k(i2);
        while (true) {
            d dVar4 = dVarK;
            dVar2 = dVar3;
            dVar3 = dVar4;
            if (dVar3 == null) {
                break;
            } else {
                dVarK = dVar3.k(this.f);
            }
        }
        this.b = dVar2;
        int i3 = this.f;
        m mVar = i3 == 0 ? dVar2.f3088d : i3 == 1 ? dVar2.f3089e : null;
        ArrayList<m> arrayList = this.f3208k;
        arrayList.add(mVar);
        d dVarJ = dVar2.j(this.f);
        while (dVarJ != null) {
            int i4 = this.f;
            arrayList.add(i4 == 0 ? dVarJ.f3088d : i4 == 1 ? dVarJ.f3089e : null);
            dVarJ = dVarJ.j(this.f);
        }
        for (m mVar2 : arrayList) {
            int i5 = this.f;
            if (i5 == 0) {
                mVar2.b.b = this;
            } else if (i5 == 1) {
                mVar2.b.f3086c = this;
            }
        }
        if (this.f == 0 && ((e) this.b.f3065I).f3112h0 && arrayList.size() > 1) {
            this.b = ((m) arrayList.get(arrayList.size() - 1)).b;
        }
        this.f3209l = this.f == 0 ? this.b.f3080X : this.b.f3081Y;
    }

    /* JADX WARN: Code duplicated, block: B:121:0x01c2 A[PHI: r2 r25
      0x01c2: PHI (r2v71 int) = (r2v67 int), (r2v76 int) binds: [B:120:0x01c0, B:111:0x01a0] A[DONT_GENERATE, DONT_INLINE]
      0x01c2: PHI (r25v1 float) = (r25v0 float), (r25v3 float) binds: [B:120:0x01c0, B:111:0x01a0] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Code duplicated, block: B:304:0x00e7 A[ADDED_TO_REGION, REMOVE, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:64:0x00cc  */
    /* JADX WARN: Code duplicated, block: B:66:0x00d9  */
    /* JADX WARN: Code duplicated, block: B:67:0x00dc  */
    /* JADX WARN: Code duplicated, block: B:69:0x00df A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:93:0x0155  */
    @Override // p034u.d
    public final void a(d dVar) {
        int i2;
        int i3;
        ArrayList arrayList;
        int i4;
        int i5;
        int i6;
        int i7;
        float f;
        int i8;
        boolean z2;
        ArrayList arrayList2;
        int i9;
        int i10;
        int i11;
        int i12;
        float f2;
        int iMax;
        int i13;
        int i14;
        float f3;
        f fVar = this.f3233h;
        if (fVar.f3221j) {
            f fVar2 = this.f3234i;
            if (fVar2.f3221j) {
                d dVar2 = this.b.f3065I;
                boolean z3 = (dVar2 == null || !(dVar2 instanceof e)) ? false : ((e) dVar2).f3112h0;
                int i15 = fVar2.g - fVar.g;
                ArrayList arrayList3 = this.f3208k;
                int size = arrayList3.size();
                int i16 = 0;
                while (true) {
                    i2 = -1;
                    i3 = 8;
                    if (i16 >= size) {
                        i16 = -1;
                        break;
                    } else if (((m) arrayList3.get(i16)).b.f3078V != 8) {
                        break;
                    } else {
                        i16++;
                    }
                }
                int i17 = size - 1;
                for (int i18 = i17; i18 >= 0; i18--) {
                    if (((m) arrayList3.get(i18)).b.f3078V != 8) {
                        i2 = i18;
                        break;
                    }
                }
                int i19 = 0;
                while (true) {
                    if (i19 >= 2) {
                        arrayList = arrayList3;
                        i4 = i16;
                        i5 = 0;
                        i6 = 0;
                        i7 = 0;
                        f = 0.0f;
                        break;
                    }
                    int i20 = 0;
                    i7 = 0;
                    int i21 = 0;
                    int i22 = 0;
                    f = 0.0f;
                    while (i20 < size) {
                        m mVar = (m) arrayList3.get(i20);
                        d dVar3 = mVar.b;
                        ArrayList arrayList4 = arrayList3;
                        if (dVar3.f3078V == i3) {
                            i13 = i16;
                        } else {
                            i22++;
                            if (i20 > 0 && i20 >= i16) {
                                i7 += mVar.f3233h.f;
                            }
                            g gVar = mVar.f3232e;
                            int i23 = gVar.g;
                            i13 = i16;
                            boolean z4 = mVar.f3231d != 3;
                            if (z4) {
                                int i24 = this.f;
                                if (i24 == 0 && !dVar3.f3088d.f3232e.f3221j) {
                                    return;
                                }
                                if (i24 == 1 && !dVar3.f3089e.f3232e.f3221j) {
                                    return;
                                }
                            } else {
                                if (mVar.f3229a == 1 && i19 == 0) {
                                    i14 = gVar.f3224m;
                                    i21++;
                                } else {
                                    if (gVar.f3221j) {
                                        i14 = i23;
                                    }
                                    if (z4) {
                                        i7 += i14;
                                    } else {
                                        i21++;
                                        f3 = dVar3.f3082Z[this.f];
                                        if (f3 >= 0.0f) {
                                            f += f3;
                                        }
                                    }
                                    if (i20 >= i17 && i20 < i2) {
                                        i7 += -mVar.f3234i.f;
                                    }
                                }
                                z4 = true;
                                if (z4) {
                                    i21++;
                                    f3 = dVar3.f3082Z[this.f];
                                    if (f3 >= 0.0f) {
                                        f += f3;
                                    }
                                } else {
                                    i7 += i14;
                                }
                                if (i20 >= i17) {
                                }
                            }
                            i14 = i23;
                            if (z4) {
                                i21++;
                                f3 = dVar3.f3082Z[this.f];
                                if (f3 >= 0.0f) {
                                    f += f3;
                                }
                            } else {
                                i7 += i14;
                            }
                            if (i20 >= i17) {
                            }
                        }
                        i20++;
                        arrayList3 = arrayList4;
                        i16 = i13;
                        i3 = 8;
                    }
                    arrayList = arrayList3;
                    i4 = i16;
                    if (i7 < i15 || i21 == 0) {
                        i5 = i21;
                        i6 = i22;
                        break;
                    } else {
                        i19++;
                        arrayList3 = arrayList;
                        i16 = i4;
                        i3 = 8;
                    }
                }
                int i25 = fVar.g;
                if (z3) {
                    i25 = fVar2.g;
                }
                if (i7 > i15) {
                    i25 = z3 ? i25 + ((int) (((i7 - i15) / 2.0f) + 0.5f)) : i25 - ((int) (((i7 - i15) / 2.0f) + 0.5f));
                }
                if (i5 > 0) {
                    float f4 = i15 - i7;
                    int i26 = (int) ((f4 / i5) + 0.5f);
                    int i27 = 0;
                    int i28 = 0;
                    while (i27 < size) {
                        ArrayList arrayList5 = arrayList;
                        m mVar2 = (m) arrayList5.get(i27);
                        int i29 = i26;
                        d dVar4 = mVar2.b;
                        int i30 = i7;
                        int i31 = i25;
                        if (dVar4.f3078V != 8 && mVar2.f3231d == 3) {
                            g gVar2 = mVar2.f3232e;
                            if (gVar2.f3221j) {
                                z3 = z3;
                                f2 = f4;
                            } else {
                                int i32 = f > 0.0f ? (int) (((dVar4.f3082Z[this.f] * f4) / f) + 0.5f) : i29;
                                if (this.f == 0) {
                                    int i33 = dVar4.f3096n;
                                    f2 = f4;
                                    iMax = Math.max(dVar4.f3095m, mVar2.f3229a == 1 ? Math.min(i32, gVar2.f3224m) : i32);
                                    if (i33 > 0) {
                                        iMax = Math.min(i33, iMax);
                                    }
                                    if (iMax != i32) {
                                        i28++;
                                        i32 = iMax;
                                    }
                                } else {
                                    f2 = f4;
                                    int i34 = dVar4.f3099q;
                                    iMax = Math.max(dVar4.f3098p, mVar2.f3229a == 1 ? Math.min(i32, gVar2.f3224m) : i32);
                                    if (i34 > 0) {
                                        iMax = Math.min(i34, iMax);
                                    }
                                    if (iMax != i32) {
                                        i28++;
                                        i32 = iMax;
                                    }
                                }
                                gVar2.d(i32);
                            }
                        } else {
                            z3 = z3;
                            f2 = f4;
                        }
                        i27++;
                        i26 = i29;
                        i7 = i30;
                        i25 = i31;
                        z3 = z3;
                        f4 = f2;
                        arrayList = arrayList5;
                    }
                    i8 = i25;
                    z2 = z3;
                    arrayList2 = arrayList;
                    int i35 = i7;
                    if (i28 > 0) {
                        i5 -= i28;
                        int i36 = 0;
                        i7 = 0;
                        while (i36 < size) {
                            m mVar3 = (m) arrayList2.get(i36);
                            if (mVar3.b.f3078V == 8) {
                                i12 = i4;
                            } else {
                                i12 = i4;
                                if (i36 > 0 && i36 >= i12) {
                                    i7 += mVar3.f3233h.f;
                                }
                                i7 += mVar3.f3232e.g;
                                if (i36 < i17 && i36 < i2) {
                                    i7 += -mVar3.f3234i.f;
                                }
                            }
                            i36++;
                            i4 = i12;
                        }
                        i9 = i4;
                    } else {
                        i9 = i4;
                        i7 = i35;
                    }
                    i11 = 2;
                    if (this.f3209l == 2 && i28 == 0) {
                        i10 = 0;
                        this.f3209l = 0;
                    } else {
                        i10 = 0;
                    }
                } else {
                    i8 = i25;
                    z2 = z3;
                    arrayList2 = arrayList;
                    i9 = i4;
                    i10 = 0;
                    i11 = 2;
                }
                if (i7 > i15) {
                    this.f3209l = i11;
                }
                if (i6 > 0 && i5 == 0 && i9 == i2) {
                    this.f3209l = i11;
                }
                int i37 = this.f3209l;
                if (i37 == 1) {
                    int i38 = i6 > 1 ? (i15 - i7) / (i6 - 1) : i6 == 1 ? (i15 - i7) / 2 : i10;
                    if (i5 > 0) {
                        i38 = i10;
                    }
                    int i39 = i8;
                    for (int i40 = i10; i40 < size; i40++) {
                        m mVar4 = (m) arrayList2.get(z2 ? size - (i40 + 1) : i40);
                        int i41 = mVar4.b.f3078V;
                        f fVar3 = mVar4.f3234i;
                        f fVar4 = mVar4.f3233h;
                        if (i41 == 8) {
                            fVar4.d(i39);
                            fVar3.d(i39);
                        } else {
                            if (i40 > 0) {
                                i39 = z2 ? i39 - i38 : i39 + i38;
                            }
                            if (i40 > 0 && i40 >= i9) {
                                i39 = z2 ? i39 - fVar4.f : i39 + fVar4.f;
                            }
                            if (z2) {
                                fVar3.d(i39);
                            } else {
                                fVar4.d(i39);
                            }
                            g gVar3 = mVar4.f3232e;
                            int i42 = gVar3.g;
                            if (mVar4.f3231d == 3 && mVar4.f3229a == 1) {
                                i42 = gVar3.f3224m;
                            }
                            i39 = z2 ? i39 - i42 : i39 + i42;
                            if (z2) {
                                fVar4.d(i39);
                            } else {
                                fVar3.d(i39);
                            }
                            mVar4.g = true;
                            if (i40 < i17 && i40 < i2) {
                                i39 = z2 ? i39 - (-fVar3.f) : i39 + (-fVar3.f);
                            }
                        }
                    }
                    return;
                }
                if (i37 == 0) {
                    int i43 = (i15 - i7) / (i6 + 1);
                    if (i5 > 0) {
                        i43 = i10;
                    }
                    int i44 = i8;
                    for (int i45 = i10; i45 < size; i45++) {
                        m mVar5 = (m) arrayList2.get(z2 ? size - (i45 + 1) : i45);
                        int i46 = mVar5.b.f3078V;
                        f fVar5 = mVar5.f3234i;
                        f fVar6 = mVar5.f3233h;
                        if (i46 == 8) {
                            fVar6.d(i44);
                            fVar5.d(i44);
                        } else {
                            int i47 = z2 ? i44 - i43 : i44 + i43;
                            if (i45 > 0 && i45 >= i9) {
                                i47 = z2 ? i47 - fVar6.f : i47 + fVar6.f;
                            }
                            if (z2) {
                                fVar5.d(i47);
                            } else {
                                fVar6.d(i47);
                            }
                            g gVar4 = mVar5.f3232e;
                            int iMin = gVar4.g;
                            if (mVar5.f3231d == 3 && mVar5.f3229a == 1) {
                                iMin = Math.min(iMin, gVar4.f3224m);
                            }
                            i44 = z2 ? i47 - iMin : i47 + iMin;
                            if (z2) {
                                fVar6.d(i44);
                            } else {
                                fVar5.d(i44);
                            }
                            if (i45 < i17 && i45 < i2) {
                                i44 = z2 ? i44 - (-fVar5.f) : i44 + (-fVar5.f);
                            }
                        }
                    }
                    return;
                }
                if (i37 == 2) {
                    float f5 = this.f == 0 ? this.b.f3075S : this.b.f3076T;
                    if (z2) {
                        f5 = 1.0f - f5;
                    }
                    int i48 = (int) (((i15 - i7) * f5) + 0.5f);
                    if (i48 < 0 || i5 > 0) {
                        i48 = i10;
                    }
                    int i49 = z2 ? i8 - i48 : i8 + i48;
                    for (int i50 = i10; i50 < size; i50++) {
                        m mVar6 = (m) arrayList2.get(z2 ? size - (i50 + 1) : i50);
                        int i51 = mVar6.b.f3078V;
                        f fVar7 = mVar6.f3234i;
                        f fVar8 = mVar6.f3233h;
                        if (i51 == 8) {
                            fVar8.d(i49);
                            fVar7.d(i49);
                        } else {
                            if (i50 > 0 && i50 >= i9) {
                                i49 = z2 ? i49 - fVar8.f : i49 + fVar8.f;
                            }
                            if (z2) {
                                fVar7.d(i49);
                            } else {
                                fVar8.d(i49);
                            }
                            g gVar5 = mVar6.f3232e;
                            int i52 = gVar5.g;
                            if (mVar6.f3231d == 3 && mVar6.f3229a == 1) {
                                i52 = gVar5.f3224m;
                            }
                            i49 = z2 ? i49 - i52 : i49 + i52;
                            if (z2) {
                                fVar8.d(i49);
                            } else {
                                fVar7.d(i49);
                            }
                            if (i50 < i17 && i50 < i2) {
                                i49 = z2 ? i49 - (-fVar7.f) : i49 + (-fVar7.f);
                            }
                        }
                    }
                }
            }
        }
    }

    @Override // p034u.m
    public final void d() {
        ArrayList arrayList = this.f3208k;
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            ((m) it.next()).d();
        }
        int size = arrayList.size();
        if (size < 1) {
            return;
        }
        d dVar = ((m) arrayList.get(0)).b;
        d dVar2 = ((m) arrayList.get(size - 1)).b;
        int i2 = this.f;
        f fVar = this.f3234i;
        f fVar2 = this.f3233h;
        if (i2 == 0) {
            p032t.c cVar = dVar.f3106x;
            p032t.c cVar2 = dVar2.f3108z;
            f fVarI = m.i(cVar, 0);
            int iC = cVar.c();
            d dVarM = m();
            if (dVarM != null) {
                iC = dVarM.f3106x.c();
            }
            if (fVarI != null) {
                m.b(fVar2, fVarI, iC);
            }
            f fVarI2 = m.i(cVar2, 0);
            int iC2 = cVar2.c();
            d dVarN = n();
            if (dVarN != null) {
                iC2 = dVarN.f3108z.c();
            }
            if (fVarI2 != null) {
                m.b(fVar, fVarI2, -iC2);
            }
        } else {
            p032t.c cVar3 = dVar.f3107y;
            p032t.c cVar4 = dVar2.f3058A;
            f fVarI3 = m.i(cVar3, 1);
            int iC3 = cVar3.c();
            d dVarM2 = m();
            if (dVarM2 != null) {
                iC3 = dVarM2.f3107y.c();
            }
            if (fVarI3 != null) {
                m.b(fVar2, fVarI3, iC3);
            }
            f fVarI4 = m.i(cVar4, 1);
            int iC4 = cVar4.c();
            d dVarN2 = n();
            if (dVarN2 != null) {
                iC4 = dVarN2.f3058A.c();
            }
            if (fVarI4 != null) {
                m.b(fVar, fVarI4, -iC4);
            }
        }
        fVar2.f3215a = this;
        fVar.f3215a = this;
    }

    @Override // p034u.m
    public final void e() {
        int i2 = 0;
        while (true) {
            ArrayList arrayList = this.f3208k;
            if (i2 >= arrayList.size()) {
                return;
            }
            ((m) arrayList.get(i2)).e();
            i2++;
        }
    }

    @Override // p034u.m
    public final void f() {
        this.f3230c = null;
        Iterator it = this.f3208k.iterator();
        while (it.hasNext()) {
            ((m) it.next()).f();
        }
    }

    @Override // p034u.m
    public final long j() {
        ArrayList arrayList = this.f3208k;
        int size = arrayList.size();
        long j2 = 0;
        for (int i2 = 0; i2 < size; i2++) {
            m mVar = (m) arrayList.get(i2);
            j2 = ((long) mVar.f3234i.f) + mVar.j() + j2 + ((long) mVar.f3233h.f);
        }
        return j2;
    }

    @Override // p034u.m
    public final boolean k() {
        ArrayList arrayList = this.f3208k;
        int size = arrayList.size();
        for (int i2 = 0; i2 < size; i2++) {
            if (!((m) arrayList.get(i2)).k()) {
                return false;
            }
        }
        return true;
    }

    public final d m() {
        int i2 = 0;
        while (true) {
            ArrayList arrayList = this.f3208k;
            if (i2 >= arrayList.size()) {
                return null;
            }
            d dVar = ((m) arrayList.get(i2)).b;
            if (dVar.f3078V != 8) {
                return dVar;
            }
            i2++;
        }
    }

    public final d n() {
        ArrayList arrayList = this.f3208k;
        for (int size = arrayList.size() - 1; size >= 0; size--) {
            d dVar = ((m) arrayList.get(size)).b;
            if (dVar.f3078V != 8) {
                return dVar;
            }
        }
        return null;
    }

    public final String toString() {
        String strConcat = "ChainRun ".concat(this.f == 0 ? "horizontal : " : "vertical : ");
        for (m mVar : this.f3208k) {
            strConcat = X.d.e(X.d.e(strConcat, "<") + mVar, "> ");
        }
        return strConcat;
    }
}
