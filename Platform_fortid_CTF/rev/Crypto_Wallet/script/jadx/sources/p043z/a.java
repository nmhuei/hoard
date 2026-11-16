package p043z;

import android.app.Activity;
import android.app.Application;
import android.os.Bundle;
import android.util.Log;

/* JADX INFO: loaded from: classes.dex */
public final class a implements Application.ActivityLifecycleCallbacks {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public Object f3492a;
    public Activity b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f3493c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f3494d = false;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f3495e = false;
    public boolean f = false;

    public a(Activity activity) {
        this.b = activity;
        this.f3493c = activity.hashCode();
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityCreated(Activity activity, Bundle bundle) {
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityDestroyed(Activity activity) {
        if (this.b == activity) {
            this.b = null;
            this.f3495e = true;
        }
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityPaused(Activity activity) {
        if (!this.f3495e || this.f || this.f3494d) {
            return;
        }
        Object obj = this.f3492a;
        try {
            Object obj2 = b.f3497c.get(activity);
            if (obj2 == obj && activity.hashCode() == this.f3493c) {
                b.g.postAtFrontOfQueue(new H.a(b.b.get(activity), 4, obj2));
                this.f = true;
                this.f3492a = null;
            }
        } catch (Throwable th) {
            Log.e("ActivityRecreator", "Exception while fetching field values", th);
        }
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityResumed(Activity activity) {
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivitySaveInstanceState(Activity activity, Bundle bundle) {
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityStarted(Activity activity) {
        if (this.b == activity) {
            this.f3494d = true;
        }
    }

    @Override // android.app.Application.ActivityLifecycleCallbacks
    public final void onActivityStopped(Activity activity) {
    }
}
