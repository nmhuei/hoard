package f1;

import java.math.BigInteger;

/* JADX INFO: loaded from: classes.dex */
public final class j extends k {
    /*  JADX ERROR: Type inference failed
        jadx.core.utils.exceptions.JadxOverflowException: Type inference error: updates count limit reached with updateSeq = 5221. Try increasing type updates limit count.
        	at jadx.core.utils.ErrorsCounter.addError(ErrorsCounter.java:59)
        	at jadx.core.utils.ErrorsCounter.error(ErrorsCounter.java:31)
        	at jadx.core.dex.attributes.nodes.NotificationAttrNode.addError(NotificationAttrNode.java:19)
        	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:79)
        */
    @Override // f1.k
    public final f1.k a(f1.k r17) {
        /*
            Method dump skipped, instruction units count: 522
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: f1.j.a(f1.k):f1.k");
    }

    @Override // f1.k
    public final boolean c() {
        b();
        return f().v();
    }

    @Override // f1.k
    public final k k() {
        if (i()) {
            return this;
        }
        e eVar = this.f2347a;
        int i2 = eVar.f;
        v vVar = this.f2348c;
        v vVar2 = this.b;
        return i2 != 0 ? new j(eVar, vVar2, vVar.p(), this.f2349d) : new j(eVar, vVar2, vVar.p());
    }

    @Override // f1.k
    public final boolean n() {
        e eVar = this.f2347a;
        v vVarL = eVar.b;
        v vVarL2 = eVar.f2334c;
        v vVarR = this.f2348c.r();
        int iD = d();
        if (iD != 0) {
            v[] vVarArr = this.f2349d;
            if (iD == 1) {
                v vVar = vVarArr[0];
                if (!vVar.j()) {
                    v vVarR2 = vVar.r();
                    v vVarL3 = vVar.l(vVarR2);
                    vVarR = vVarR.l(vVar);
                    vVarL = vVarL.l(vVarR2);
                    vVarL2 = vVarL2.l(vVarL3);
                }
            } else {
                if (iD != 2 && iD != 3 && iD != 4) {
                    throw new IllegalStateException("unsupported coordinate system");
                }
                v vVar2 = vVarArr[0];
                if (!vVar2.j()) {
                    v vVarR3 = vVar2.r();
                    v vVarR4 = vVarR3.r();
                    v vVarL4 = vVarR3.l(vVarR4);
                    vVarL = vVarL.l(vVarR4);
                    vVarL2 = vVarL2.l(vVarL4);
                }
            }
        }
        v vVar3 = this.b;
        return vVarR.equals(vVar3.r().a(vVarL).l(vVar3).a(vVarL2));
    }

    @Override // f1.k
    public final k r() {
        if (i()) {
            return this;
        }
        v vVar = this.f2348c;
        if (vVar.k()) {
            return this;
        }
        e eVar = this.f2347a;
        int i2 = eVar.f;
        if (i2 != 0) {
            return i2 != 4 ? t().a(this) : x(false).a(this);
        }
        v vVarA = vVar.a(vVar);
        v vVarR = vVarA.r();
        v vVar2 = this.b;
        v vVarR2 = vVar2.r();
        v vVarA2 = vVarR2.a(vVarR2).a(vVarR2).a(eVar.b);
        v vVarU = vVar2.a(vVar2).a(vVar2).l(vVarR).u(vVarA2.r());
        if (vVarU.k()) {
            return eVar.j();
        }
        v vVarI = vVarU.l(vVarA).i();
        v vVarL = vVarU.l(vVarI).l(vVarA2);
        v vVarU2 = vVarR.r().l(vVarI).u(vVarL);
        v vVarA3 = vVarU2.u(vVarL).l(vVarL.a(vVarU2)).a(vVar2);
        return new j(eVar, vVarA3, vVar2.u(vVarA3).l(vVarU2).u(vVar));
    }

    @Override // f1.k
    public final k s(int i2) {
        v vVarR;
        if (i2 < 0) {
            throw new IllegalArgumentException("'e' cannot be negative");
        }
        if (i2 == 0 || i()) {
            return this;
        }
        if (i2 == 1) {
            return t();
        }
        v vVarU = this.f2348c;
        boolean zK = vVarU.k();
        e eVar = this.f2347a;
        if (zK) {
            return eVar.j();
        }
        int i3 = eVar.f;
        v vVarA = eVar.b;
        v[] vVarArr = this.f2349d;
        int i4 = 0;
        v vVarH = vVarArr.length < 1 ? eVar.h(a.b) : vVarArr[0];
        boolean zJ = vVarH.j();
        v vVarL = this.b;
        if (!zJ && i3 != 0) {
            if (i3 == 1) {
                vVarR = vVarH.r();
                vVarL = vVarL.l(vVarH);
                vVarU = vVarU.l(vVarR);
            } else if (i3 == 2) {
                vVarR = null;
            } else {
                if (i3 != 4) {
                    throw new IllegalStateException("unsupported coordinate system");
                }
                vVarA = w();
            }
            vVarA = v(vVarH, vVarR);
        }
        while (i4 < i2) {
            if (vVarU.k()) {
                return eVar.j();
            }
            v vVarR2 = vVarL.r();
            v vVarA2 = vVarR2.a(vVarR2).a(vVarR2);
            v vVarA3 = vVarU.a(vVarU);
            v vVarL2 = vVarA3.l(vVarU);
            v vVarL3 = vVarL.l(vVarL2);
            v vVarA4 = vVarL3.a(vVarL3);
            v vVarR3 = vVarL2.r();
            v vVarA5 = vVarR3.a(vVarR3);
            if (!vVarA.k()) {
                vVarA2 = vVarA2.a(vVarA);
                v vVarL4 = vVarA5.l(vVarA);
                vVarA = vVarL4.a(vVarL4);
            }
            v vVarU2 = vVarA2.r().u(vVarA4.a(vVarA4));
            vVarU = vVarA2.l(vVarA4.u(vVarU2)).u(vVarA5);
            vVarH = vVarH.j() ? vVarA3 : vVarA3.l(vVarH);
            i4++;
            vVarL = vVarU2;
        }
        if (i3 == 0) {
            v vVarI = vVarH.i();
            v vVarR4 = vVarI.r();
            return new j(eVar, vVarL.l(vVarR4), vVarU.l(vVarR4.l(vVarI)));
        }
        if (i3 == 1) {
            return new j(eVar, vVarL.l(vVarH), vVarU, new v[]{vVarH.l(vVarH.r())});
        }
        if (i3 == 2) {
            return new j(eVar, vVarL, vVarU, new v[]{vVarH});
        }
        if (i3 == 4) {
            return new j(eVar, vVarL, vVarU, new v[]{vVarH, vVarA});
        }
        throw new IllegalStateException("unsupported coordinate system");
    }

    @Override // f1.k
    public final k t() {
        v vVarU;
        v vVarL;
        if (i()) {
            return this;
        }
        v vVar = this.f2348c;
        boolean zK = vVar.k();
        e eVar = this.f2347a;
        if (zK) {
            return eVar.j();
        }
        int i2 = eVar.f;
        v vVar2 = this.b;
        if (i2 == 0) {
            v vVarR = vVar2.r();
            v vVarD = vVarR.a(vVarR).a(vVarR).a(eVar.b).d(vVar.a(vVar));
            v vVarU2 = vVarD.r().u(vVar2.a(vVar2));
            return new j(eVar, vVarU2, vVarD.l(vVar2.u(vVarU2)).u(vVar));
        }
        v[] vVarArr = this.f2349d;
        if (i2 == 1) {
            v vVar3 = vVarArr[0];
            boolean zJ = vVar3.j();
            v vVarL2 = eVar.b;
            if (!vVarL2.k() && !zJ) {
                vVarL2 = vVarL2.l(vVar3.r());
            }
            v vVarR2 = vVar2.r();
            v vVarA = vVarL2.a(vVarR2.a(vVarR2).a(vVarR2));
            v vVarL3 = zJ ? vVar : vVar.l(vVar3);
            v vVarR3 = zJ ? vVar.r() : vVarL3.l(vVar);
            v vVarL4 = vVar2.l(vVarR3);
            v vVarA2 = vVarL4.a(vVarL4);
            v vVarA3 = vVarA2.a(vVarA2);
            v vVarU3 = vVarA.r().u(vVarA3.a(vVarA3));
            v vVarA4 = vVarL3.a(vVarL3);
            v vVarL5 = vVarU3.l(vVarA4);
            v vVarA5 = vVarR3.a(vVarR3);
            v vVarL6 = vVarA3.u(vVarU3).l(vVarA);
            v vVarR4 = vVarA5.r();
            v vVarU4 = vVarL6.u(vVarR4.a(vVarR4));
            v vVarA6 = zJ ? vVarA5.a(vVarA5) : vVarA4.r();
            return new j(eVar, vVarL5, vVarU4, new v[]{vVarA6.a(vVarA6).l(vVarL3)});
        }
        if (i2 != 2) {
            if (i2 == 4) {
                return x(true);
            }
            throw new IllegalStateException("unsupported coordinate system");
        }
        v vVar4 = vVarArr[0];
        boolean zJ2 = vVar4.j();
        v vVarR5 = vVar.r();
        v vVarR6 = vVarR5.r();
        v vVarL7 = eVar.b;
        v vVarP = vVarL7.p();
        if (vVarP.w().equals(BigInteger.valueOf(3L))) {
            v vVarR7 = zJ2 ? vVar4 : vVar4.r();
            v vVarL8 = vVar2.a(vVarR7).l(vVar2.u(vVarR7));
            vVarU = vVarL8.a(vVarL8).a(vVarL8);
            vVarL = vVarR5.l(vVar2);
        } else {
            v vVarR8 = vVar2.r();
            v vVarA7 = vVarR8.a(vVarR8).a(vVarR8);
            if (zJ2) {
                vVarU = vVarA7.a(vVarL7);
            } else if (vVarL7.k()) {
                vVarU = vVarA7;
            } else {
                v vVarR9 = vVar4.r().r();
                if (vVarP.c() < vVarL7.c()) {
                    vVarU = vVarA7.u(vVarR9.l(vVarP));
                } else {
                    vVarL7 = vVarR9.l(vVarL7);
                    vVarU = vVarA7.a(vVarL7);
                }
            }
            vVarL = vVar2.l(vVarR5);
        }
        v vVarA8 = vVarL.a(vVarL);
        v vVarA9 = vVarA8.a(vVarA8);
        v vVarU5 = vVarU.r().u(vVarA9.a(vVarA9));
        v vVarL9 = vVarA9.u(vVarU5).l(vVarU);
        v vVarA10 = vVarR6.a(vVarR6);
        v vVarA11 = vVarA10.a(vVarA10);
        v vVarU6 = vVarL9.u(vVarA11.a(vVarA11));
        v vVarA12 = vVar.a(vVar);
        if (!zJ2) {
            vVarA12 = vVarA12.l(vVar4);
        }
        return new j(eVar, vVarU5, vVarU6, new v[]{vVarA12});
    }

    @Override // f1.k
    public final k u(k kVar) {
        if (this == kVar) {
            return r();
        }
        if (i()) {
            return kVar;
        }
        if (kVar.i()) {
            return t();
        }
        v vVar = this.f2348c;
        if (vVar.k()) {
            return kVar;
        }
        e eVar = this.f2347a;
        int i2 = eVar.f;
        if (i2 != 0) {
            return i2 != 4 ? t().a(kVar) : x(false).a(kVar);
        }
        v vVar2 = kVar.b;
        v vVar3 = this.b;
        v vVarU = vVar2.u(vVar3);
        v vVarU2 = kVar.f2348c.u(vVar);
        if (vVarU.k()) {
            return vVarU2.k() ? r() : this;
        }
        v vVarR = vVarU.r();
        v vVarU3 = vVarR.l(vVar3.a(vVar3).a(vVar2)).u(vVarU2.r());
        if (vVarU3.k()) {
            return eVar.j();
        }
        v vVarI = vVarU3.l(vVarU).i();
        v vVarL = vVarU3.l(vVarI).l(vVarU2);
        v vVarU4 = vVar.a(vVar).l(vVarR).l(vVarU).l(vVarI).u(vVarL);
        v vVarA = vVarU4.u(vVarL).l(vVarL.a(vVarU4)).a(vVar2);
        return new j(eVar, vVarA, vVar3.u(vVarA).l(vVarU4).u(vVar));
    }

    public final v v(v vVar, v vVar2) {
        v vVar3 = this.f2347a.b;
        if (vVar3.k() || vVar.j()) {
            return vVar3;
        }
        if (vVar2 == null) {
            vVar2 = vVar.r();
        }
        v vVarR = vVar2.r();
        v vVarP = vVar3.p();
        return vVarP.c() < vVar3.c() ? vVarR.l(vVarP).p() : vVarR.l(vVar3);
    }

    public final v w() {
        v[] vVarArr = this.f2349d;
        v vVar = vVarArr[1];
        if (vVar != null) {
            return vVar;
        }
        v vVarV = v(vVarArr[0], null);
        vVarArr[1] = vVarV;
        return vVarV;
    }

    public final j x(boolean z2) {
        v vVarA;
        v vVar = this.f2349d[0];
        v vVarW = w();
        v vVar2 = this.b;
        v vVarR = vVar2.r();
        v vVarA2 = vVarR.a(vVarR).a(vVarR).a(vVarW);
        v vVar3 = this.f2348c;
        v vVarA3 = vVar3.a(vVar3);
        v vVarL = vVarA3.l(vVar3);
        v vVarL2 = vVar2.l(vVarL);
        v vVarA4 = vVarL2.a(vVarL2);
        v vVarU = vVarA2.r().u(vVarA4.a(vVarA4));
        v vVarR2 = vVarL.r();
        v vVarA5 = vVarR2.a(vVarR2);
        v vVarU2 = vVarA2.l(vVarA4.u(vVarU)).u(vVarA5);
        if (z2) {
            v vVarL3 = vVarA5.l(vVarW);
            vVarA = vVarL3.a(vVarL3);
        } else {
            vVarA = null;
        }
        if (!vVar.j()) {
            vVarA3 = vVarA3.l(vVar);
        }
        return new j(this.f2347a, vVarU, vVarU2, new v[]{vVarA3, vVarA});
    }
}
