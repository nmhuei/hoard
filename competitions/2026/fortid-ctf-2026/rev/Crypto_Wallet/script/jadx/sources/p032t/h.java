package p032t;

import X.d;
import java.util.ArrayList;
import p030s.c;
import p030s.e;
import p030s.i;

/* JADX INFO: loaded from: classes.dex */
public final class h extends d {

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public float f3171d0 = -1.0f;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public int f3172e0 = -1;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public int f3173f0 = -1;
    public c g0 = this.f3107y;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public int f3174h0 = 0;

    public h() {
        this.f3063G.clear();
        this.f3063G.add(this.g0);
        int length = this.F.length;
        for (int i2 = 0; i2 < length; i2++) {
            this.F[i2] = this.g0;
        }
    }

    @Override // p032t.d
    public final void A(e eVar) {
        if (this.f3065I == null) {
            return;
        }
        c cVar = this.g0;
        eVar.getClass();
        int iM = e.m(cVar);
        if (this.f3174h0 == 1) {
            this.f3070N = iM;
            this.f3071O = 0;
            v(this.f3065I.i());
            y(0);
            return;
        }
        this.f3070N = 0;
        this.f3071O = iM;
        y(this.f3065I.l());
        v(0);
    }

    public final void B(int i2) {
        if (this.f3174h0 == i2) {
            return;
        }
        this.f3174h0 = i2;
        ArrayList arrayList = this.f3063G;
        arrayList.clear();
        if (this.f3174h0 == 1) {
            this.g0 = this.f3106x;
        } else {
            this.g0 = this.f3107y;
        }
        arrayList.add(this.g0);
        c[] cVarArr = this.F;
        int length = cVarArr.length;
        for (int i3 = 0; i3 < length; i3++) {
            cVarArr[i3] = this.g0;
        }
    }

    @Override // p032t.d
    public final void a(e eVar) {
        e eVar2 = (e) this.f3065I;
        if (eVar2 == null) {
            return;
        }
        c cVarG = eVar2.g(2);
        c cVarG2 = eVar2.g(4);
        d dVar = this.f3065I;
        boolean z2 = dVar != null && dVar.f3087c0[0] == 2;
        if (this.f3174h0 == 0) {
            cVarG = eVar2.g(3);
            cVarG2 = eVar2.g(5);
            d dVar2 = this.f3065I;
            z2 = dVar2 != null && dVar2.f3087c0[1] == 2;
        }
        if (this.f3172e0 != -1) {
            i iVarJ = eVar.j(this.g0);
            eVar.e(iVarJ, eVar.j(cVarG), this.f3172e0, 8);
            if (z2) {
                eVar.f(eVar.j(cVarG2), iVarJ, 0, 5);
                return;
            }
            return;
        }
        if (this.f3173f0 != -1) {
            i iVarJ2 = eVar.j(this.g0);
            i iVarJ3 = eVar.j(cVarG2);
            eVar.e(iVarJ2, iVarJ3, -this.f3173f0, 8);
            if (z2) {
                eVar.f(iVarJ2, eVar.j(cVarG), 0, 5);
                eVar.f(iVarJ3, iVarJ2, 0, 5);
                return;
            }
            return;
        }
        if (this.f3171d0 != -1.0f) {
            i iVarJ4 = eVar.j(this.g0);
            i iVarJ5 = eVar.j(cVarG2);
            float f = this.f3171d0;
            c cVarK = eVar.k();
            cVarK.f2998d.i(iVarJ4, -1.0f);
            cVarK.f2998d.i(iVarJ5, f);
            eVar.c(cVarK);
        }
    }

    @Override // p032t.d
    public final boolean b() {
        return true;
    }

    @Override // p032t.d
    public final c g(int i2) {
        switch (p030s.h.a(i2)) {
            case 0:
            case 5:
            case 6:
            case 7:
            case 8:
                return null;
            case 1:
            case 3:
                if (this.f3174h0 == 1) {
                    return this.g0;
                }
                break;
            case 2:
            case 4:
                if (this.f3174h0 == 0) {
                    return this.g0;
                }
                break;
        }
        throw new AssertionError(d.f(i2));
    }
}
