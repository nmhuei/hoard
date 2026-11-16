package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class i extends k {
    @Override // f1.k
    public final k a(k kVar) {
        v vVarL;
        v vVarL2;
        v vVarL3;
        v vVarL4;
        v vVarA;
        v vVarA2;
        if (i()) {
            return kVar;
        }
        if (kVar.i()) {
            return this;
        }
        e eVar = this.f2347a;
        int i2 = eVar.f;
        v vVar = this.f2348c;
        v vVar2 = kVar.f2348c;
        v vVarL5 = this.b;
        v vVar3 = kVar.b;
        if (i2 == 0) {
            v vVarA3 = vVarL5.a(vVar3);
            v vVarA4 = vVar.a(vVar2);
            if (vVarA3.k()) {
                return vVarA4.k() ? t() : eVar.j();
            }
            v vVarD = vVarA4.d(vVarA3);
            v vVarA5 = vVarD.r().a(vVarD).a(vVarA3).a(eVar.b);
            return new i(eVar, vVarA5, vVarD.l(vVarL5.a(vVarA5)).a(vVarA5).a(vVar));
        }
        v[] vVarArr = this.f2349d;
        v[] vVarArr2 = kVar.f2349d;
        if (i2 == 1) {
            v vVarL6 = vVarArr[0];
            v vVar4 = vVarArr2[0];
            boolean zJ = vVar4.j();
            v vVarA6 = vVarL6.l(vVar2).a(zJ ? vVar : vVar.l(vVar4));
            v vVarA7 = vVarL6.l(vVar3).a(zJ ? vVarL5 : vVarL5.l(vVar4));
            if (vVarA7.k()) {
                return vVarA6.k() ? t() : eVar.j();
            }
            v vVarR = vVarA7.r();
            v vVarL7 = vVarR.l(vVarA7);
            if (!zJ) {
                vVarL6 = vVarL6.l(vVar4);
            }
            v vVarA8 = vVarA6.a(vVarA7);
            v vVarA9 = vVarA8.n(vVarA6, vVarR, eVar.b).l(vVarL6).a(vVarL7);
            v vVarL8 = vVarA7.l(vVarA9);
            if (!zJ) {
                vVarR = vVarR.l(vVar4);
            }
            return new i(eVar, vVarL8, vVarA6.n(vVarL5, vVarA7, vVar).n(vVarR, vVarA8, vVarA9), new v[]{vVarL7.l(vVarL6)});
        }
        if (i2 != 6) {
            throw new IllegalStateException("unsupported coordinate system");
        }
        if (vVarL5.k()) {
            return vVar3.k() ? eVar.j() : kVar.a(this);
        }
        v vVar5 = vVarArr[0];
        v vVar6 = vVarArr2[0];
        boolean zJ2 = vVar5.j();
        if (zJ2) {
            vVarL = vVar2;
            vVarL2 = vVar3;
        } else {
            vVarL2 = vVar3.l(vVar5);
            vVarL = vVar2.l(vVar5);
        }
        boolean zJ3 = vVar6.j();
        if (zJ3) {
            vVarL3 = vVar;
        } else {
            vVarL5 = vVarL5.l(vVar6);
            vVarL3 = vVar.l(vVar6);
        }
        v vVarA10 = vVarL3.a(vVarL);
        v vVarA11 = vVarL5.a(vVarL2);
        if (vVarA11.k()) {
            return vVarA10.k() ? t() : eVar.j();
        }
        if (vVar3.k()) {
            k kVarL = l();
            v vVar7 = kVarL.b;
            v vVarF = kVarL.f();
            v vVarD2 = vVarF.a(vVar2).d(vVar7);
            vVarA2 = vVarD2.r().a(vVarD2).a(vVar7).a(eVar.b);
            if (vVarA2.k()) {
                return new i(eVar, vVarA2, eVar.f2334c.q());
            }
            vVarA = vVarD2.l(vVar7.a(vVarA2)).a(vVarA2).a(vVarF).d(vVarA2).a(vVarA2);
            vVarL4 = eVar.h(a.b);
        } else {
            v vVarR2 = vVarA11.r();
            v vVarL9 = vVarA10.l(vVarL5);
            v vVarL10 = vVarA10.l(vVarL2);
            v vVarL11 = vVarL9.l(vVarL10);
            if (vVarL11.k()) {
                return new i(eVar, vVarL11, eVar.f2334c.q());
            }
            v vVarL12 = vVarA10.l(vVarR2);
            vVarL4 = !zJ3 ? vVarL12.l(vVar6) : vVarL12;
            v vVarS = vVarL10.a(vVarR2).s(vVarL4, vVar.a(vVar5));
            if (!zJ2) {
                vVarL4 = vVarL4.l(vVar5);
            }
            vVarA = vVarS;
            vVarA2 = vVarL11;
        }
        return new i(eVar, vVarA2, vVarA, new v[]{vVarL4});
    }

    @Override // f1.k
    public final boolean c() {
        v vVar = this.b;
        if (vVar.k()) {
            return false;
        }
        int iD = d();
        v vVar2 = this.f2348c;
        if (iD == 5 || iD == 6) {
            return vVar2.v() != vVar.v();
        }
        return vVar2.d(vVar).v();
    }

    @Override // f1.k
    public final v f() {
        int iD = d();
        v vVar = this.f2348c;
        if ((iD != 5 && iD != 6) || i()) {
            return vVar;
        }
        v vVar2 = this.b;
        if (vVar2.k()) {
            return vVar;
        }
        v vVarL = vVar.a(vVar2).l(vVar2);
        if (6 != iD) {
            return vVarL;
        }
        v vVar3 = this.f2349d[0];
        return !vVar3.j() ? vVarL.d(vVar3) : vVarL;
    }

    @Override // f1.k
    public final k k() {
        if (i()) {
            return this;
        }
        v vVar = this.b;
        if (vVar.k()) {
            return this;
        }
        int iD = d();
        e eVar = this.f2347a;
        v vVar2 = this.f2348c;
        if (iD == 0) {
            return new i(eVar, vVar, vVar2.a(vVar));
        }
        v[] vVarArr = this.f2349d;
        if (iD == 1) {
            return new i(eVar, vVar, vVar2.a(vVar), new v[]{vVarArr[0]});
        }
        if (iD == 5) {
            return new i(eVar, vVar, vVar2.b());
        }
        if (iD != 6) {
            throw new IllegalStateException("unsupported coordinate system");
        }
        v vVar3 = vVarArr[0];
        return new i(eVar, vVar, vVar2.a(vVar3), new v[]{vVar3});
    }

    @Override // f1.k
    public final boolean n() {
        v vVarN;
        v vVarS;
        e eVar = this.f2347a;
        v vVarL = eVar.b;
        v vVarL2 = eVar.f2334c;
        int i2 = eVar.f;
        v[] vVarArr = this.f2349d;
        v vVar = this.f2348c;
        v vVar2 = this.b;
        if (i2 != 6) {
            v vVarL3 = vVar.a(vVar2).l(vVar);
            if (i2 != 0) {
                if (i2 != 1) {
                    throw new IllegalStateException("unsupported coordinate system");
                }
                v vVar3 = vVarArr[0];
                if (!vVar3.j()) {
                    v vVarL4 = vVar3.l(vVar3.r());
                    vVarL3 = vVarL3.l(vVar3);
                    vVarL = vVarL.l(vVar3);
                    vVarL2 = vVarL2.l(vVarL4);
                }
            }
            return vVarL3.equals(vVar2.a(vVarL).l(vVar2.r()).a(vVarL2));
        }
        v vVar4 = vVarArr[0];
        boolean zJ = vVar4.j();
        if (vVar2.k()) {
            v vVarR = vVar.r();
            if (!zJ) {
                vVarL2 = vVarL2.l(vVar4.r());
            }
            return vVarR.equals(vVarL2);
        }
        v vVarR2 = vVar2.r();
        if (zJ) {
            vVarN = vVar.r().a(vVar).a(vVarL);
            vVarS = vVarR2.r().a(vVarL2);
        } else {
            v vVarR3 = vVar4.r();
            v vVarR4 = vVarR3.r();
            vVarN = vVar.a(vVar4).n(vVar, vVarL, vVarR3);
            vVarS = vVarR2.s(vVarL2, vVarR4);
        }
        return vVarN.l(vVarR2).equals(vVarS);
    }

    @Override // f1.k
    public final boolean o() {
        e eVar = this.f2347a;
        BigInteger bigInteger = eVar.f2336e;
        if (a.f2320c.equals(bigInteger)) {
            k kVarL = l();
            kVarL.b();
            return ((f) kVarL.b).x() != 0;
        }
        if (!a.f2322e.equals(bigInteger)) {
            return super.o();
        }
        k kVarL2 = l();
        kVarL2.b();
        c cVar = (c) eVar;
        v vVar = eVar.b;
        v vVar2 = kVarL2.b;
        v vVarP = cVar.p(vVar2.a(vVar));
        if (vVarP == null) {
            return false;
        }
        kVarL2.b();
        return ((f) vVar2.l(vVarP).a(kVarL2.f())).x() == 0;
    }

    @Override // f1.k
    public final k p(v vVar) {
        if (i()) {
            return this;
        }
        int iD = d();
        e eVar = this.f2347a;
        v[] vVarArr = this.f2349d;
        v vVar2 = this.f2348c;
        v vVar3 = this.b;
        if (iD == 5) {
            return eVar.d(vVar3, vVar2.a(vVar3).d(vVar).a(vVar3.l(vVar)), vVarArr);
        }
        if (iD != 6) {
            return super.p(vVar);
        }
        v vVar4 = vVarArr[0];
        v vVarL = vVar3.l(vVar.r());
        return eVar.d(vVarL, vVar2.a(vVar3).a(vVarL), new v[]{vVar4.l(vVar)});
    }

    @Override // f1.k
    public final k q(v vVar) {
        if (i()) {
            return this;
        }
        int iD = d();
        if (iD != 5 && iD != 6) {
            return super.q(vVar);
        }
        v vVar2 = this.f2348c;
        v vVar3 = this.b;
        return this.f2347a.d(vVar3, vVar2.a(vVar3).l(vVar).a(vVar3), this.f2349d);
    }

    @Override // f1.k
    public final k t() {
        v vVarA;
        if (i()) {
            return this;
        }
        v vVarL = this.b;
        boolean zK = vVarL.k();
        e eVar = this.f2347a;
        if (zK) {
            return eVar.j();
        }
        int i2 = eVar.f;
        v vVarL2 = this.f2348c;
        if (i2 == 0) {
            v vVarA2 = vVarL2.d(vVarL).a(vVarL);
            v vVarA3 = vVarA2.r().a(vVarA2).a(eVar.b);
            return new i(eVar, vVarA3, vVarL.s(vVarA3, vVarA2.b()));
        }
        v[] vVarArr = this.f2349d;
        if (i2 == 1) {
            v vVar = vVarArr[0];
            boolean zJ = vVar.j();
            v vVarL3 = zJ ? vVarL : vVarL.l(vVar);
            if (!zJ) {
                vVarL2 = vVarL2.l(vVar);
            }
            v vVarR = vVarL.r();
            v vVarA4 = vVarR.a(vVarL2);
            v vVarR2 = vVarL3.r();
            v vVarA5 = vVarA4.a(vVarL3);
            v vVarN = vVarA5.n(vVarA4, vVarR2, eVar.b);
            return new i(eVar, vVarL3.l(vVarN), vVarR.r().n(vVarL3, vVarN, vVarA5), new v[]{vVarL3.l(vVarR2)});
        }
        if (i2 != 6) {
            throw new IllegalStateException("unsupported coordinate system");
        }
        v vVar2 = vVarArr[0];
        boolean zJ2 = vVar2.j();
        v vVarL4 = zJ2 ? vVarL2 : vVarL2.l(vVar2);
        v vVarR3 = zJ2 ? vVar2 : vVar2.r();
        v vVar3 = eVar.b;
        v vVarL5 = zJ2 ? vVar3 : vVar3.l(vVarR3);
        v vVarA6 = vVarL2.r().a(vVarL4).a(vVarL5);
        if (vVarA6.k()) {
            return new i(eVar, vVarA6, eVar.f2334c.q());
        }
        v vVarR4 = vVarA6.r();
        v vVarL6 = zJ2 ? vVarA6 : vVarA6.l(vVarR3);
        v vVar4 = eVar.f2334c;
        if (vVar4.c() < (eVar.i() >> 1)) {
            v vVarR5 = vVarL2.a(vVarL).r();
            vVarA = vVarR5.a(vVarA6).a(vVarR3).l(vVarR5).a(vVar4.j() ? vVarL5.a(vVarR3).r() : vVarL5.s(vVar4, vVarR3.r())).a(vVarR4);
            if (!vVar3.k()) {
                if (!vVar3.j()) {
                    vVarA = vVarA.a(vVar3.b().l(vVarL6));
                }
            }
            return new i(eVar, vVarR4, vVarA, new v[]{vVarL6});
        }
        if (!zJ2) {
            vVarL = vVarL.l(vVar2);
        }
        vVarA = vVarL.s(vVarA6, vVarL4).a(vVarR4);
        vVarA = vVarA.a(vVarL6);
        return new i(eVar, vVarR4, vVarA, new v[]{vVarL6});
    }

    @Override // f1.k
    public final k u(k kVar) {
        if (i()) {
            return kVar;
        }
        if (kVar.i()) {
            return t();
        }
        v vVar = this.b;
        if (vVar.k()) {
            return kVar;
        }
        e eVar = this.f2347a;
        if (eVar.f == 6) {
            v vVar2 = kVar.f2349d[0];
            v vVar3 = kVar.b;
            if (!vVar3.k() && vVar2.j()) {
                v vVar4 = this.f2349d[0];
                v vVarR = vVar.r();
                v vVar5 = this.f2348c;
                v vVarR2 = vVar5.r();
                v vVarR3 = vVar4.r();
                v vVarA = eVar.b.l(vVarR3).a(vVarR2).a(vVar5.l(vVar4));
                v vVarB = kVar.f2348c.b();
                v vVarN = eVar.b.a(vVarB).l(vVarR3).a(vVarR2).n(vVarA, vVarR, vVarR3);
                v vVarL = vVar3.l(vVarR3);
                v vVarR4 = vVarL.a(vVarA).r();
                if (vVarR4.k()) {
                    return vVarN.k() ? kVar.t() : eVar.j();
                }
                if (vVarN.k()) {
                    return new i(eVar, vVarN, eVar.f2334c.q());
                }
                v vVarL2 = vVarN.r().l(vVarL);
                v vVarL3 = vVarN.l(vVarR4).l(vVarR3);
                return new i(eVar, vVarL2, vVarN.a(vVarR4).r().n(vVarA, vVarB, vVarL3), new v[]{vVarL3});
            }
        }
        return t().a(kVar);
    }

    /* JADX WARN: Code duplicated, block: B:19:0x003f  */
    public final i v(int i2) {
        k kVarC;
        if (i()) {
            return this;
        }
        e eVar = this.f2347a;
        int i3 = eVar.f;
        v vVar = this.f2348c;
        v vVar2 = this.b;
        if (i3 == 0) {
            kVarC = eVar.c(vVar2.t(i2), vVar.t(i2));
        } else {
            if (i3 != 1) {
                if (i3 == 5) {
                    kVarC = eVar.c(vVar2.t(i2), vVar.t(i2));
                } else if (i3 != 6) {
                    throw new IllegalStateException("unsupported coordinate system");
                }
            }
            kVarC = eVar.d(vVar2.t(i2), vVar.t(i2), new v[]{this.f2349d[0].t(i2)});
        }
        return (i) kVarC;
    }
}
