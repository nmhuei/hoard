package androidx.lifecycle;

/* JADX INFO: loaded from: classes.dex */
public final class SavedStateHandleController implements p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f1463a;

    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        if (enumC0088l == EnumC0088l.ON_DESTROY) {
            this.f1463a = false;
            rVar.d().f(this);
        }
    }
}
