package androidx.lifecycle;

import android.app.Activity;
import android.app.FragmentManager;
import android.os.Build;

/* JADX INFO: loaded from: classes.dex */
public abstract class C {
    /* JADX WARN: Multi-variable type inference failed */
    public static void a(Activity activity, EnumC0088l enumC0088l) {
        t tVarD;
        T0.c.e(activity, "activity");
        T0.c.e(enumC0088l, "event");
        if (!(activity instanceof r) || (tVarD = ((r) activity).d()) == null) {
            return;
        }
        tVarD.d(enumC0088l);
    }

    public static void b(Activity activity) {
        T0.c.e(activity, "activity");
        if (Build.VERSION.SDK_INT >= 29) {
            E.a.Companion.getClass();
            activity.registerActivityLifecycleCallbacks(new E.a());
        }
        FragmentManager fragmentManager = activity.getFragmentManager();
        if (fragmentManager.findFragmentByTag("androidx.lifecycle.LifecycleDispatcher.report_fragment_tag") == null) {
            fragmentManager.beginTransaction().add(new E(), "androidx.lifecycle.LifecycleDispatcher.report_fragment_tag").commit();
            fragmentManager.executePendingTransactions();
        }
    }
}
