package p034u;

import java.util.Iterator;
import p032t.a;
import p032t.d;

/* JADX INFO: loaded from: classes.dex */
public final class i extends m {
    @Override // p034u.d
    public final void a(d dVar) {
        a aVar = (a) this.b;
        int i2 = aVar.f3038f0;
        f fVar = this.f3233h;
        Iterator it = fVar.f3223l.iterator();
        int i3 = 0;
        int i4 = -1;
        while (it.hasNext()) {
            int i5 = ((f) it.next()).g;
            if (i4 == -1 || i5 < i4) {
                i4 = i5;
            }
            if (i3 < i5) {
                i3 = i5;
            }
        }
        if (i2 == 0 || i2 == 2) {
            fVar.d(i4 + aVar.f3039h0);
        } else {
            fVar.d(i3 + aVar.f3039h0);
        }
    }

    @Override // p034u.m
    public final void d() {
        d dVar = this.b;
        if (dVar instanceof a) {
            f fVar = this.f3233h;
            fVar.b = true;
            a aVar = (a) dVar;
            int i2 = aVar.f3038f0;
            boolean z2 = aVar.g0;
            int i3 = 0;
            if (i2 == 0) {
                fVar.f3218e = 4;
                while (i3 < aVar.f3176e0) {
                    d dVar2 = aVar.f3175d0[i3];
                    if (z2 || dVar2.f3078V != 8) {
                        f fVar2 = dVar2.f3088d.f3233h;
                        fVar2.f3222k.add(fVar);
                        fVar.f3223l.add(fVar2);
                    }
                    i3++;
                }
                m(this.b.f3088d.f3233h);
                m(this.b.f3088d.f3234i);
                return;
            }
            if (i2 == 1) {
                fVar.f3218e = 5;
                while (i3 < aVar.f3176e0) {
                    d dVar3 = aVar.f3175d0[i3];
                    if (z2 || dVar3.f3078V != 8) {
                        f fVar3 = dVar3.f3088d.f3234i;
                        fVar3.f3222k.add(fVar);
                        fVar.f3223l.add(fVar3);
                    }
                    i3++;
                }
                m(this.b.f3088d.f3233h);
                m(this.b.f3088d.f3234i);
                return;
            }
            if (i2 == 2) {
                fVar.f3218e = 6;
                while (i3 < aVar.f3176e0) {
                    d dVar4 = aVar.f3175d0[i3];
                    if (z2 || dVar4.f3078V != 8) {
                        f fVar4 = dVar4.f3089e.f3233h;
                        fVar4.f3222k.add(fVar);
                        fVar.f3223l.add(fVar4);
                    }
                    i3++;
                }
                m(this.b.f3089e.f3233h);
                m(this.b.f3089e.f3234i);
                return;
            }
            if (i2 != 3) {
                return;
            }
            fVar.f3218e = 7;
            while (i3 < aVar.f3176e0) {
                d dVar5 = aVar.f3175d0[i3];
                if (z2 || dVar5.f3078V != 8) {
                    f fVar5 = dVar5.f3089e.f3234i;
                    fVar5.f3222k.add(fVar);
                    fVar.f3223l.add(fVar5);
                }
                i3++;
            }
            m(this.b.f3089e.f3233h);
            m(this.b.f3089e.f3234i);
        }
    }

    @Override // p034u.m
    public final void e() {
        d dVar = this.b;
        if (dVar instanceof a) {
            int i2 = ((a) dVar).f3038f0;
            f fVar = this.f3233h;
            if (i2 == 0 || i2 == 1) {
                dVar.f3070N = fVar.g;
            } else {
                dVar.f3071O = fVar.g;
            }
        }
    }

    @Override // p034u.m
    public final void f() {
        this.f3230c = null;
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
