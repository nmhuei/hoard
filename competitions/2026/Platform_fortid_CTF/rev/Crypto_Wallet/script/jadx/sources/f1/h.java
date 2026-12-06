package f1;

/* JADX INFO: loaded from: classes.dex */
public final class h implements n {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ boolean f2345a;
    public final /* synthetic */ boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ k f2346c;

    public h(k kVar, boolean z2, boolean z3) {
        this.f2346c = kVar;
        this.f2345a = z2;
        this.b = z3;
    }

    @Override // f1.n
    public final o a(o oVar) {
        r rVar = oVar instanceof r ? (r) oVar : null;
        if (rVar == null) {
            rVar = new r();
            rVar.f2360a = false;
            rVar.b = false;
            rVar.f2361c = false;
        }
        if (rVar.f2360a) {
            return rVar;
        }
        boolean z2 = rVar.b;
        k kVar = this.f2346c;
        if (!z2) {
            if (!this.f2345a && !kVar.n()) {
                rVar.f2360a = true;
                return rVar;
            }
            rVar.b = true;
        }
        if (this.b && !rVar.f2361c) {
            if (!kVar.o()) {
                rVar.f2360a = true;
                return rVar;
            }
            rVar.f2361c = true;
        }
        return rVar;
    }
}
