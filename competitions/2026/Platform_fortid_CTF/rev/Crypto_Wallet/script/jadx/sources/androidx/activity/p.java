package androidx.activity;

import android.window.OnBackInvokedCallback;
import android.window.OnBackInvokedDispatcher;

/* JADX INFO: loaded from: classes.dex */
public final class p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final p f963a = new p();

    public final OnBackInvokedCallback a(S0.a aVar) {
        T0.c.e(aVar, "onBackInvoked");
        return new o(0, aVar);
    }

    public final void b(Object obj, int i2, Object obj2) {
        T0.c.e(obj, "dispatcher");
        T0.c.e(obj2, "callback");
        ((OnBackInvokedDispatcher) obj).registerOnBackInvokedCallback(i2, (OnBackInvokedCallback) obj2);
    }

    public final void c(Object obj, Object obj2) {
        T0.c.e(obj, "dispatcher");
        T0.c.e(obj2, "callback");
        ((OnBackInvokedDispatcher) obj).unregisterOnBackInvokedCallback((OnBackInvokedCallback) obj2);
    }
}
