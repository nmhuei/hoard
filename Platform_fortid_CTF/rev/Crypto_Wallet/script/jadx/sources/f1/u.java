package f1;

/* JADX INFO: loaded from: classes.dex */
public final class u implements n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2367a;

    public u(int i2) {
        this.f2367a = i2;
    }

    @Override // f1.n
    public final o a(o oVar) {
        t tVar = oVar instanceof t ? (t) oVar : null;
        if (tVar != null && tVar.b == this.f2367a) {
            tVar.f2363a = 0;
            return tVar;
        }
        t tVar2 = new t();
        tVar2.f2363a = 0;
        tVar2.b = this.f2367a;
        if (tVar != null) {
            tVar2.f2364c = tVar.f2364c;
            tVar2.f2365d = tVar.f2365d;
            tVar2.f2366e = tVar.f2366e;
            tVar2.f = tVar.f;
        }
        return tVar2;
    }
}
