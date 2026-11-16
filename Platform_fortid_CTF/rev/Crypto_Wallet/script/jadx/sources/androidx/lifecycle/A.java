package androidx.lifecycle;

import android.app.Activity;
import android.app.Fragment;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;

/* JADX INFO: loaded from: classes.dex */
public final class A extends AbstractC0082f {
    final /* synthetic */ B this$0;

    public static final class a extends AbstractC0082f {
        final /* synthetic */ B this$0;

        public a(B b) {
            this.this$0 = b;
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPostResumed(Activity activity) {
            T0.c.e(activity, "activity");
            this.this$0.a();
        }

        @Override // android.app.Application.ActivityLifecycleCallbacks
        public void onActivityPostStarted(Activity activity) {
            T0.c.e(activity, "activity");
            B b = this.this$0;
            int i2 = b.f1444a + 1;
            b.f1444a = i2;
            if (i2 == 1 && b.f1446d) {
                b.f.d(EnumC0088l.ON_START);
                b.f1446d = false;
            }
        }
    }

    public A(B b) {
        this.this$0 = b;
    }

    @Override // androidx.lifecycle.AbstractC0082f, android.app.Application.ActivityLifecycleCallbacks
    public void onActivityCreated(Activity activity, Bundle bundle) {
        T0.c.e(activity, "activity");
        if (Build.VERSION.SDK_INT < 29) {
            int i2 = E.b;
            Fragment fragmentFindFragmentByTag = activity.getFragmentManager().findFragmentByTag("androidx.lifecycle.LifecycleDispatcher.report_fragment_tag");
            T0.c.c(fragmentFindFragmentByTag, "null cannot be cast to non-null type androidx.lifecycle.ReportFragment");
            ((E) fragmentFindFragmentByTag).f1451a = this.this$0.f1448h;
        }
    }

    @Override // androidx.lifecycle.AbstractC0082f, android.app.Application.ActivityLifecycleCallbacks
    public void onActivityPaused(Activity activity) {
        T0.c.e(activity, "activity");
        B b = this.this$0;
        int i2 = b.b - 1;
        b.b = i2;
        if (i2 == 0) {
            Handler handler = b.f1447e;
            T0.c.b(handler);
            handler.postDelayed(b.g, 700L);
        }
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public void onActivityPreCreated(Activity activity, Bundle bundle) {
        T0.c.e(activity, "activity");
        z.a(activity, new a(this.this$0));
    }

    @Override // androidx.lifecycle.AbstractC0082f, android.app.Application.ActivityLifecycleCallbacks
    public void onActivityStopped(Activity activity) {
        T0.c.e(activity, "activity");
        B b = this.this$0;
        int i2 = b.f1444a - 1;
        b.f1444a = i2;
        if (i2 == 0 && b.f1445c) {
            b.f.d(EnumC0088l.ON_STOP);
            b.f1446d = true;
        }
    }
}
