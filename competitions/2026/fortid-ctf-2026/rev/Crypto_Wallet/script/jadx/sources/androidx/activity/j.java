package androidx.activity;

import android.os.Looper;
import android.os.SystemClock;
import android.view.View;
import android.view.ViewTreeObserver;
import java.util.concurrent.Executor;
import p006e.AbstractActivityC0104h;

/* JADX INFO: loaded from: classes.dex */
public final class j implements Executor, ViewTreeObserver.OnDrawListener, Runnable {
    public Runnable b;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ AbstractActivityC0104h f943d;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final long f941a = SystemClock.uptimeMillis() + 10000;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f942c = false;

    public j(AbstractActivityC0104h abstractActivityC0104h) {
        this.f943d = abstractActivityC0104h;
    }

    @Override // java.util.concurrent.Executor
    public final void execute(Runnable runnable) {
        this.b = runnable;
        View decorView = this.f943d.getWindow().getDecorView();
        if (!this.f942c) {
            decorView.postOnAnimation(new G0.f(5, this));
        } else if (Looper.myLooper() == Looper.getMainLooper()) {
            decorView.invalidate();
        } else {
            decorView.postInvalidate();
        }
    }

    @Override // android.view.ViewTreeObserver.OnDrawListener
    public final void onDraw() {
        boolean z2;
        Runnable runnable = this.b;
        if (runnable == null) {
            if (SystemClock.uptimeMillis() > this.f941a) {
                this.f942c = false;
                this.f943d.getWindow().getDecorView().post(this);
                return;
            }
            return;
        }
        runnable.run();
        this.b = null;
        a0.f fVar = this.f943d.f949i;
        synchronized (fVar.b) {
            z2 = fVar.f887a;
        }
        if (z2) {
            this.f942c = false;
            this.f943d.getWindow().getDecorView().post(this);
        }
    }

    @Override // java.lang.Runnable
    public final void run() {
        this.f943d.getWindow().getDecorView().getViewTreeObserver().removeOnDrawListener(this);
    }
}
