package p030s;

import H0.n;
import X.d;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public class c {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public b f2998d;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public i f2996a = null;
    public float b = 0.0f;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public ArrayList f2997c = new ArrayList();

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f2999e = false;

    public c(n nVar) {
        this.f2998d = new a(this, nVar);
    }

    public final void a(e eVar, int i2) {
        this.f2998d.i(eVar.i(i2), 1.0f);
        this.f2998d.i(eVar.i(i2), -1.0f);
    }

    public final void b(i iVar, i iVar2, i iVar3, int i2) {
        boolean z2 = false;
        if (i2 != 0) {
            if (i2 < 0) {
                i2 *= -1;
                z2 = true;
            }
            this.b = i2;
        }
        if (z2) {
            this.f2998d.i(iVar, 1.0f);
            this.f2998d.i(iVar2, -1.0f);
            this.f2998d.i(iVar3, -1.0f);
        } else {
            this.f2998d.i(iVar, -1.0f);
            this.f2998d.i(iVar2, 1.0f);
            this.f2998d.i(iVar3, 1.0f);
        }
    }

    public final void c(i iVar, i iVar2, i iVar3, int i2) {
        boolean z2 = false;
        if (i2 != 0) {
            if (i2 < 0) {
                i2 *= -1;
                z2 = true;
            }
            this.b = i2;
        }
        if (z2) {
            this.f2998d.i(iVar, 1.0f);
            this.f2998d.i(iVar2, -1.0f);
            this.f2998d.i(iVar3, 1.0f);
        } else {
            this.f2998d.i(iVar, -1.0f);
            this.f2998d.i(iVar2, 1.0f);
            this.f2998d.i(iVar3, -1.0f);
        }
    }

    public i d(boolean[] zArr) {
        return e(zArr, null);
    }

    public final i e(boolean[] zArr, i iVar) {
        int i2;
        int iK = this.f2998d.k();
        i iVar2 = null;
        float f = 0.0f;
        for (int i3 = 0; i3 < iK; i3++) {
            float fA = this.f2998d.a(i3);
            if (fA < 0.0f) {
                i iVarB = this.f2998d.b(i3);
                if ((zArr == null || !zArr[iVarB.b]) && iVarB != iVar && (((i2 = iVarB.f3024l) == 3 || i2 == 4) && fA < f)) {
                    f = fA;
                    iVar2 = iVarB;
                }
            }
        }
        return iVar2;
    }

    public final void f(i iVar) {
        i iVar2 = this.f2996a;
        if (iVar2 != null) {
            this.f2998d.i(iVar2, -1.0f);
            this.f2996a = null;
        }
        float fH = this.f2998d.h(iVar, true) * (-1.0f);
        this.f2996a = iVar;
        if (fH == 1.0f) {
            return;
        }
        this.b /= fH;
        this.f2998d.f(fH);
    }

    public final void g(i iVar, boolean z2) {
        if (iVar.f) {
            float fC = this.f2998d.c(iVar);
            this.b = (iVar.f3019e * fC) + this.b;
            this.f2998d.h(iVar, z2);
            if (z2) {
                iVar.b(this);
            }
        }
    }

    public void h(c cVar, boolean z2) {
        float fD = this.f2998d.d(cVar, z2);
        this.b = (cVar.b * fD) + this.b;
        if (z2) {
            cVar.f2996a.b(this);
        }
    }

    public String toString() {
        boolean z2;
        String strE = d.e(this.f2996a == null ? "0" : "" + this.f2996a, " = ");
        if (this.b != 0.0f) {
            strE = strE + this.b;
            z2 = true;
        } else {
            z2 = false;
        }
        int iK = this.f2998d.k();
        for (int i2 = 0; i2 < iK; i2++) {
            i iVarB = this.f2998d.b(i2);
            if (iVarB != null) {
                float fA = this.f2998d.a(i2);
                if (fA != 0.0f) {
                    String string = iVarB.toString();
                    if (z2) {
                        if (fA > 0.0f) {
                            strE = d.e(strE, " + ");
                        } else {
                            strE = d.e(strE, " - ");
                            fA *= -1.0f;
                        }
                    } else if (fA < 0.0f) {
                        strE = d.e(strE, "- ");
                        fA *= -1.0f;
                    }
                    strE = fA == 1.0f ? d.e(strE, string) : strE + fA + " " + string;
                    z2 = true;
                }
            }
        }
        return !z2 ? d.e(strE, "0.0") : strE;
    }
}
