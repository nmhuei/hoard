package p034u;

import p030s.h;
import p032t.c;
import p032t.d;

/* JADX INFO: loaded from: classes.dex */
public abstract class m implements d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f3229a;
    public d b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public k f3230c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public int f3231d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final g f3232e = new g(this);
    public int f = 0;
    public boolean g = false;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final f f3233h = new f(this);

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final f f3234i = new f(this);

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f3235j = 1;

    public m(d dVar) {
        this.b = dVar;
    }

    public static void b(f fVar, f fVar2, int i2) {
        fVar.f3223l.add(fVar2);
        fVar.f = i2;
        fVar2.f3222k.add(fVar);
    }

    public static f h(c cVar) {
        c cVar2 = cVar.f3056d;
        if (cVar2 == null) {
            return null;
        }
        int iA = h.a(cVar2.f3055c);
        d dVar = cVar2.b;
        if (iA == 1) {
            return dVar.f3088d.f3233h;
        }
        if (iA == 2) {
            return dVar.f3089e.f3233h;
        }
        if (iA == 3) {
            return dVar.f3088d.f3234i;
        }
        if (iA == 4) {
            return dVar.f3089e.f3234i;
        }
        if (iA != 5) {
            return null;
        }
        return dVar.f3089e.f3227k;
    }

    public static f i(c cVar, int i2) {
        c cVar2 = cVar.f3056d;
        if (cVar2 == null) {
            return null;
        }
        d dVar = cVar2.b;
        m mVar = i2 == 0 ? dVar.f3088d : dVar.f3089e;
        int iA = h.a(cVar2.f3055c);
        if (iA == 1 || iA == 2) {
            return mVar.f3233h;
        }
        if (iA == 3 || iA == 4) {
            return mVar.f3234i;
        }
        return null;
    }

    public final void c(f fVar, f fVar2, int i2, g gVar) {
        fVar.f3223l.add(fVar2);
        fVar.f3223l.add(this.f3232e);
        fVar.f3219h = i2;
        fVar.f3220i = gVar;
        fVar2.f3222k.add(fVar);
        gVar.f3222k.add(fVar);
    }

    public abstract void d();

    public abstract void e();

    public abstract void f();

    public final int g(int i2, int i3) {
        int iMax;
        if (i3 == 0) {
            d dVar = this.b;
            int i4 = dVar.f3096n;
            iMax = Math.max(dVar.f3095m, i2);
            if (i4 > 0) {
                iMax = Math.min(i4, i2);
            }
            if (iMax == i2) {
                return i2;
            }
        } else {
            d dVar2 = this.b;
            int i5 = dVar2.f3099q;
            iMax = Math.max(dVar2.f3098p, i2);
            if (i5 > 0) {
                iMax = Math.min(i5, i2);
            }
            if (iMax == i2) {
                return i2;
            }
        }
        return iMax;
    }

    public long j() {
        g gVar = this.f3232e;
        if (gVar.f3221j) {
            return gVar.g;
        }
        return 0L;
    }

    public abstract boolean k();

    public final void l(c cVar, c cVar2, int i2) {
        f fVarH = h(cVar);
        f fVarH2 = h(cVar2);
        if (fVarH.f3221j && fVarH2.f3221j) {
            int iC = cVar.c() + fVarH.g;
            int iC2 = fVarH2.g - cVar2.c();
            int i3 = iC2 - iC;
            g gVar = this.f3232e;
            if (!gVar.f3221j && this.f3231d == 3) {
                int i4 = this.f3229a;
                if (i4 == 0) {
                    gVar.d(g(i3, i2));
                } else if (i4 == 1) {
                    gVar.d(Math.min(g(gVar.f3224m, i2), i3));
                } else if (i4 == 2) {
                    d dVar = this.b;
                    d dVar2 = dVar.f3065I;
                    if (dVar2 != null) {
                        g gVar2 = (i2 == 0 ? dVar2.f3088d : dVar2.f3089e).f3232e;
                        if (gVar2.f3221j) {
                            gVar.d(g((int) ((gVar2.g * (i2 == 0 ? dVar.f3097o : dVar.f3100r)) + 0.5f), i2));
                        }
                    }
                } else if (i4 == 3) {
                    d dVar3 = this.b;
                    m mVar = dVar3.f3088d;
                    int i5 = mVar.f3231d;
                    l lVar = dVar3.f3089e;
                    if (i5 != 3 || mVar.f3229a != 3 || lVar.f3231d != 3 || lVar.f3229a != 3) {
                        if (i2 == 0) {
                            mVar = lVar;
                        }
                        g gVar3 = mVar.f3232e;
                        if (gVar3.f3221j) {
                            float f = dVar3.f3068L;
                            gVar.d(i2 == 1 ? (int) ((gVar3.g / f) + 0.5f) : (int) ((f * gVar3.g) + 0.5f));
                        }
                    }
                }
            }
            if (gVar.f3221j) {
                int i6 = gVar.g;
                f fVar = this.f3234i;
                f fVar2 = this.f3233h;
                if (i6 == i3) {
                    fVar2.d(iC);
                    fVar.d(iC2);
                    return;
                }
                d dVar4 = this.b;
                float f2 = i2 == 0 ? dVar4.f3075S : dVar4.f3076T;
                if (fVarH == fVarH2) {
                    iC = fVarH.g;
                    iC2 = fVarH2.g;
                    f2 = 0.5f;
                }
                fVar2.d((int) ((((iC2 - iC) - i6) * f2) + iC + 0.5f));
                fVar.d(fVar2.g + gVar.g);
            }
        }
    }
}
