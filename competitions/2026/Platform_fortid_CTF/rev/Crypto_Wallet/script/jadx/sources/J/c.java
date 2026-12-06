package J;

/* JADX INFO: loaded from: classes.dex */
public final class c extends b {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Object f395d;

    public c() {
        super(12);
        this.f395d = new Object();
    }

    @Override // J.b
    public final Object a() {
        Object objA;
        synchronized (this.f395d) {
            objA = super.a();
        }
        return objA;
    }

    @Override // J.b
    public final boolean c(Object obj) {
        boolean zC;
        synchronized (this.f395d) {
            zC = super.c(obj);
        }
        return zC;
    }
}
