package T;

import android.util.Log;
import androidx.fragment.app.AbstractComponentCallbacksC0075q;

/* JADX INFO: loaded from: classes.dex */
public abstract class d {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public static final c f599a = c.f598a;

    public static c a(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        while (abstractComponentCallbacksC0075q != null) {
            if (abstractComponentCallbacksC0075q.m()) {
                abstractComponentCallbacksC0075q.j();
            }
            abstractComponentCallbacksC0075q = abstractComponentCallbacksC0075q.f1420u;
        }
        return f599a;
    }

    public static void b(a aVar) {
        if (Log.isLoggable("FragmentManager", 3)) {
            Log.d("FragmentManager", "StrictMode violation in ".concat(aVar.g.getClass().getName()), aVar);
        }
    }

    public static final void c(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q, String str) {
        T0.c.e(abstractComponentCallbacksC0075q, "fragment");
        T0.c.e(str, "previousFragmentId");
        b(new a(abstractComponentCallbacksC0075q, "Attempting to reuse fragment " + abstractComponentCallbacksC0075q + " with previous ID " + str));
        a(abstractComponentCallbacksC0075q).getClass();
    }
}
