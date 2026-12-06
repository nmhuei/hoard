package androidx.lifecycle;

/* JADX INFO: loaded from: classes.dex */
public final class DefaultLifecycleObserverAdapter implements p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final InterfaceC0080d f1450a;
    public final p b;

    public DefaultLifecycleObserverAdapter(InterfaceC0080d interfaceC0080d, p pVar) {
        this.f1450a = interfaceC0080d;
        this.b = pVar;
    }

    @Override // androidx.lifecycle.p
    public final void b(r rVar, EnumC0088l enumC0088l) {
        int i2 = AbstractC0081e.f1468a[enumC0088l.ordinal()];
        InterfaceC0080d interfaceC0080d = this.f1450a;
        if (i2 == 3) {
            interfaceC0080d.a();
        } else if (i2 == 7) {
            throw new IllegalArgumentException("ON_ANY must not been send by anybody");
        }
        p pVar = this.b;
        if (pVar != null) {
            pVar.b(rVar, enumC0088l);
        }
    }
}
