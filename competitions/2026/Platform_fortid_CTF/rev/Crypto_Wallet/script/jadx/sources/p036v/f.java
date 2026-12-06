package p036v;

import android.view.View;
import android.view.ViewGroup;
import androidx.constraintlayout.widget.ConstraintLayout;
import p030s.h;
import p032t.c;
import p032t.d;
import p032t.g;
import p034u.b;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ConstraintLayout f3367a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f3368c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f3369d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f3370e;
    public int f;
    public int g;

    public f(ConstraintLayout constraintLayout) {
        this.f3367a = constraintLayout;
    }

    /* JADX WARN: Code duplicated, block: B:100:0x014d A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:103:0x0152  */
    /* JADX WARN: Code duplicated, block: B:106:0x0156  */
    /* JADX WARN: Code duplicated, block: B:109:0x015e  */
    /* JADX WARN: Code duplicated, block: B:111:0x0161  */
    /* JADX WARN: Code duplicated, block: B:114:0x0169  */
    /* JADX WARN: Code duplicated, block: B:117:0x0174 A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:125:0x0187  */
    /* JADX WARN: Code duplicated, block: B:127:0x018b  */
    /* JADX WARN: Code duplicated, block: B:130:0x0199  */
    /* JADX WARN: Code duplicated, block: B:133:0x01aa  */
    /* JADX WARN: Code duplicated, block: B:134:0x01b2  */
    /* JADX WARN: Code duplicated, block: B:136:0x01bb  */
    /* JADX WARN: Code duplicated, block: B:137:0x01c3  */
    /* JADX WARN: Code duplicated, block: B:140:0x01ce  */
    /* JADX WARN: Code duplicated, block: B:141:0x01d3  */
    /* JADX WARN: Code duplicated, block: B:144:0x01d8  */
    /* JADX WARN: Code duplicated, block: B:147:0x01e0  */
    /* JADX WARN: Code duplicated, block: B:148:0x01e5  */
    /* JADX WARN: Code duplicated, block: B:151:0x01ea  */
    /* JADX WARN: Code duplicated, block: B:154:0x01f2 A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:156:0x01fc A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:157:0x01fe A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:160:0x0209 A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:163:0x020f A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:164:0x0211  */
    /* JADX WARN: Code duplicated, block: B:165:0x0218  */
    /* JADX WARN: Code duplicated, block: B:167:0x021c  */
    /* JADX WARN: Code duplicated, block: B:170:0x0235  */
    /* JADX WARN: Code duplicated, block: B:171:0x0237  */
    /* JADX WARN: Code duplicated, block: B:174:0x023c  */
    /* JADX WARN: Code duplicated, block: B:178:0x0243  */
    /* JADX WARN: Code duplicated, block: B:181:0x024a  */
    /* JADX WARN: Code duplicated, block: B:183:0x024d  */
    /* JADX WARN: Code duplicated, block: B:49:0x00b2  */
    /* JADX WARN: Code duplicated, block: B:51:0x00b5 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:52:0x00b7  */
    /* JADX WARN: Code duplicated, block: B:54:0x00ba  */
    /* JADX WARN: Code duplicated, block: B:55:0x00bf  */
    /* JADX WARN: Code duplicated, block: B:57:0x00c3  */
    /* JADX WARN: Code duplicated, block: B:58:0x00c8  */
    /* JADX WARN: Code duplicated, block: B:60:0x00cb  */
    /* JADX WARN: Code duplicated, block: B:63:0x00dd  */
    /* JADX WARN: Code duplicated, block: B:65:0x00ea  */
    /* JADX WARN: Code duplicated, block: B:67:0x00ed  */
    /* JADX WARN: Code duplicated, block: B:70:0x00f5  */
    /* JADX WARN: Code duplicated, block: B:77:0x0106  */
    /* JADX WARN: Code duplicated, block: B:81:0x010c  */
    /* JADX WARN: Code duplicated, block: B:85:0x011e  */
    /* JADX WARN: Code duplicated, block: B:86:0x012d  */
    /* JADX WARN: Code duplicated, block: B:88:0x0139  */
    /* JADX WARN: Code duplicated, block: B:89:0x013b  */
    /* JADX WARN: Code duplicated, block: B:91:0x013e  */
    /* JADX WARN: Code duplicated, block: B:92:0x0140  */
    /* JADX WARN: Code duplicated, block: B:95:0x0145 A[ADDED_TO_REGION] */
    /* JADX WARN: Code duplicated, block: B:98:0x014a  */
    public final void a(d dVar, b bVar) {
        int iMakeMeasureSpec;
        boolean z2;
        int iA;
        int i2;
        int iMakeMeasureSpec2;
        boolean z3;
        boolean z4;
        boolean z5;
        boolean z6;
        boolean z7;
        boolean z8;
        boolean z9;
        e eVar;
        int measuredWidth;
        int measuredHeight;
        int i3;
        int i4;
        int iMin;
        int i5;
        int i6;
        int measuredHeight2;
        int i7;
        int i8;
        int i9;
        int baseline;
        boolean z10;
        boolean z11;
        boolean z12;
        boolean z13;
        int i10;
        if (dVar == null) {
            return;
        }
        if (dVar.f3078V == 8) {
            bVar.f3204e = 0;
            bVar.f = 0;
            bVar.g = 0;
            return;
        }
        int i11 = bVar.f3201a;
        int i12 = bVar.b;
        int i13 = bVar.f3202c;
        int i14 = bVar.f3203d;
        int i15 = this.b + this.f3368c;
        int i16 = this.f3369d;
        View view = dVar.f3077U;
        int iA2 = h.a(i11);
        c cVar = dVar.f3108z;
        c cVar2 = dVar.f3106x;
        int[] iArr = dVar.g;
        if (iA2 != 0) {
            if (iA2 == 1) {
                iMakeMeasureSpec = ViewGroup.getChildMeasureSpec(this.f, i16, -2);
                iArr[2] = -2;
            } else if (iA2 == 2) {
                iMakeMeasureSpec = ViewGroup.getChildMeasureSpec(this.f, i16, -2);
                boolean z14 = dVar.f3092j == 1;
                iArr[2] = 0;
                if (bVar.f3207j) {
                    boolean z15 = (!z14 || iArr[3] == 0 || iArr[0] == dVar.l()) ? false : true;
                    if (!z14 || z15) {
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(dVar.l(), 1073741824);
                    }
                }
            } else if (iA2 != 3) {
                iMakeMeasureSpec = 0;
            } else {
                int i17 = this.f;
                int i18 = cVar2 != null ? cVar2.f3057e : 0;
                if (cVar != null) {
                    i18 += cVar.f3057e;
                }
                iMakeMeasureSpec = ViewGroup.getChildMeasureSpec(i17, i16 + i18, -1);
                iArr[2] = -1;
            }
            z2 = true;
            iA = h.a(i12);
            if (iA != 0) {
                if (iA != 1) {
                    int childMeasureSpec = ViewGroup.getChildMeasureSpec(this.g, i15, -2);
                    i2 = 3;
                    iArr[3] = -2;
                    iMakeMeasureSpec2 = childMeasureSpec;
                    z3 = true;
                } else if (iA != 2) {
                    iMakeMeasureSpec2 = ViewGroup.getChildMeasureSpec(this.g, i15, -2);
                    if (dVar.f3093k == 1) {
                        z12 = true;
                    } else {
                        z12 = false;
                    }
                    iArr[3] = 0;
                    if (bVar.f3207j) {
                        if (z12 || iArr[2] == 0 || iArr[1] == dVar.i()) {
                            z13 = false;
                        } else {
                            z13 = true;
                        }
                        if (z12 || z13) {
                            iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(dVar.i(), 1073741824);
                            z3 = false;
                        } else {
                            z3 = true;
                        }
                    } else {
                        z3 = true;
                    }
                    i2 = 3;
                } else if (iA != 3) {
                    i2 = 3;
                    z3 = false;
                    iMakeMeasureSpec2 = 0;
                } else {
                    int i19 = this.g;
                    if (cVar2 != null) {
                        i10 = dVar.f3107y.f3057e;
                    } else {
                        i10 = 0;
                    }
                    if (cVar != null) {
                        i10 += dVar.f3058A.f3057e;
                    }
                    int childMeasureSpec2 = ViewGroup.getChildMeasureSpec(i19, i15 + i10, -1);
                    iArr[3] = -1;
                    iMakeMeasureSpec2 = childMeasureSpec2;
                    i2 = 3;
                }
                if (i11 == i2) {
                    z4 = true;
                } else {
                    z4 = false;
                }
                if (i12 == i2) {
                    z5 = true;
                } else {
                    z5 = false;
                }
                if (i12 != 4 || i12 == 1) {
                    z6 = true;
                } else {
                    z6 = false;
                }
                if (i11 != 4 || i11 == 1) {
                    z7 = true;
                } else {
                    z7 = false;
                }
                if (z4 || dVar.f3068L <= 0.0f) {
                    z8 = false;
                } else {
                    z8 = true;
                }
                if (z5 || dVar.f3068L <= 0.0f) {
                    z9 = false;
                } else {
                    z9 = true;
                }
                eVar = (e) view.getLayoutParams();
                if (bVar.f3207j && z4 && dVar.f3092j == 0 && z5 && dVar.f3093k == 0) {
                    i9 = -1;
                    iMin = 0;
                    baseline = 0;
                    measuredHeight2 = 0;
                } else {
                    if ((view instanceof r) || !(dVar instanceof g)) {
                        view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    } else {
                        ((r) view).h((g) dVar, iMakeMeasureSpec, iMakeMeasureSpec2);
                    }
                    measuredWidth = view.getMeasuredWidth();
                    measuredHeight = view.getMeasuredHeight();
                    int baseline2 = view.getBaseline();
                    if (z2) {
                        i3 = 0;
                        iArr[0] = measuredWidth;
                        iArr[2] = measuredHeight;
                    } else {
                        i3 = 0;
                        iArr[0] = 0;
                        iArr[2] = 0;
                    }
                    if (z3) {
                        iArr[1] = measuredHeight;
                        iArr[3] = measuredWidth;
                    } else {
                        iArr[1] = i3;
                        iArr[3] = i3;
                    }
                    i4 = dVar.f3095m;
                    if (i4 > 0) {
                        iMin = Math.max(i4, measuredWidth);
                    } else {
                        iMin = measuredWidth;
                    }
                    i5 = dVar.f3096n;
                    if (i5 > 0) {
                        iMin = Math.min(i5, iMin);
                    }
                    i6 = dVar.f3098p;
                    if (i6 > 0) {
                        measuredHeight2 = Math.max(i6, measuredHeight);
                    } else {
                        measuredHeight2 = measuredHeight;
                    }
                    i7 = dVar.f3099q;
                    if (i7 > 0) {
                        measuredHeight2 = Math.min(i7, measuredHeight2);
                    }
                    if (!z8 && z6) {
                        iMin = (int) ((measuredHeight2 * dVar.f3068L) + 0.5f);
                    } else if (z9 && z7) {
                        measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                    }
                    if (measuredWidth == iMin || measuredHeight != measuredHeight2) {
                        if (measuredWidth != iMin) {
                            i8 = 1073741824;
                            iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                        } else {
                            i8 = 1073741824;
                        }
                        if (measuredHeight != measuredHeight2) {
                            iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                        }
                        view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                        int measuredWidth2 = view.getMeasuredWidth();
                        measuredHeight2 = view.getMeasuredHeight();
                        iMin = measuredWidth2;
                        i9 = -1;
                        baseline = view.getBaseline();
                    } else {
                        baseline = baseline2;
                        i9 = -1;
                    }
                }
                if (baseline != i9) {
                    z10 = true;
                } else {
                    z10 = false;
                }
                if (iMin == bVar.f3202c || measuredHeight2 != bVar.f3203d) {
                    z11 = true;
                } else {
                    z11 = false;
                }
                bVar.f3206i = z11;
                if (eVar.f3331X) {
                    z10 = true;
                }
                if (z10 && baseline != -1 && dVar.f3072P != baseline) {
                    bVar.f3206i = true;
                }
                bVar.f3204e = iMin;
                bVar.f = measuredHeight2;
                bVar.f3205h = z10;
                bVar.g = baseline;
            }
            i2 = 3;
            iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(i14, 1073741824);
            iArr[3] = i14;
            z3 = false;
            if (i11 == i2) {
                z4 = true;
            } else {
                z4 = false;
            }
            if (i12 == i2) {
                z5 = true;
            } else {
                z5 = false;
            }
            if (i12 != 4) {
                z6 = true;
            } else {
                z6 = true;
            }
            if (i11 != 4) {
                z7 = true;
            } else {
                z7 = true;
            }
            if (z4) {
                z8 = false;
            } else {
                z8 = false;
            }
            if (z5) {
                z9 = false;
            } else {
                z9 = false;
            }
            eVar = (e) view.getLayoutParams();
            if (bVar.f3207j) {
                if (view instanceof r) {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                } else {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                }
                measuredWidth = view.getMeasuredWidth();
                measuredHeight = view.getMeasuredHeight();
                int baseline3 = view.getBaseline();
                if (z2) {
                    i3 = 0;
                    iArr[0] = measuredWidth;
                    iArr[2] = measuredHeight;
                } else {
                    i3 = 0;
                    iArr[0] = 0;
                    iArr[2] = 0;
                }
                if (z3) {
                    iArr[1] = measuredHeight;
                    iArr[3] = measuredWidth;
                } else {
                    iArr[1] = i3;
                    iArr[3] = i3;
                }
                i4 = dVar.f3095m;
                if (i4 > 0) {
                    iMin = Math.max(i4, measuredWidth);
                } else {
                    iMin = measuredWidth;
                }
                i5 = dVar.f3096n;
                if (i5 > 0) {
                    iMin = Math.min(i5, iMin);
                }
                i6 = dVar.f3098p;
                if (i6 > 0) {
                    measuredHeight2 = Math.max(i6, measuredHeight);
                } else {
                    measuredHeight2 = measuredHeight;
                }
                i7 = dVar.f3099q;
                if (i7 > 0) {
                    measuredHeight2 = Math.min(i7, measuredHeight2);
                }
                if (!z8) {
                    if (z9) {
                        measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                    }
                } else if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
                if (measuredWidth == iMin) {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth3 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth3;
                    i9 = -1;
                    baseline = view.getBaseline();
                } else {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth4 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth4;
                    i9 = -1;
                    baseline = view.getBaseline();
                }
            } else {
                if (view instanceof r) {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                } else {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                }
                measuredWidth = view.getMeasuredWidth();
                measuredHeight = view.getMeasuredHeight();
                int baseline4 = view.getBaseline();
                if (z2) {
                    i3 = 0;
                    iArr[0] = measuredWidth;
                    iArr[2] = measuredHeight;
                } else {
                    i3 = 0;
                    iArr[0] = 0;
                    iArr[2] = 0;
                }
                if (z3) {
                    iArr[1] = measuredHeight;
                    iArr[3] = measuredWidth;
                } else {
                    iArr[1] = i3;
                    iArr[3] = i3;
                }
                i4 = dVar.f3095m;
                if (i4 > 0) {
                    iMin = Math.max(i4, measuredWidth);
                } else {
                    iMin = measuredWidth;
                }
                i5 = dVar.f3096n;
                if (i5 > 0) {
                    iMin = Math.min(i5, iMin);
                }
                i6 = dVar.f3098p;
                if (i6 > 0) {
                    measuredHeight2 = Math.max(i6, measuredHeight);
                } else {
                    measuredHeight2 = measuredHeight;
                }
                i7 = dVar.f3099q;
                if (i7 > 0) {
                    measuredHeight2 = Math.min(i7, measuredHeight2);
                }
                if (!z8) {
                    if (z9) {
                        measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                    }
                } else if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
                if (measuredWidth == iMin) {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth5 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth5;
                    i9 = -1;
                    baseline = view.getBaseline();
                } else {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth6 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth6;
                    i9 = -1;
                    baseline = view.getBaseline();
                }
            }
            if (baseline != i9) {
                z10 = true;
            } else {
                z10 = false;
            }
            if (iMin == bVar.f3202c) {
                z11 = true;
            } else {
                z11 = true;
            }
            bVar.f3206i = z11;
            if (eVar.f3331X) {
                z10 = true;
            }
            if (z10) {
                bVar.f3206i = true;
            }
            bVar.f3204e = iMin;
            bVar.f = measuredHeight2;
            bVar.f3205h = z10;
            bVar.g = baseline;
        }
        int iMakeMeasureSpec3 = View.MeasureSpec.makeMeasureSpec(i13, 1073741824);
        iArr[2] = i13;
        iMakeMeasureSpec = iMakeMeasureSpec3;
        z2 = false;
        iA = h.a(i12);
        if (iA != 0) {
            if (iA != 1) {
                int childMeasureSpec3 = ViewGroup.getChildMeasureSpec(this.g, i15, -2);
                i2 = 3;
                iArr[3] = -2;
                iMakeMeasureSpec2 = childMeasureSpec3;
                z3 = true;
            } else if (iA != 2) {
                iMakeMeasureSpec2 = ViewGroup.getChildMeasureSpec(this.g, i15, -2);
                if (dVar.f3093k == 1) {
                    z12 = true;
                } else {
                    z12 = false;
                }
                iArr[3] = 0;
                if (bVar.f3207j) {
                    z3 = true;
                } else {
                    if (z12) {
                        z13 = false;
                    } else {
                        z13 = false;
                    }
                    if (z12) {
                    }
                    iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(dVar.i(), 1073741824);
                    z3 = false;
                }
                i2 = 3;
            } else if (iA != 3) {
                i2 = 3;
                z3 = false;
                iMakeMeasureSpec2 = 0;
            } else {
                int i110 = this.g;
                if (cVar2 != null) {
                    i10 = dVar.f3107y.f3057e;
                } else {
                    i10 = 0;
                }
                if (cVar != null) {
                    i10 += dVar.f3058A.f3057e;
                }
                int childMeasureSpec4 = ViewGroup.getChildMeasureSpec(i110, i15 + i10, -1);
                iArr[3] = -1;
                iMakeMeasureSpec2 = childMeasureSpec4;
                i2 = 3;
            }
            if (i11 == i2) {
                z4 = true;
            } else {
                z4 = false;
            }
            if (i12 == i2) {
                z5 = true;
            } else {
                z5 = false;
            }
            if (i12 != 4) {
                z6 = true;
            } else {
                z6 = true;
            }
            if (i11 != 4) {
                z7 = true;
            } else {
                z7 = true;
            }
            if (z4) {
                z8 = false;
            } else {
                z8 = false;
            }
            if (z5) {
                z9 = false;
            } else {
                z9 = false;
            }
            eVar = (e) view.getLayoutParams();
            if (bVar.f3207j) {
                if (view instanceof r) {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                } else {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                }
                measuredWidth = view.getMeasuredWidth();
                measuredHeight = view.getMeasuredHeight();
                int baseline5 = view.getBaseline();
                if (z2) {
                    i3 = 0;
                    iArr[0] = measuredWidth;
                    iArr[2] = measuredHeight;
                } else {
                    i3 = 0;
                    iArr[0] = 0;
                    iArr[2] = 0;
                }
                if (z3) {
                    iArr[1] = measuredHeight;
                    iArr[3] = measuredWidth;
                } else {
                    iArr[1] = i3;
                    iArr[3] = i3;
                }
                i4 = dVar.f3095m;
                if (i4 > 0) {
                    iMin = Math.max(i4, measuredWidth);
                } else {
                    iMin = measuredWidth;
                }
                i5 = dVar.f3096n;
                if (i5 > 0) {
                    iMin = Math.min(i5, iMin);
                }
                i6 = dVar.f3098p;
                if (i6 > 0) {
                    measuredHeight2 = Math.max(i6, measuredHeight);
                } else {
                    measuredHeight2 = measuredHeight;
                }
                i7 = dVar.f3099q;
                if (i7 > 0) {
                    measuredHeight2 = Math.min(i7, measuredHeight2);
                }
                if (!z8) {
                    if (z9) {
                        measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                    }
                } else if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
                if (measuredWidth == iMin) {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth7 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth7;
                    i9 = -1;
                    baseline = view.getBaseline();
                } else {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth8 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth8;
                    i9 = -1;
                    baseline = view.getBaseline();
                }
            } else {
                if (view instanceof r) {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                } else {
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                }
                measuredWidth = view.getMeasuredWidth();
                measuredHeight = view.getMeasuredHeight();
                int baseline6 = view.getBaseline();
                if (z2) {
                    i3 = 0;
                    iArr[0] = measuredWidth;
                    iArr[2] = measuredHeight;
                } else {
                    i3 = 0;
                    iArr[0] = 0;
                    iArr[2] = 0;
                }
                if (z3) {
                    iArr[1] = measuredHeight;
                    iArr[3] = measuredWidth;
                } else {
                    iArr[1] = i3;
                    iArr[3] = i3;
                }
                i4 = dVar.f3095m;
                if (i4 > 0) {
                    iMin = Math.max(i4, measuredWidth);
                } else {
                    iMin = measuredWidth;
                }
                i5 = dVar.f3096n;
                if (i5 > 0) {
                    iMin = Math.min(i5, iMin);
                }
                i6 = dVar.f3098p;
                if (i6 > 0) {
                    measuredHeight2 = Math.max(i6, measuredHeight);
                } else {
                    measuredHeight2 = measuredHeight;
                }
                i7 = dVar.f3099q;
                if (i7 > 0) {
                    measuredHeight2 = Math.min(i7, measuredHeight2);
                }
                if (!z8) {
                    if (z9) {
                        measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                    }
                } else if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
                if (measuredWidth == iMin) {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth9 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth9;
                    i9 = -1;
                    baseline = view.getBaseline();
                } else {
                    if (measuredWidth != iMin) {
                        i8 = 1073741824;
                        iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                    } else {
                        i8 = 1073741824;
                    }
                    if (measuredHeight != measuredHeight2) {
                        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                    }
                    view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                    int measuredWidth10 = view.getMeasuredWidth();
                    measuredHeight2 = view.getMeasuredHeight();
                    iMin = measuredWidth10;
                    i9 = -1;
                    baseline = view.getBaseline();
                }
            }
            if (baseline != i9) {
                z10 = true;
            } else {
                z10 = false;
            }
            if (iMin == bVar.f3202c) {
                z11 = true;
            } else {
                z11 = true;
            }
            bVar.f3206i = z11;
            if (eVar.f3331X) {
                z10 = true;
            }
            if (z10) {
                bVar.f3206i = true;
            }
            bVar.f3204e = iMin;
            bVar.f = measuredHeight2;
            bVar.f3205h = z10;
            bVar.g = baseline;
        }
        i2 = 3;
        iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(i14, 1073741824);
        iArr[3] = i14;
        z3 = false;
        if (i11 == i2) {
            z4 = true;
        } else {
            z4 = false;
        }
        if (i12 == i2) {
            z5 = true;
        } else {
            z5 = false;
        }
        if (i12 != 4) {
            z6 = true;
        } else {
            z6 = true;
        }
        if (i11 != 4) {
            z7 = true;
        } else {
            z7 = true;
        }
        if (z4) {
            z8 = false;
        } else {
            z8 = false;
        }
        if (z5) {
            z9 = false;
        } else {
            z9 = false;
        }
        eVar = (e) view.getLayoutParams();
        if (bVar.f3207j) {
            if (view instanceof r) {
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
            } else {
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
            }
            measuredWidth = view.getMeasuredWidth();
            measuredHeight = view.getMeasuredHeight();
            int baseline7 = view.getBaseline();
            if (z2) {
                i3 = 0;
                iArr[0] = measuredWidth;
                iArr[2] = measuredHeight;
            } else {
                i3 = 0;
                iArr[0] = 0;
                iArr[2] = 0;
            }
            if (z3) {
                iArr[1] = measuredHeight;
                iArr[3] = measuredWidth;
            } else {
                iArr[1] = i3;
                iArr[3] = i3;
            }
            i4 = dVar.f3095m;
            if (i4 > 0) {
                iMin = Math.max(i4, measuredWidth);
            } else {
                iMin = measuredWidth;
            }
            i5 = dVar.f3096n;
            if (i5 > 0) {
                iMin = Math.min(i5, iMin);
            }
            i6 = dVar.f3098p;
            if (i6 > 0) {
                measuredHeight2 = Math.max(i6, measuredHeight);
            } else {
                measuredHeight2 = measuredHeight;
            }
            i7 = dVar.f3099q;
            if (i7 > 0) {
                measuredHeight2 = Math.min(i7, measuredHeight2);
            }
            if (!z8) {
                if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
            } else if (z9) {
                measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
            }
            if (measuredWidth == iMin) {
                if (measuredWidth != iMin) {
                    i8 = 1073741824;
                    iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                } else {
                    i8 = 1073741824;
                }
                if (measuredHeight != measuredHeight2) {
                    iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                }
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                int measuredWidth11 = view.getMeasuredWidth();
                measuredHeight2 = view.getMeasuredHeight();
                iMin = measuredWidth11;
                i9 = -1;
                baseline = view.getBaseline();
            } else {
                if (measuredWidth != iMin) {
                    i8 = 1073741824;
                    iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                } else {
                    i8 = 1073741824;
                }
                if (measuredHeight != measuredHeight2) {
                    iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                }
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                int measuredWidth12 = view.getMeasuredWidth();
                measuredHeight2 = view.getMeasuredHeight();
                iMin = measuredWidth12;
                i9 = -1;
                baseline = view.getBaseline();
            }
        } else {
            if (view instanceof r) {
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
            } else {
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
            }
            measuredWidth = view.getMeasuredWidth();
            measuredHeight = view.getMeasuredHeight();
            int baseline8 = view.getBaseline();
            if (z2) {
                i3 = 0;
                iArr[0] = measuredWidth;
                iArr[2] = measuredHeight;
            } else {
                i3 = 0;
                iArr[0] = 0;
                iArr[2] = 0;
            }
            if (z3) {
                iArr[1] = measuredHeight;
                iArr[3] = measuredWidth;
            } else {
                iArr[1] = i3;
                iArr[3] = i3;
            }
            i4 = dVar.f3095m;
            if (i4 > 0) {
                iMin = Math.max(i4, measuredWidth);
            } else {
                iMin = measuredWidth;
            }
            i5 = dVar.f3096n;
            if (i5 > 0) {
                iMin = Math.min(i5, iMin);
            }
            i6 = dVar.f3098p;
            if (i6 > 0) {
                measuredHeight2 = Math.max(i6, measuredHeight);
            } else {
                measuredHeight2 = measuredHeight;
            }
            i7 = dVar.f3099q;
            if (i7 > 0) {
                measuredHeight2 = Math.min(i7, measuredHeight2);
            }
            if (!z8) {
                if (z9) {
                    measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
                }
            } else if (z9) {
                measuredHeight2 = (int) ((iMin / dVar.f3068L) + 0.5f);
            }
            if (measuredWidth == iMin) {
                if (measuredWidth != iMin) {
                    i8 = 1073741824;
                    iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                } else {
                    i8 = 1073741824;
                }
                if (measuredHeight != measuredHeight2) {
                    iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                }
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                int measuredWidth13 = view.getMeasuredWidth();
                measuredHeight2 = view.getMeasuredHeight();
                iMin = measuredWidth13;
                i9 = -1;
                baseline = view.getBaseline();
            } else {
                if (measuredWidth != iMin) {
                    i8 = 1073741824;
                    iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(iMin, 1073741824);
                } else {
                    i8 = 1073741824;
                }
                if (measuredHeight != measuredHeight2) {
                    iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(measuredHeight2, i8);
                }
                view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
                int measuredWidth14 = view.getMeasuredWidth();
                measuredHeight2 = view.getMeasuredHeight();
                iMin = measuredWidth14;
                i9 = -1;
                baseline = view.getBaseline();
            }
        }
        if (baseline != i9) {
            z10 = true;
        } else {
            z10 = false;
        }
        if (iMin == bVar.f3202c) {
            z11 = true;
        } else {
            z11 = true;
        }
        bVar.f3206i = z11;
        if (eVar.f3331X) {
            z10 = true;
        }
        if (z10) {
            bVar.f3206i = true;
        }
        bVar.f3204e = iMin;
        bVar.f = measuredHeight2;
        bVar.f3205h = z10;
        bVar.g = baseline;
    }
}
