package b1;

import Z0.i;

/* JADX INFO: loaded from: classes.dex */
public final class d extends Z0.c implements e {
    public Z0.d g = e.b;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Z0.e f1616h;

    public d(int i2, int i3, int i4, int i5) {
        Z0.a aVar = new Z0.a(3);
        aVar.a(new Z0.b(i2));
        if (i4 == 0) {
            if (i5 != 0) {
                throw new IllegalArgumentException("inconsistent k values");
            }
            aVar.a(e.f1618c);
            aVar.a(new Z0.b(i3));
        } else {
            if (i4 <= i3 || i5 <= i4) {
                throw new IllegalArgumentException("inconsistent k values");
            }
            aVar.a(e.f1619d);
            Z0.a aVar2 = new Z0.a(3);
            aVar2.a(new Z0.b(i3));
            aVar2.a(new Z0.b(i4));
            aVar2.a(new Z0.b(i5));
            aVar.a(new i(aVar2));
        }
        this.f1616h = new i(aVar);
    }

    @Override // Z0.c
    public final Z0.e a() {
        Z0.a aVar = new Z0.a(2);
        aVar.a(this.g);
        aVar.a(this.f1616h);
        return new i(aVar);
    }
}
