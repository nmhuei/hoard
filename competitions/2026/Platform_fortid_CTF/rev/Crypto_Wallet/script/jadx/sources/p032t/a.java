package p032t;

import X.d;
import p030s.c;
import p030s.e;
import p030s.i;

/* JADX INFO: loaded from: classes.dex */
public final class a extends i {

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public int f3038f0;
    public boolean g0;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public int f3039h0;

    @Override // p032t.d
    public final void a(e eVar) {
        boolean z2;
        int i2;
        int i3;
        c[] cVarArr = this.F;
        c cVar = this.f3106x;
        cVarArr[0] = cVar;
        c cVar2 = this.f3107y;
        int i4 = 2;
        cVarArr[2] = cVar2;
        c cVar3 = this.f3108z;
        cVarArr[1] = cVar3;
        c cVar4 = this.f3058A;
        cVarArr[3] = cVar4;
        for (c cVar5 : cVarArr) {
            cVar5.g = eVar.j(cVar5);
        }
        int i5 = this.f3038f0;
        if (i5 < 0 || i5 >= 4) {
            return;
        }
        c cVar6 = cVarArr[i5];
        int i6 = 0;
        while (true) {
            if (i6 >= this.f3176e0) {
                z2 = false;
                break;
            }
            d dVar = this.f3175d0[i6];
            if ((this.g0 || dVar.b()) && ((((i3 = this.f3038f0) == 0 || i3 == 1) && dVar.f3087c0[0] == 3 && dVar.f3106x.f3056d != null && dVar.f3108z.f3056d != null) || ((i3 == 2 || i3 == 3) && dVar.f3087c0[1] == 3 && dVar.f3107y.f3056d != null && dVar.f3058A.f3056d != null))) {
                z2 = true;
                break;
            }
            i6++;
        }
        boolean z3 = cVar.e() || cVar3.e();
        boolean z4 = cVar2.e() || cVar4.e();
        int i7 = (z2 || !(((i2 = this.f3038f0) == 0 && z3) || ((i2 == 2 && z4) || ((i2 == 1 && z3) || (i2 == 3 && z4))))) ? 4 : 5;
        int i8 = 0;
        while (i8 < this.f3176e0) {
            d dVar2 = this.f3175d0[i8];
            if (this.g0 || dVar2.b()) {
                i iVarJ = eVar.j(dVar2.F[this.f3038f0]);
                int i9 = this.f3038f0;
                c cVar7 = dVar2.F[i9];
                cVar7.g = iVarJ;
                c cVar8 = cVar7.f3056d;
                int i10 = (cVar8 == null || cVar8.b != this) ? 0 : cVar7.f3057e;
                if (i9 == 0 || i9 == i4) {
                    i iVar = cVar6.g;
                    int i11 = this.f3039h0 - i10;
                    c cVarK = eVar.k();
                    i iVarL = eVar.l();
                    iVarL.f3018d = 0;
                    cVarK.c(iVar, iVarJ, iVarL, i11);
                    eVar.c(cVarK);
                } else {
                    i iVar2 = cVar6.g;
                    int i12 = this.f3039h0 + i10;
                    c cVarK2 = eVar.k();
                    i iVarL2 = eVar.l();
                    iVarL2.f3018d = 0;
                    cVarK2.b(iVar2, iVarJ, iVarL2, i12);
                    eVar.c(cVarK2);
                }
                eVar.e(cVar6.g, iVarJ, this.f3039h0 + i10, i7);
            }
            i8++;
            i4 = 2;
        }
        int i13 = this.f3038f0;
        if (i13 == 0) {
            eVar.e(cVar3.g, cVar.g, 0, 8);
            eVar.e(cVar.g, this.f3065I.f3108z.g, 0, 4);
            eVar.e(cVar.g, this.f3065I.f3106x.g, 0, 0);
            return;
        }
        if (i13 == 1) {
            eVar.e(cVar.g, cVar3.g, 0, 8);
            eVar.e(cVar.g, this.f3065I.f3106x.g, 0, 4);
            eVar.e(cVar.g, this.f3065I.f3108z.g, 0, 0);
        } else if (i13 == 2) {
            eVar.e(cVar4.g, cVar2.g, 0, 8);
            eVar.e(cVar2.g, this.f3065I.f3058A.g, 0, 4);
            eVar.e(cVar2.g, this.f3065I.f3107y.g, 0, 0);
        } else if (i13 == 3) {
            eVar.e(cVar2.g, cVar4.g, 0, 8);
            eVar.e(cVar2.g, this.f3065I.f3107y.g, 0, 4);
            eVar.e(cVar2.g, this.f3065I.f3058A.g, 0, 0);
        }
    }

    @Override // p032t.d
    public final boolean b() {
        return true;
    }

    @Override // p032t.d
    public final String toString() {
        String strE = "[Barrier] " + this.f3079W + " {";
        for (int i2 = 0; i2 < this.f3176e0; i2++) {
            d dVar = this.f3175d0[i2];
            if (i2 > 0) {
                strE = d.e(strE, ", ");
            }
            strE = strE + dVar.f3079W;
        }
        return d.e(strE, "}");
    }
}
