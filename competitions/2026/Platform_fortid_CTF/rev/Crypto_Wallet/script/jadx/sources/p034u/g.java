package p034u;

/* JADX INFO: loaded from: classes.dex */
public class g extends f {

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f3224m;

    public g(m mVar) {
        super(mVar);
        if (mVar instanceof j) {
            this.f3218e = 2;
        } else {
            this.f3218e = 3;
        }
    }

    @Override // p034u.f
    public final void d(int i2) {
        if (this.f3221j) {
            return;
        }
        this.f3221j = true;
        this.g = i2;
        for (d dVar : this.f3222k) {
            dVar.a(dVar);
        }
    }
}
