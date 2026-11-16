package p034u;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.Iterator;
import p032t.c;
import p032t.d;
import p032t.h;
import p032t.i;
import p036v.f;

/* JADX INFO: loaded from: classes.dex */
public final class e {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public p032t.e f3210a;
    public boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f3211c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public p032t.e f3212d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public ArrayList f3213e;
    public f f;
    public b g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ArrayList f3214h;

    public final void a(f fVar, int i2, ArrayList arrayList, k kVar) {
        m mVar = fVar.f3217d;
        if (mVar.f3230c == null) {
            p032t.e eVar = this.f3210a;
            if (mVar == eVar.f3088d || mVar == eVar.f3089e) {
                return;
            }
            if (kVar == null) {
                kVar = new k();
                kVar.f3226a = null;
                kVar.b = new ArrayList();
                kVar.f3226a = mVar;
                arrayList.add(kVar);
            }
            mVar.f3230c = kVar;
            kVar.b.add(mVar);
            f fVar2 = mVar.f3233h;
            for (d dVar : fVar2.f3222k) {
                if (dVar instanceof f) {
                    a((f) dVar, i2, arrayList, kVar);
                }
            }
            f fVar3 = mVar.f3234i;
            for (d dVar2 : fVar3.f3222k) {
                if (dVar2 instanceof f) {
                    a((f) dVar2, i2, arrayList, kVar);
                }
            }
            if (i2 == 1 && (mVar instanceof l)) {
                for (d dVar3 : ((l) mVar).f3227k.f3222k) {
                    if (dVar3 instanceof f) {
                        a((f) dVar3, i2, arrayList, kVar);
                    }
                }
            }
            Iterator it = fVar2.f3223l.iterator();
            while (it.hasNext()) {
                a((f) it.next(), i2, arrayList, kVar);
            }
            Iterator it2 = fVar3.f3223l.iterator();
            while (it2.hasNext()) {
                a((f) it2.next(), i2, arrayList, kVar);
            }
            if (i2 == 1 && (mVar instanceof l)) {
                Iterator it3 = ((l) mVar).f3227k.f3223l.iterator();
                while (it3.hasNext()) {
                    a((f) it3.next(), i2, arrayList, kVar);
                }
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:101:0x01a3  */
    /* JADX WARN: Code duplicated, block: B:104:0x01b9  */
    /* JADX WARN: Code duplicated, block: B:113:0x0202  */
    /* JADX WARN: Code duplicated, block: B:120:0x023e  */
    /* JADX WARN: Code duplicated, block: B:155:0x00d2 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:156:0x0110 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:161:0x01a1 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:162:0x01e5 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:163:0x0209 A[ADDED_TO_REGION, REMOVE, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:165:0x0245 A[ADDED_TO_REGION, REMOVE, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:167:0x0268 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:178:0x0206 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:180:0x0238 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:182:0x01fd A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:184:0x01fa A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:185:0x01e2 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:186:0x0191 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:188:0x0160 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:190:0x0127 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:192:0x0124 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:193:0x010c A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:198:0x0008 A[ADDED_TO_REGION, REMOVE, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:66:0x00c3  */
    /* JADX WARN: Code duplicated, block: B:72:0x00d4  */
    /* JADX WARN: Code duplicated, block: B:73:0x00e1  */
    /* JADX WARN: Code duplicated, block: B:94:0x0195  */
    /* JADX WARN: Code duplicated, block: B:96:0x0198 A[ADDED_TO_REGION] */
    public final void b(p032t.e eVar) {
        int i2;
        int[] iArr;
        c[] cVarArr;
        j jVar;
        int i3;
        int i4;
        int i5;
        int i6;
        int i7;
        float f;
        int i8;
        int iL;
        int i9;
        for (d dVar : eVar.f3109d0) {
            int[] iArr2 = dVar.f3087c0;
            int i10 = iArr2[0];
            int i11 = iArr2[1];
            if (dVar.f3078V == 8) {
                dVar.f3083a = true;
            } else {
                float f2 = dVar.f3097o;
                if (f2 < 1.0f && i10 == 3) {
                    dVar.f3092j = 2;
                }
                float f3 = dVar.f3100r;
                if (f3 < 1.0f && i11 == 3) {
                    dVar.f3093k = 2;
                }
                int i12 = 1;
                if (dVar.f3068L > 0.0f) {
                    if (i10 == 3 && (i11 == 2 || i11 == 1)) {
                        dVar.f3092j = 3;
                    } else if (i11 == 3 && (i10 == 2 || i10 == 1)) {
                        dVar.f3093k = 3;
                    } else if (i10 == 3 && i11 == 3) {
                        if (dVar.f3092j == 0) {
                            dVar.f3092j = 3;
                        }
                        if (dVar.f3093k == 0) {
                            dVar.f3093k = 3;
                        }
                    }
                }
                c cVar = dVar.f3108z;
                c cVar2 = dVar.f3106x;
                if (i10 == 3 && dVar.f3092j == 1 && (cVar2.f3056d == null || cVar.f3056d == null)) {
                    i10 = 2;
                }
                c cVar3 = dVar.f3058A;
                c cVar4 = dVar.f3107y;
                int i13 = (i11 == 3 && dVar.f3093k == 1 && (cVar4.f3056d == null || cVar3.f3056d == null)) ? 2 : i11;
                j jVar2 = dVar.f3088d;
                jVar2.f3231d = i10;
                int i14 = dVar.f3092j;
                jVar2.f3229a = i14;
                l lVar = dVar.f3089e;
                lVar.f3231d = i13;
                int i15 = dVar.f3093k;
                lVar.f3229a = i15;
                if (i10 == 4 || i10 == 1) {
                    i2 = 2;
                } else {
                    i2 = 2;
                    if (i10 == 2) {
                    }
                    iArr = eVar.f3087c0;
                    cVarArr = dVar.F;
                    if (i10 != 3) {
                        jVar = jVar2;
                    } else if (i13 == i2 && i13 != 1) {
                        jVar = jVar2;
                        i3 = 3;
                        if (i13 == i3) {
                            if (i10 == 2 && i10 != 1) {
                                i5 = i3;
                                i4 = 1;
                                if (i10 != i5 && i13 == i5) {
                                    if (i14 == i4 || i15 == i4) {
                                        f(2, 0, 2, 0, dVar);
                                        jVar.f3232e.f3224m = dVar.l();
                                        lVar.f3232e.f3224m = dVar.i();
                                    } else if (i15 == 2 && i14 == 2 && ((i6 = iArr[0]) == 1 || i6 == 1)) {
                                        int i16 = iArr[i4];
                                        if (i16 == 1 || i16 == 1) {
                                            f(1, (int) ((f2 * eVar.l()) + 0.5f), 1, (int) ((f3 * eVar.i()) + 0.5f), dVar);
                                            jVar.f3232e.d(dVar.l());
                                            lVar.f3232e.d(dVar.i());
                                            dVar.f3083a = true;
                                        }
                                    }
                                }
                            } else if (i15 == i3) {
                                if (i10 == 2) {
                                    f(2, 0, 2, 0, dVar);
                                }
                                int iL2 = dVar.l();
                                f = dVar.f3068L;
                                if (dVar.f3069M == -1) {
                                    f = 1.0f / f;
                                }
                                f(1, iL2, 1, (int) ((iL2 * f) + 0.5f), dVar);
                                jVar.f3232e.d(dVar.l());
                                lVar.f3232e.d(dVar.i());
                                dVar.f3083a = true;
                            } else if (i15 == 1) {
                                f(i10, 0, 2, 0, dVar);
                                lVar.f3232e.f3224m = dVar.i();
                            } else if (i15 == 2) {
                                i7 = iArr[1];
                                if (i7 != 1 || i7 == 4) {
                                    f(i10, dVar.l(), 1, (int) ((f3 * eVar.i()) + 0.5f), dVar);
                                    jVar.f3232e.d(dVar.l());
                                    lVar.f3232e.d(dVar.i());
                                    dVar.f3083a = true;
                                }
                            } else if (cVarArr[2].f3056d != null || cVarArr[3].f3056d == null) {
                                f(2, 0, i13, 0, dVar);
                                jVar.f3232e.d(dVar.l());
                                lVar.f3232e.d(dVar.i());
                                dVar.f3083a = true;
                            }
                        }
                        i4 = 1;
                        i5 = 3;
                        if (i10 != i5) {
                        }
                    } else if (i14 == 3) {
                        if (i13 == i2) {
                            f(i2, 0, i2, 0, dVar);
                        }
                        int i17 = dVar.i();
                        f(1, (int) ((i17 * dVar.f3068L) + 0.5f), 1, i17, dVar);
                        jVar2.f3232e.d(dVar.l());
                        lVar.f3232e.d(dVar.i());
                        dVar.f3083a = true;
                    } else {
                        jVar = jVar2;
                        if (i14 == 1) {
                            f(2, 0, i13, 0, dVar);
                            jVar.f3232e.f3224m = dVar.l();
                        } else if (i14 == 2) {
                            i8 = iArr[0];
                            if (i8 != 1 || i8 == 4) {
                                f(1, (int) ((f2 * eVar.l()) + 0.5f), i13, dVar.i(), dVar);
                                jVar.f3232e.d(dVar.l());
                                lVar.f3232e.d(dVar.i());
                                dVar.f3083a = true;
                            }
                        } else if (cVarArr[0].f3056d != null || cVarArr[1].f3056d == null) {
                            f(2, 0, i13, 0, dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        }
                    }
                    i3 = 3;
                    if (i13 == i3) {
                        if (i10 == 2) {
                        }
                        if (i15 == i3) {
                            if (i10 == 2) {
                                f(2, 0, 2, 0, dVar);
                            }
                            int iL3 = dVar.l();
                            f = dVar.f3068L;
                            if (dVar.f3069M == -1) {
                                f = 1.0f / f;
                            }
                            f(1, iL3, 1, (int) ((iL3 * f) + 0.5f), dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        } else if (i15 == 1) {
                            f(i10, 0, 2, 0, dVar);
                            lVar.f3232e.f3224m = dVar.i();
                        } else if (i15 == 2) {
                            i7 = iArr[1];
                            if (i7 != 1) {
                            }
                            f(i10, dVar.l(), 1, (int) ((f3 * eVar.i()) + 0.5f), dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        } else {
                            if (cVarArr[2].f3056d != null) {
                            }
                            f(2, 0, i13, 0, dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        }
                    }
                    i4 = 1;
                    i5 = 3;
                    if (i10 != i5) {
                    }
                }
                if (i13 == 4 || i13 == 1 || i13 == i2) {
                    int iL4 = dVar.l();
                    if (i10 == 4) {
                        iL = (eVar.l() - cVar2.f3057e) - cVar.f3057e;
                        i10 = 1;
                    } else {
                        iL = iL4;
                    }
                    int i18 = dVar.i();
                    if (i13 == 4) {
                        i9 = (eVar.i() - cVar4.f3057e) - cVar3.f3057e;
                    } else {
                        i9 = i18;
                        i12 = i13;
                    }
                    f(i10, iL, i12, i9, dVar);
                    jVar2.f3232e.d(dVar.l());
                    lVar.f3232e.d(dVar.i());
                    dVar.f3083a = true;
                } else {
                    iArr = eVar.f3087c0;
                    cVarArr = dVar.F;
                    if (i10 != 3) {
                        if (i13 == i2) {
                        }
                        if (i14 == 3) {
                            if (i13 == i2) {
                                f(i2, 0, i2, 0, dVar);
                            }
                            int i19 = dVar.i();
                            f(1, (int) ((i19 * dVar.f3068L) + 0.5f), 1, i19, dVar);
                            jVar2.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        } else {
                            jVar = jVar2;
                            if (i14 == 1) {
                                f(2, 0, i13, 0, dVar);
                                jVar.f3232e.f3224m = dVar.l();
                            } else if (i14 == 2) {
                                i8 = iArr[0];
                                if (i8 != 1) {
                                }
                                f(1, (int) ((f2 * eVar.l()) + 0.5f), i13, dVar.i(), dVar);
                                jVar.f3232e.d(dVar.l());
                                lVar.f3232e.d(dVar.i());
                                dVar.f3083a = true;
                            } else {
                                if (cVarArr[0].f3056d != null) {
                                }
                                f(2, 0, i13, 0, dVar);
                                jVar.f3232e.d(dVar.l());
                                lVar.f3232e.d(dVar.i());
                                dVar.f3083a = true;
                            }
                        }
                    } else {
                        jVar = jVar2;
                    }
                    i3 = 3;
                    if (i13 == i3) {
                        if (i10 == 2) {
                        }
                        if (i15 == i3) {
                            if (i10 == 2) {
                                f(2, 0, 2, 0, dVar);
                            }
                            int iL5 = dVar.l();
                            f = dVar.f3068L;
                            if (dVar.f3069M == -1) {
                                f = 1.0f / f;
                            }
                            f(1, iL5, 1, (int) ((iL5 * f) + 0.5f), dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        } else if (i15 == 1) {
                            f(i10, 0, 2, 0, dVar);
                            lVar.f3232e.f3224m = dVar.i();
                        } else if (i15 == 2) {
                            i7 = iArr[1];
                            if (i7 != 1) {
                            }
                            f(i10, dVar.l(), 1, (int) ((f3 * eVar.i()) + 0.5f), dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        } else {
                            if (cVarArr[2].f3056d != null) {
                            }
                            f(2, 0, i13, 0, dVar);
                            jVar.f3232e.d(dVar.l());
                            lVar.f3232e.d(dVar.i());
                            dVar.f3083a = true;
                        }
                    }
                    i4 = 1;
                    i5 = 3;
                    if (i10 != i5) {
                    }
                }
            }
        }
    }

    public final void c() {
        ArrayList<m> arrayList = this.f3213e;
        arrayList.clear();
        p032t.e eVar = this.f3212d;
        eVar.f3088d.f();
        l lVar = eVar.f3089e;
        lVar.f();
        arrayList.add(eVar.f3088d);
        arrayList.add(lVar);
        HashSet hashSet = null;
        for (d dVar : eVar.f3109d0) {
            if (dVar instanceof h) {
                h hVar = new h(dVar);
                dVar.f3088d.f();
                dVar.f3089e.f();
                hVar.f = ((h) dVar).f3174h0;
                arrayList.add(hVar);
            } else {
                if (dVar.q()) {
                    if (dVar.b == null) {
                        dVar.b = new c(dVar, 0);
                    }
                    if (hashSet == null) {
                        hashSet = new HashSet();
                    }
                    hashSet.add(dVar.b);
                } else {
                    arrayList.add(dVar.f3088d);
                }
                if (dVar.r()) {
                    if (dVar.f3086c == null) {
                        dVar.f3086c = new c(dVar, 1);
                    }
                    if (hashSet == null) {
                        hashSet = new HashSet();
                    }
                    hashSet.add(dVar.f3086c);
                } else {
                    arrayList.add(dVar.f3089e);
                }
                if (dVar instanceof i) {
                    arrayList.add(new i(dVar));
                }
            }
        }
        if (hashSet != null) {
            arrayList.addAll(hashSet);
        }
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            ((m) it.next()).f();
        }
        for (m mVar : arrayList) {
            if (mVar.b != eVar) {
                mVar.d();
            }
        }
        ArrayList arrayList2 = this.f3214h;
        arrayList2.clear();
        p032t.e eVar2 = this.f3210a;
        e(eVar2.f3088d, 0, arrayList2);
        e(eVar2.f3089e, 1, arrayList2);
        this.b = false;
    }

    public final int d(p032t.e eVar, int i2) {
        ArrayList arrayList;
        int i3;
        int i4;
        long j2;
        float f;
        long j3;
        ArrayList arrayList2 = this.f3214h;
        int size = arrayList2.size();
        int i5 = 0;
        long jMax = 0;
        while (i5 < size) {
            m mVar = ((k) arrayList2.get(i5)).f3226a;
            if (!(mVar instanceof c) ? !(i2 != 0 ? (mVar instanceof l) : (mVar instanceof j)) : ((c) mVar).f != i2) {
                f fVar = (i2 == 0 ? eVar.f3088d : eVar.f3089e).f3233h;
                f fVar2 = (i2 == 0 ? eVar.f3088d : eVar.f3089e).f3234i;
                boolean zContains = mVar.f3233h.f3223l.contains(fVar);
                f fVar3 = mVar.f3234i;
                boolean zContains2 = fVar3.f3223l.contains(fVar2);
                long j4 = mVar.j();
                f fVar4 = mVar.f3233h;
                if (zContains && zContains2) {
                    long jB = k.b(fVar4, 0L);
                    ArrayList arrayList3 = arrayList2;
                    i3 = size;
                    long jA = k.a(fVar3, 0L);
                    long j5 = jB - j4;
                    int i6 = fVar3.f;
                    arrayList = arrayList3;
                    i4 = i5;
                    if (j5 >= (-i6)) {
                        j5 += (long) i6;
                    }
                    long j6 = (-jA) - j4;
                    long j7 = fVar4.f;
                    long j8 = j6 - j7;
                    if (j8 >= j7) {
                        j8 -= j7;
                    }
                    d dVar = mVar.b;
                    if (i2 == 0) {
                        f = dVar.f3075S;
                    } else if (i2 == 1) {
                        f = dVar.f3076T;
                    } else {
                        dVar.getClass();
                        f = -1.0f;
                    }
                    if (f > 0.0f) {
                        j3 = (long) ((j5 / (1.0f - f)) + (j8 / f));
                    } else {
                        j3 = 0;
                    }
                    float f2 = j3;
                    j2 = (((long) fVar4.f) + ((((long) ((f2 * f) + 0.5f)) + j4) + ((long) (((1.0f - f) * f2) + 0.5f)))) - ((long) fVar3.f);
                } else {
                    arrayList = arrayList2;
                    i3 = size;
                    i4 = i5;
                    if (zContains) {
                        j2 = Math.max(k.b(fVar4, fVar4.f), ((long) fVar4.f) + j4);
                    } else if (zContains2) {
                        j2 = Math.max(-k.a(fVar3, fVar3.f), ((long) (-fVar3.f)) + j4);
                    } else {
                        j2 = (mVar.j() + ((long) fVar4.f)) - ((long) fVar3.f);
                    }
                }
            } else {
                arrayList = arrayList2;
                i3 = size;
                i4 = i5;
                j2 = 0;
            }
            jMax = Math.max(jMax, j2);
            i5 = i4 + 1;
            size = i3;
            arrayList2 = arrayList;
        }
        return (int) jMax;
    }

    public final void e(m mVar, int i2, ArrayList arrayList) {
        f fVar;
        Iterator it = mVar.f3233h.f3222k.iterator();
        while (true) {
            boolean zHasNext = it.hasNext();
            fVar = mVar.f3234i;
            if (!zHasNext) {
                break;
            }
            d dVar = (d) it.next();
            if (dVar instanceof f) {
                a((f) dVar, i2, arrayList, null);
            } else if (dVar instanceof m) {
                a(((m) dVar).f3233h, i2, arrayList, null);
            }
        }
        for (d dVar2 : fVar.f3222k) {
            if (dVar2 instanceof f) {
                a((f) dVar2, i2, arrayList, null);
            } else if (dVar2 instanceof m) {
                a(((m) dVar2).f3234i, i2, arrayList, null);
            }
        }
        if (i2 == 1) {
            for (d dVar3 : ((l) mVar).f3227k.f3222k) {
                if (dVar3 instanceof f) {
                    a((f) dVar3, i2, arrayList, null);
                }
            }
        }
    }

    public final void f(int i2, int i3, int i4, int i5, d dVar) {
        b bVar = this.g;
        bVar.f3201a = i2;
        bVar.b = i4;
        bVar.f3202c = i3;
        bVar.f3203d = i5;
        this.f.a(dVar, bVar);
        dVar.y(bVar.f3204e);
        dVar.v(bVar.f);
        dVar.f3105w = bVar.f3205h;
        int i6 = bVar.g;
        dVar.f3072P = i6;
        dVar.f3105w = i6 > 0;
    }

    public final void g() {
        a aVar;
        for (d dVar : this.f3210a.f3109d0) {
            if (!dVar.f3083a) {
                int[] iArr = dVar.f3087c0;
                boolean z2 = false;
                int i2 = iArr[0];
                int i3 = iArr[1];
                int i4 = dVar.f3092j;
                int i5 = dVar.f3093k;
                boolean z3 = i2 == 2 || (i2 == 3 && i4 == 1);
                if (i3 == 2 || (i3 == 3 && i5 == 1)) {
                    z2 = true;
                }
                j jVar = dVar.f3088d;
                g gVar = jVar.f3232e;
                boolean z4 = gVar.f3221j;
                l lVar = dVar.f3089e;
                g gVar2 = lVar.f3232e;
                boolean z5 = gVar2.f3221j;
                if (z4 && z5) {
                    f(1, gVar.g, 1, gVar2.g, dVar);
                    dVar.f3083a = true;
                } else if (z4 && z2) {
                    f(1, gVar.g, 2, gVar2.g, dVar);
                    if (i3 == 3) {
                        lVar.f3232e.f3224m = dVar.i();
                    } else {
                        lVar.f3232e.d(dVar.i());
                        dVar.f3083a = true;
                    }
                } else if (z5 && z3) {
                    f(2, gVar.g, 1, gVar2.g, dVar);
                    if (i2 == 3) {
                        jVar.f3232e.f3224m = dVar.l();
                    } else {
                        jVar.f3232e.d(dVar.l());
                        dVar.f3083a = true;
                    }
                }
                if (dVar.f3083a && (aVar = lVar.f3228l) != null) {
                    aVar.d(dVar.f3072P);
                }
            }
        }
    }
}
