package androidx.activity;

import android.view.inputmethod.InputMethodManager;
import androidx.lifecycle.EnumC0088l;

/* JADX INFO: loaded from: classes.dex */
final class ImmLeaksCleaner implements androidx.lifecycle.p {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static int f926a;

    @Override // androidx.lifecycle.p
    public final void b(androidx.lifecycle.r rVar, EnumC0088l enumC0088l) {
        if (enumC0088l != EnumC0088l.ON_DESTROY) {
            return;
        }
        if (f926a == 0) {
            try {
                f926a = 2;
                InputMethodManager.class.getDeclaredField("mServedView").setAccessible(true);
                InputMethodManager.class.getDeclaredField("mNextServedView").setAccessible(true);
                InputMethodManager.class.getDeclaredField("mH").setAccessible(true);
                f926a = 1;
            } catch (NoSuchFieldException unused) {
            }
        }
        if (f926a == 1) {
            throw null;
        }
    }
}
