package p005d0;

/* JADX INFO: loaded from: classes.dex */
public final class r extends n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2069a = 1;
    public m b;

    public /* synthetic */ r() {
    }

    @Override // p005d0.n, p005d0.k
    public void b(m mVar) {
        switch (this.f2069a) {
            case 1:
                C0090a c0090a = (C0090a) this.b;
                if (!c0090a.f2018D) {
                    c0090a.G();
                    c0090a.f2018D = true;
                }
                break;
        }
    }

    @Override // p005d0.k
    public final void c(m mVar) {
        switch (this.f2069a) {
            case 0:
                this.b.z();
                mVar.x(this);
                break;
            default:
                C0090a c0090a = (C0090a) this.b;
                int i2 = c0090a.f2017C - 1;
                c0090a.f2017C = i2;
                if (i2 == 0) {
                    c0090a.f2018D = false;
                    c0090a.m();
                }
                mVar.x(this);
                break;
        }
    }

    public r(m mVar) {
        this.b = mVar;
    }
}
