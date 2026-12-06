package H;

import android.os.Process;

/* JADX INFO: loaded from: classes.dex */
public final class m extends Thread {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f211a;

    public m(Runnable runnable) {
        super(runnable, "fonts-androidx");
        this.f211a = 10;
    }

    @Override // java.lang.Thread, java.lang.Runnable
    public final void run() {
        Process.setThreadPriority(this.f211a);
        super.run();
    }
}
