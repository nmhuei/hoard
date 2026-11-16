package androidx.activity;

import android.window.OnBackInvokedCallback;

/* JADX INFO: loaded from: classes.dex */
public final class r {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final r f967a = new r();

    public final OnBackInvokedCallback a(S0.l lVar, S0.l lVar2, S0.a aVar, S0.a aVar2) {
        T0.c.e(lVar, "onBackStarted");
        T0.c.e(lVar2, "onBackProgressed");
        T0.c.e(aVar, "onBackInvoked");
        T0.c.e(aVar2, "onBackCancelled");
        return new q(lVar, lVar2, aVar, aVar2);
    }
}
