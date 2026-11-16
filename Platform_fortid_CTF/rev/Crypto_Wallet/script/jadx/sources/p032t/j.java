package p032t;

import java.util.ArrayList;
import p030s.c;
import p030s.e;
import p030s.i;

/* JADX INFO: loaded from: classes.dex */
public abstract class j {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final boolean[] f3177a = new boolean[3];

    /* JADX WARN: Code duplicated, block: B:173:0x0264  */
    /* JADX WARN: Code duplicated, block: B:190:0x02b8  */
    /* JADX WARN: Code duplicated, block: B:192:0x02bb  */
    /* JADX WARN: Code duplicated, block: B:194:0x02c1  */
    /* JADX WARN: Code duplicated, block: B:196:0x02e2  */
    /* JADX WARN: Code duplicated, block: B:397:0x06bc A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:398:0x06be A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:402:0x06d0  */
    /* JADX WARN: Code duplicated, block: B:403:0x06d3  */
    /* JADX WARN: Code duplicated, block: B:406:0x06d9  */
    /* JADX WARN: Code duplicated, block: B:407:0x06dc  */
    /* JADX WARN: Code duplicated, block: B:409:0x06e0  */
    /* JADX WARN: Code duplicated, block: B:411:0x06e8  */
    /* JADX WARN: Code duplicated, block: B:414:0x06f0  */
    /* JADX WARN: Code duplicated, block: B:416:0x06f4 A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:425:0x0711 A[ADDED_TO_REGION, REMOVE, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:63:0x00e8  */
    /* JADX WARN: Code duplicated, block: B:72:0x0107  */
    public static void a(e eVar, e eVar2, int i2) {
        int i3;
        b[] bVarArr;
        int i4;
        int i5;
        boolean z2;
        boolean z3;
        boolean z4;
        boolean z5;
        c[] cVarArr;
        int i6;
        d dVar;
        int i7;
        c[] cVarArr2;
        int i8;
        c cVar;
        c cVar2;
        i iVar;
        c cVar3;
        i iVar2;
        int i9;
        d dVar2;
        i iVar3;
        i iVar4;
        c cVar4;
        c cVar5;
        i iVar5;
        i iVar6;
        int size;
        boolean z6;
        c cVar6;
        d dVar3;
        int i10;
        d dVar4;
        e eVar3 = eVar;
        int i11 = 2;
        if (i2 == 0) {
            i3 = eVar3.f3116l0;
            bVarArr = eVar3.f3119o0;
            i4 = 0;
        } else {
            i3 = eVar3.f3117m0;
            bVarArr = eVar3.f3118n0;
            i4 = 2;
        }
        int i12 = 0;
        while (i12 < i3) {
            b bVar = bVarArr[i12];
            boolean z7 = bVar.f3053q;
            d dVar5 = bVar.f3040a;
            int i13 = 3;
            int i14 = 1;
            int i15 = 8;
            if (z7) {
                i5 = i12;
                z2 = true;
            } else {
                int i16 = bVar.f3048l;
                int i17 = i16 * 2;
                d dVar6 = dVar5;
                d dVar7 = dVar6;
                boolean z8 = false;
                while (!z8) {
                    bVar.f3045i += i14;
                    dVar6.f3085b0[i16] = null;
                    dVar6.f3084a0[i16] = null;
                    int i18 = dVar6.f3078V;
                    c[] cVarArr3 = dVar6.F;
                    if (i18 != i15) {
                        dVar6.h(i16);
                        cVarArr3[i17].c();
                        int i19 = i17 + 1;
                        cVarArr3[i19].c();
                        cVarArr3[i17].c();
                        cVarArr3[i19].c();
                        if (bVar.b == null) {
                            bVar.b = dVar6;
                        }
                        bVar.f3042d = dVar6;
                        int i20 = dVar6.f3087c0[i16];
                        if (i20 == i13) {
                            int i21 = dVar6.f3094l[i16];
                            if (i21 == 0 || i21 == i13 || i21 == i11) {
                                bVar.f3046j++;
                                float f = dVar6.f3082Z[i16];
                                if (f > 0.0f) {
                                    bVar.f3047k += f;
                                }
                                if (dVar6.f3078V != 8 && i20 == 3 && (i21 == 0 || i21 == 3)) {
                                    if (f < 0.0f) {
                                        bVar.f3050n = true;
                                    } else {
                                        bVar.f3051o = true;
                                    }
                                    if (bVar.f3044h == null) {
                                        bVar.f3044h = new ArrayList();
                                    }
                                    bVar.f3044h.add(dVar6);
                                }
                                if (bVar.f == null) {
                                    bVar.f = dVar6;
                                }
                                d dVar8 = bVar.g;
                                if (dVar8 != null) {
                                    dVar8.f3084a0[i16] = dVar6;
                                }
                                bVar.g = dVar6;
                            }
                            if (i16 == 0) {
                                if (dVar6.f3092j == 0 && dVar6.f3095m == 0) {
                                    int i22 = dVar6.f3096n;
                                }
                            } else if (dVar6.f3093k == 0 && dVar6.f3098p == 0) {
                                int i23 = dVar6.f3099q;
                            }
                        } else {
                            i12 = i12;
                        }
                    } else {
                        i12 = i12;
                    }
                    d dVar9 = dVar7;
                    if (dVar9 != dVar6) {
                        dVar9.f3085b0[i16] = dVar6;
                    }
                    c cVar7 = cVarArr3[i17 + 1].f3056d;
                    if (cVar7 != null) {
                        dVar4 = cVar7.b;
                        c cVar8 = dVar4.F[i17].f3056d;
                        if (cVar8 == null || cVar8.b != dVar6) {
                            dVar4 = null;
                        }
                    } else {
                        dVar4 = null;
                    }
                    if (dVar4 == null) {
                        dVar4 = dVar6;
                        z8 = true;
                    }
                    dVar7 = dVar6;
                    i12 = i12;
                    i14 = 1;
                    i15 = 8;
                    i11 = 2;
                    dVar6 = dVar4;
                    i13 = 3;
                }
                i5 = i12;
                d dVar10 = bVar.b;
                if (dVar10 != null) {
                    dVar10.F[i17].c();
                }
                d dVar11 = bVar.f3042d;
                if (dVar11 != null) {
                    dVar11.F[i17 + 1].c();
                }
                bVar.f3041c = dVar6;
                if (i16 == 0 && bVar.f3049m) {
                    bVar.f3043e = dVar6;
                } else {
                    bVar.f3043e = dVar5;
                }
                bVar.f3052p = bVar.f3051o && bVar.f3050n;
                z2 = true;
            }
            bVar.f3053q = z2;
            d dVar12 = bVar.f3041c;
            d dVar13 = bVar.b;
            d dVar14 = bVar.f3042d;
            d dVar15 = bVar.f3043e;
            float f2 = bVar.f3047k;
            boolean z9 = eVar3.f3087c0[i2] == 2;
            if (i2 == 0) {
                int i24 = dVar15.f3080X;
                boolean z10 = i24 == 0;
                z5 = i24 == 1;
                z3 = i24 == 2;
                z4 = z10;
            } else {
                int i25 = dVar15.f3081Y;
                boolean z11 = i25 == 0;
                boolean z12 = i25 == 1;
                z3 = i25 == 2;
                z4 = z11;
                z5 = z12;
            }
            boolean z13 = false;
            while (true) {
                cVarArr = eVar3.F;
                i6 = i3;
                if (z13) {
                    break;
                }
                c cVar9 = dVar5.F[i4];
                int i26 = z3 ? 1 : 4;
                int iC = cVar9.c();
                boolean z14 = z13;
                int[] iArr = dVar5.f3087c0;
                b[] bVarArr2 = bVarArr;
                d dVar16 = dVar15;
                boolean z15 = iArr[i2] == 3 && dVar5.f3094l[i2] == 0;
                c cVar10 = cVar9.f3056d;
                if (cVar10 != null && dVar5 != dVar5) {
                    iC = cVar10.c() + iC;
                }
                int i27 = iC;
                if (z3 && dVar5 != dVar5 && dVar5 != dVar13) {
                    i26 = 5;
                }
                c cVar11 = cVar9.f3056d;
                if (cVar11 != null) {
                    if (dVar5 == dVar13) {
                        eVar2.f(cVar9.g, cVar11.g, i27, 6);
                    } else {
                        eVar2.f(cVar9.g, cVar11.g, i27, 8);
                    }
                    eVar2.e(cVar9.g, cVar9.f3056d.g, i27, (!z15 || z3) ? i26 : 5);
                } else {
                    bVar = bVar;
                    dVar13 = dVar13;
                }
                c[] cVarArr4 = dVar5.F;
                if (z9) {
                    if (dVar5.f3078V == 8 || iArr[i2] != 3) {
                        i10 = 0;
                    } else {
                        i10 = 0;
                        eVar2.f(cVarArr4[i4 + 1].g, cVarArr4[i4].g, 0, 5);
                    }
                    eVar2.f(cVarArr4[i4].g, cVarArr[i4].g, i10, 8);
                }
                c cVar12 = cVarArr4[i4 + 1].f3056d;
                if (cVar12 != null) {
                    dVar3 = cVar12.b;
                    c cVar13 = dVar3.F[i4].f3056d;
                    if (cVar13 == null || cVar13.b != dVar5) {
                        dVar3 = null;
                    }
                } else {
                    dVar3 = null;
                }
                if (dVar3 != null) {
                    dVar5 = dVar3;
                    z13 = z14;
                } else {
                    z13 = true;
                }
                i3 = i6;
                dVar5 = dVar5;
                bVarArr = bVarArr2;
                dVar15 = dVar16;
                dVar13 = dVar13;
                bVar = bVar;
            }
            b bVar2 = bVar;
            d dVar17 = dVar15;
            d dVar18 = dVar5;
            d dVar19 = dVar13;
            b[] bVarArr3 = bVarArr;
            if (dVar14 != null) {
                int i28 = i4 + 1;
                if (dVar12.F[i28].f3056d != null) {
                    c cVar14 = dVar14.F[i28];
                    if (dVar14.f3087c0[i2] == 3 && dVar14.f3094l[i2] == 0 && !z3) {
                        c cVar15 = cVar14.f3056d;
                        if (cVar15.b == eVar3) {
                            eVar2.e(cVar14.g, cVar15.g, -cVar14.c(), 5);
                        } else if (z3) {
                            cVar6 = cVar14.f3056d;
                            if (cVar6.b == eVar3) {
                                eVar2.e(cVar14.g, cVar6.g, -cVar14.c(), 4);
                            }
                        }
                    } else if (z3) {
                        cVar6 = cVar14.f3056d;
                        if (cVar6.b == eVar3) {
                            eVar2.e(cVar14.g, cVar6.g, -cVar14.c(), 4);
                        }
                    }
                    eVar2.g(cVar14.g, dVar12.F[i28].f3056d.g, -cVar14.c(), 6);
                }
            }
            if (z9) {
                int i29 = i4 + 1;
                i iVar7 = cVarArr[i29].g;
                c cVar16 = dVar12.F[i29];
                eVar2.f(iVar7, cVar16.g, cVar16.c(), 8);
            }
            ArrayList arrayList = bVar2.f3044h;
            if (arrayList != null && (size = arrayList.size()) > 1) {
                float f3 = (!bVar2.f3050n || bVar2.f3052p) ? f2 : bVar2.f3046j;
                d dVar20 = null;
                float f4 = 0.0f;
                int i30 = 0;
                while (i30 < size) {
                    d dVar21 = (d) arrayList.get(i30);
                    float f5 = dVar21.f3082Z[i2];
                    c[] cVarArr5 = dVar21.F;
                    if (f5 < 0.0f) {
                        if (bVar2.f3052p) {
                            i iVar8 = cVarArr5[i4 + 1].g;
                            i iVar9 = cVarArr5[i4].g;
                            z6 = false;
                            eVar2.e(iVar8, iVar9, 0, 4);
                        } else {
                            f5 = 1.0f;
                        }
                        arrayList = arrayList;
                        size = size;
                        i30++;
                        size = size;
                        arrayList = arrayList;
                    }
                    if (f5 == 0.0f) {
                        i iVar10 = cVarArr5[i4 + 1].g;
                        i iVar11 = cVarArr5[i4].g;
                        z6 = false;
                        eVar2.e(iVar10, iVar11, 0, 8);
                        arrayList = arrayList;
                        size = size;
                    } else {
                        if (dVar20 != null) {
                            c[] cVarArr6 = dVar20.F;
                            i iVar12 = cVarArr6[i4].g;
                            int i31 = i4 + 1;
                            i iVar13 = cVarArr6[i31].g;
                            i iVar14 = cVarArr5[i4].g;
                            i iVar15 = cVarArr5[i31].g;
                            c cVarK = eVar2.k();
                            cVarK.b = 0.0f;
                            if (f3 == 0.0f || f4 == f5) {
                                cVarK.f2998d.i(iVar12, 1.0f);
                                cVarK.f2998d.i(iVar13, -1.0f);
                                cVarK.f2998d.i(iVar15, 1.0f);
                                cVarK.f2998d.i(iVar14, -1.0f);
                            } else if (f4 == 0.0f) {
                                cVarK.f2998d.i(iVar12, 1.0f);
                                cVarK.f2998d.i(iVar13, -1.0f);
                            } else if (f5 == 0.0f) {
                                cVarK.f2998d.i(iVar14, 1.0f);
                                cVarK.f2998d.i(iVar15, -1.0f);
                            } else {
                                float f6 = (f4 / f3) / (f5 / f3);
                                cVarK.f2998d.i(iVar12, 1.0f);
                                cVarK.f2998d.i(iVar13, -1.0f);
                                cVarK.f2998d.i(iVar15, f6);
                                cVarK.f2998d.i(iVar14, -f6);
                            }
                            eVar2.c(cVarK);
                        } else {
                            f5 = f5;
                        }
                        f4 = f5;
                        dVar20 = dVar21;
                    }
                    i30++;
                    size = size;
                    arrayList = arrayList;
                }
            }
            if (dVar19 != null) {
                dVar = dVar19;
                if (dVar == dVar14 || z3) {
                    c cVar17 = dVar18.F[i4];
                    int i32 = i4 + 1;
                    c cVar18 = dVar12.F[i32];
                    c cVar19 = cVar17.f3056d;
                    i iVar16 = cVar19 != null ? cVar19.g : null;
                    c cVar20 = cVar18.f3056d;
                    i iVar17 = cVar20 != null ? cVar20.g : null;
                    c cVar21 = dVar.F[i4];
                    c cVar22 = dVar14.F[i32];
                    if (iVar16 == null || iVar17 == null) {
                        dVar14 = dVar14;
                        i5 = i5;
                    } else {
                        dVar14 = dVar14;
                        i5 = i5;
                        eVar2.b(cVar21.g, iVar16, cVar21.c(), i2 == 0 ? dVar17.f3075S : dVar17.f3076T, iVar17, cVar22.g, cVar22.c(), 7);
                    }
                }
                i7 = i5;
                if ((z4 || z5) && dVar != null && dVar != dVar14) {
                    cVarArr2 = dVar.F;
                    c cVar23 = cVarArr2[i4];
                    i8 = i4 + 1;
                    cVar = dVar14.F[i8];
                    cVar2 = cVar23.f3056d;
                    if (cVar2 != null) {
                        iVar = cVar2.g;
                    } else {
                        iVar = null;
                    }
                    cVar3 = cVar.f3056d;
                    if (cVar3 != null) {
                        iVar2 = cVar3.g;
                    } else {
                        iVar2 = null;
                    }
                    if (dVar12 != dVar14) {
                        c cVar24 = dVar12.F[i8].f3056d;
                        iVar2 = cVar24 != null ? cVar24.g : null;
                    }
                    if (dVar == dVar14) {
                        cVar = cVarArr2[i8];
                    }
                    if (iVar == null && iVar2 != null) {
                        eVar2.b(cVar23.g, iVar, cVar23.c(), 0.5f, iVar2, cVar.g, dVar14.F[i8].c(), 5);
                    }
                }
                i12 = i7 + 1;
                i11 = 2;
                eVar3 = eVar;
                i3 = i6;
                bVarArr = bVarArr3;
            } else {
                dVar = dVar19;
            }
            if (!z4 || dVar == null) {
                int i33 = 8;
                if (z5 && dVar != null) {
                    int i34 = bVar2.f3046j;
                    boolean z16 = i34 > 0 && bVar2.f3045i == i34;
                    d dVar22 = dVar;
                    d dVar23 = dVar22;
                    while (dVar23 != null) {
                        d dVar24 = dVar23.f3085b0[i2];
                        while (dVar24 != null && dVar24.f3078V == i33) {
                            dVar24 = dVar24.f3085b0[i2];
                        }
                        if (dVar23 == dVar || dVar23 == dVar14 || dVar24 == null) {
                            dVar22 = dVar22;
                            i5 = i5;
                            i9 = i33;
                        } else {
                            d dVar25 = dVar24 == dVar14 ? null : dVar24;
                            c[] cVarArr7 = dVar23.F;
                            c cVar25 = cVarArr7[i4];
                            i iVar18 = cVar25.g;
                            int i35 = i4 + 1;
                            i iVar19 = dVar22.F[i35].g;
                            int iC2 = cVar25.c();
                            int iC3 = cVarArr7[i35].c();
                            if (dVar25 != null) {
                                cVar4 = dVar25.F[i4];
                                iVar3 = cVar4.g;
                                dVar2 = dVar25;
                                c cVar26 = cVar4.f3056d;
                                iVar4 = cVar26 != null ? cVar26.g : null;
                            } else {
                                dVar2 = dVar25;
                                c cVar27 = dVar14.F[i4];
                                iVar3 = cVar27 != null ? cVar27.g : null;
                                iVar4 = cVarArr7[i35].g;
                                cVar4 = cVar27;
                            }
                            int iC4 = cVar4 != null ? cVar4.c() + iC3 : iC3;
                            int iC5 = dVar22.F[i35].c() + iC2;
                            int i36 = z16 ? 8 : 4;
                            if (iVar18 == null || iVar19 == null || iVar3 == null || iVar4 == null) {
                                i9 = 8;
                            } else {
                                i9 = 8;
                                eVar2.b(iVar18, iVar19, iC5, 0.5f, iVar3, iVar4, iC4, i36);
                            }
                            dVar24 = dVar2;
                        }
                        dVar22 = dVar23.f3078V != i9 ? dVar23 : dVar22;
                        dVar23 = dVar24;
                        i33 = i9;
                        i5 = i5;
                    }
                    i7 = i5;
                    c cVar28 = dVar.F[i4];
                    c cVar29 = dVar18.F[i4].f3056d;
                    int i37 = i4 + 1;
                    c cVar30 = dVar14.F[i37];
                    c cVar31 = dVar12.F[i37].f3056d;
                    if (cVar29 != null) {
                        if (dVar != dVar14) {
                            eVar2.e(cVar28.g, cVar29.g, cVar28.c(), 5);
                        } else if (cVar31 != null) {
                            eVar2.b(cVar28.g, cVar29.g, cVar28.c(), 0.5f, cVar30.g, cVar31.g, cVar30.c(), 5);
                        }
                    }
                    if (cVar31 != null && dVar != dVar14) {
                        eVar2.e(cVar30.g, cVar31.g, -cVar30.c(), 5);
                    }
                }
                if (z4) {
                    cVarArr2 = dVar.F;
                    c cVar210 = cVarArr2[i4];
                    i8 = i4 + 1;
                    cVar = dVar14.F[i8];
                    cVar2 = cVar210.f3056d;
                    if (cVar2 != null) {
                        iVar = cVar2.g;
                    } else {
                        iVar = null;
                    }
                    cVar3 = cVar.f3056d;
                    if (cVar3 != null) {
                        iVar2 = cVar3.g;
                    } else {
                        iVar2 = null;
                    }
                    if (dVar12 != dVar14) {
                        c cVar211 = dVar12.F[i8].f3056d;
                        iVar2 = cVar211 != null ? cVar211.g : null;
                    }
                    if (dVar == dVar14) {
                        cVar = cVarArr2[i8];
                    }
                    if (iVar == null) {
                    }
                } else {
                    cVarArr2 = dVar.F;
                    c cVar212 = cVarArr2[i4];
                    i8 = i4 + 1;
                    cVar = dVar14.F[i8];
                    cVar2 = cVar212.f3056d;
                    if (cVar2 != null) {
                        iVar = cVar2.g;
                    } else {
                        iVar = null;
                    }
                    cVar3 = cVar.f3056d;
                    if (cVar3 != null) {
                        iVar2 = cVar3.g;
                    } else {
                        iVar2 = null;
                    }
                    if (dVar12 != dVar14) {
                        c cVar213 = dVar12.F[i8].f3056d;
                        iVar2 = cVar213 != null ? cVar213.g : null;
                    }
                    if (dVar == dVar14) {
                        cVar = cVarArr2[i8];
                    }
                    if (iVar == null) {
                    }
                }
                i12 = i7 + 1;
                i11 = 2;
                eVar3 = eVar;
                i3 = i6;
                bVarArr = bVarArr3;
            } else {
                int i38 = bVar2.f3046j;
                boolean z17 = i38 > 0 && bVar2.f3045i == i38;
                d dVar26 = dVar;
                d dVar27 = dVar26;
                while (dVar27 != null) {
                    d dVar28 = dVar27.f3085b0[i2];
                    while (dVar28 != null && dVar28.f3078V == 8) {
                        dVar28 = dVar28.f3085b0[i2];
                    }
                    if (dVar28 != null || dVar27 == dVar14) {
                        c[] cVarArr8 = dVar27.F;
                        c cVar32 = cVarArr8[i4];
                        i iVar20 = cVar32.g;
                        c cVar33 = cVar32.f3056d;
                        i iVar21 = cVar33 != null ? cVar33.g : null;
                        if (dVar26 != dVar27) {
                            iVar21 = dVar26.F[i4 + 1].g;
                        } else if (dVar27 == dVar && dVar26 == dVar27) {
                            c cVar34 = dVar18.F[i4].f3056d;
                            iVar21 = cVar34 != null ? cVar34.g : null;
                        }
                        int iC6 = cVar32.c();
                        int i39 = i4 + 1;
                        int iC7 = cVarArr8[i39].c();
                        if (dVar28 != null) {
                            cVar5 = dVar28.F[i4];
                            iVar5 = cVar5.g;
                            iVar6 = cVarArr8[i39].g;
                        } else {
                            cVar5 = dVar12.F[i39].f3056d;
                            iVar5 = cVar5 != null ? cVar5.g : null;
                            iVar6 = cVarArr8[i39].g;
                        }
                        i iVar22 = iVar6;
                        if (cVar5 != null) {
                            iC7 = cVar5.c() + iC7;
                        }
                        if (dVar26 != null) {
                            iC6 += dVar26.F[i39].c();
                        }
                        if (iVar20 != null && iVar21 != null && iVar5 != null && iVar22 != null) {
                            int iC8 = dVar27 == dVar ? dVar.F[i4].c() : iC6;
                            if (dVar27 == dVar14) {
                                iC7 = dVar14.F[i39].c();
                            }
                            eVar2.b(iVar20, iVar21, iC8, 0.5f, iVar5, iVar22, iC7, z17 ? 8 : 5);
                        }
                    }
                    if (dVar27.f3078V == 8) {
                        dVar27 = dVar26;
                    }
                    dVar26 = dVar27;
                    dVar27 = dVar28;
                    dVar18 = dVar18;
                }
            }
            i7 = i5;
            if (z4) {
                cVarArr2 = dVar.F;
                c cVar214 = cVarArr2[i4];
                i8 = i4 + 1;
                cVar = dVar14.F[i8];
                cVar2 = cVar214.f3056d;
                if (cVar2 != null) {
                    iVar = cVar2.g;
                } else {
                    iVar = null;
                }
                cVar3 = cVar.f3056d;
                if (cVar3 != null) {
                    iVar2 = cVar3.g;
                } else {
                    iVar2 = null;
                }
                if (dVar12 != dVar14) {
                    c cVar215 = dVar12.F[i8].f3056d;
                    iVar2 = cVar215 != null ? cVar215.g : null;
                }
                if (dVar == dVar14) {
                    cVar = cVarArr2[i8];
                }
                if (iVar == null) {
                }
            } else {
                cVarArr2 = dVar.F;
                c cVar216 = cVarArr2[i4];
                i8 = i4 + 1;
                cVar = dVar14.F[i8];
                cVar2 = cVar216.f3056d;
                if (cVar2 != null) {
                    iVar = cVar2.g;
                } else {
                    iVar = null;
                }
                cVar3 = cVar.f3056d;
                if (cVar3 != null) {
                    iVar2 = cVar3.g;
                } else {
                    iVar2 = null;
                }
                if (dVar12 != dVar14) {
                    c cVar217 = dVar12.F[i8].f3056d;
                    iVar2 = cVar217 != null ? cVar217.g : null;
                }
                if (dVar == dVar14) {
                    cVar = cVarArr2[i8];
                }
                if (iVar == null) {
                }
            }
            i12 = i7 + 1;
            i11 = 2;
            eVar3 = eVar;
            i3 = i6;
            bVarArr = bVarArr3;
        }
    }
}
