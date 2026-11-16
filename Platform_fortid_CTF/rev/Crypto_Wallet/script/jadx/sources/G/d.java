package G;

/* JADX INFO: loaded from: classes.dex */
public final class d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f170a;
    public c b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f171c;

    public final void a(c cVar) {
        synchronized (this) {
            while (this.f171c) {
                try {
                    try {
                        wait();
                    } catch (InterruptedException unused) {
                    }
                } catch (Throwable th) {
                    throw th;
                }
            }
            if (this.b == cVar) {
                return;
            }
            this.b = cVar;
            if (this.f170a) {
                cVar.q();
            }
        }
    }
}
