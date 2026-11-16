package androidx.activity;

import android.window.BackEvent;
import android.window.OnBackAnimationCallback;

/* JADX INFO: loaded from: classes.dex */
public final class q implements OnBackAnimationCallback {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ S0.l f964a;
    public final /* synthetic */ S0.l b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ S0.a f965c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ S0.a f966d;

    public q(S0.l lVar, S0.l lVar2, S0.a aVar, S0.a aVar2) {
        this.f964a = lVar;
        this.b = lVar2;
        this.f965c = aVar;
        this.f966d = aVar2;
    }

    public final void onBackCancelled() {
        this.f966d.a();
    }

    public final void onBackInvoked() {
        this.f965c.a();
    }

    public final void onBackProgressed(BackEvent backEvent) {
        T0.c.e(backEvent, "backEvent");
        this.b.b(new b(backEvent));
    }

    public final void onBackStarted(BackEvent backEvent) {
        T0.c.e(backEvent, "backEvent");
        this.f964a.b(new b(backEvent));
    }
}
