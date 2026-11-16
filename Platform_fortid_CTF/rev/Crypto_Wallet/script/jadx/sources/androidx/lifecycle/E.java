package androidx.lifecycle;

import android.app.Activity;
import android.app.Application;
import android.app.Fragment;
import android.os.Build;
import android.os.Bundle;

/* JADX INFO: loaded from: classes.dex */
public class E extends Fragment {
    public static final /* synthetic */ int b = 0;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public C.g f1451a;

    public static final class a implements Application.ActivityLifecycleCallbacks {
        public static final D Companion = new D();

        public static final void registerIn(Activity activity) {
            Companion.getClass();
            T0.c.e(activity, "activity");
            activity.registerActivityLifecycleCallbacks(new a());
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityCreated(Activity activity, Bundle bundle) {
            T0.c.e(activity, "activity");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityDestroyed(Activity activity) {
            T0.c.e(activity, "activity");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPaused(Activity activity) {
            T0.c.e(activity, "activity");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPostCreated(Activity activity, Bundle bundle) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_CREATE);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPostResumed(Activity activity) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_RESUME);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPostStarted(Activity activity) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_START);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPreDestroyed(Activity activity) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_DESTROY);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPrePaused(Activity activity) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_PAUSE);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPreStopped(Activity activity) {
            T0.c.e(activity, "activity");
            int i2 = E.b;
            C.a(activity, EnumC0088l.ON_STOP);
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityResumed(Activity activity) {
            T0.c.e(activity, "activity");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivitySaveInstanceState(Activity activity, Bundle bundle) {
            T0.c.e(activity, "activity");
            T0.c.e(bundle, "bundle");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityStarted(Activity activity) {
            T0.c.e(activity, "activity");
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityStopped(Activity activity) {
            T0.c.e(activity, "activity");
        }
    }

    public final void a(EnumC0088l enumC0088l) {
        if (Build.VERSION.SDK_INT < 29) {
            Activity activity = getActivity();
            T0.c.d(activity, "activity");
            C.a(activity, enumC0088l);
        }
    }

    @Override // android.app.Fragment
    public final void onActivityCreated(Bundle bundle) {
        super.onActivityCreated(bundle);
        a(EnumC0088l.ON_CREATE);
    }

    @Override // android.app.Fragment
    public final void onDestroy() {
        super.onDestroy();
        a(EnumC0088l.ON_DESTROY);
        this.f1451a = null;
    }

    @Override // android.app.Fragment
    public final void onPause() {
        super.onPause();
        a(EnumC0088l.ON_PAUSE);
    }

    @Override // android.app.Fragment
    public final void onResume() {
        super.onResume();
        C.g gVar = this.f1451a;
        if (gVar != null) {
            ((B) gVar.b).a();
        }
        a(EnumC0088l.ON_RESUME);
    }

    @Override // android.app.Fragment
    public final void onStart() {
        super.onStart();
        C.g gVar = this.f1451a;
        if (gVar != null) {
            B b2 = (B) gVar.b;
            int i2 = b2.f1444a + 1;
            b2.f1444a = i2;
            if (i2 == 1 && b2.f1446d) {
                b2.f.d(EnumC0088l.ON_START);
                b2.f1446d = false;
            }
        }
        a(EnumC0088l.ON_START);
    }

    @Override // android.app.Fragment
    public final void onStop() {
        super.onStop();
        a(EnumC0088l.ON_STOP);
    }
}
