package p006e;

import java.util.ArrayDeque;
import java.util.concurrent.Executor;

/* JADX INFO: loaded from: classes.dex */
public final class l implements Executor {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object f2158a = new Object();
    public final ArrayDeque b = new ArrayDeque();

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final m f2159c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Runnable f2160d;

    public l(m mVar) {
        this.f2159c = mVar;
    }

    public final void a() {
        synchronized (this.f2158a) {
            try {
                Runnable runnable = (Runnable) this.b.poll();
                this.f2160d = runnable;
                if (runnable != null) {
                    this.f2159c.execute(runnable);
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }

    @Override // java.util.concurrent.Executor
    public final void execute(Runnable runnable) {
        synchronized (this.f2158a) {
            try {
                this.b.add(new B.l(this, 2, runnable));
                if (this.f2160d == null) {
                    a();
                }
            } catch (Throwable th) {
                throw th;
            }
        }
    }
}
