package androidx.emoji2.text;

import java.util.concurrent.ThreadPoolExecutor;

/* JADX INFO: loaded from: classes.dex */
public final class k extends P.e {
    public final /* synthetic */ P.e g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final /* synthetic */ ThreadPoolExecutor f1207h;

    public k(P.e eVar, ThreadPoolExecutor threadPoolExecutor) {
        this.g = eVar;
        this.f1207h = threadPoolExecutor;
    }

    @Override // P.e
    public final void F(Throwable th) {
        ThreadPoolExecutor threadPoolExecutor = this.f1207h;
        try {
            this.g.F(th);
        } finally {
            threadPoolExecutor.shutdown();
        }
    }

    @Override // P.e
    public final void I(H0.n nVar) {
        ThreadPoolExecutor threadPoolExecutor = this.f1207h;
        try {
            this.g.I(nVar);
        } finally {
            threadPoolExecutor.shutdown();
        }
    }
}
