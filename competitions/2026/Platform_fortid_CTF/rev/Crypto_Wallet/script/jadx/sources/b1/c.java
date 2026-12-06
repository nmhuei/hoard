package b1;

/* JADX INFO: loaded from: classes.dex */
public abstract class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public f1.e f1615a;
    public b b;

    public abstract f1.e a();

    public abstract b b();

    public final synchronized f1.e c() {
        try {
            if (this.f1615a == null) {
                this.f1615a = a();
            }
        } catch (Throwable th) {
            throw th;
        }
        return this.f1615a;
    }
}
