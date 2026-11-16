package androidx.lifecycle;

/* JADX INFO: loaded from: classes.dex */
public final class s {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public EnumC0089m f1476a;
    public p b;

    public final void a(r rVar, EnumC0088l enumC0088l) {
        EnumC0089m enumC0089mA = enumC0088l.a();
        EnumC0089m enumC0089m = this.f1476a;
        T0.c.e(enumC0089m, "state1");
        if (enumC0089mA.compareTo(enumC0089m) < 0) {
            enumC0089m = enumC0089mA;
        }
        this.f1476a = enumC0089m;
        this.b.b(rVar, enumC0088l);
        this.f1476a = enumC0089mA;
    }
}
