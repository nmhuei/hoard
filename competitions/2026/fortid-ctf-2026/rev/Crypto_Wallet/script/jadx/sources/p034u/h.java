package p034u;

import p032t.d;

/* JADX INFO: loaded from: classes.dex */
public final class h extends m {
    @Override // p034u.d
    public final void a(d dVar) {
        f fVar = this.f3233h;
        if (fVar.f3216c && !fVar.f3221j) {
            fVar.d((int) ((((f) fVar.f3223l.get(0)).g * ((p032t.h) this.b).f3171d0) + 0.5f));
        }
    }

    @Override // p034u.m
    public final void d() {
        d dVar = this.b;
        p032t.h hVar = (p032t.h) dVar;
        int i2 = hVar.f3172e0;
        int i3 = hVar.f3173f0;
        int i4 = hVar.f3174h0;
        f fVar = this.f3233h;
        if (i4 == 1) {
            if (i2 != -1) {
                fVar.f3223l.add(dVar.f3065I.f3088d.f3233h);
                this.b.f3065I.f3088d.f3233h.f3222k.add(fVar);
                fVar.f = i2;
            } else if (i3 != -1) {
                fVar.f3223l.add(dVar.f3065I.f3088d.f3234i);
                this.b.f3065I.f3088d.f3234i.f3222k.add(fVar);
                fVar.f = -i3;
            } else {
                fVar.b = true;
                fVar.f3223l.add(dVar.f3065I.f3088d.f3234i);
                this.b.f3065I.f3088d.f3234i.f3222k.add(fVar);
            }
            m(this.b.f3088d.f3233h);
            m(this.b.f3088d.f3234i);
            return;
        }
        if (i2 != -1) {
            fVar.f3223l.add(dVar.f3065I.f3089e.f3233h);
            this.b.f3065I.f3089e.f3233h.f3222k.add(fVar);
            fVar.f = i2;
        } else if (i3 != -1) {
            fVar.f3223l.add(dVar.f3065I.f3089e.f3234i);
            this.b.f3065I.f3089e.f3234i.f3222k.add(fVar);
            fVar.f = -i3;
        } else {
            fVar.b = true;
            fVar.f3223l.add(dVar.f3065I.f3089e.f3234i);
            this.b.f3065I.f3089e.f3234i.f3222k.add(fVar);
        }
        m(this.b.f3089e.f3233h);
        m(this.b.f3089e.f3234i);
    }

    @Override // p034u.m
    public final void e() {
        d dVar = this.b;
        int i2 = ((p032t.h) dVar).f3174h0;
        f fVar = this.f3233h;
        if (i2 == 1) {
            dVar.f3070N = fVar.g;
        } else {
            dVar.f3071O = fVar.g;
        }
    }

    @Override // p034u.m
    public final void f() {
        this.f3233h.c();
    }

    @Override // p034u.m
    public final boolean k() {
        return false;
    }

    public final void m(f fVar) {
        f fVar2 = this.f3233h;
        fVar2.f3222k.add(fVar);
        fVar.f3223l.add(fVar2);
    }
}
