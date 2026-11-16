package H;

import android.app.Application;
import android.graphics.Typeface;
import android.util.Log;
import java.lang.reflect.Method;

/* JADX INFO: loaded from: classes.dex */
public final class a implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f186a;
    public final /* synthetic */ Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Object f187c;

    public /* synthetic */ a(Object obj, int i2, Object obj2) {
        this.f186a = i2;
        this.b = obj;
        this.f187c = obj2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f186a) {
            case 0:
                B.b bVar = (B.b) ((C.g) this.b).b;
                if (bVar != null) {
                    bVar.h((Typeface) this.f187c);
                    return;
                }
                return;
            case 1:
                ((h) this.b).a(this.f187c);
                return;
            case 2:
                ((p043z.a) this.b).f3492a = this.f187c;
                return;
            case 3:
                ((Application) this.b).unregisterActivityLifecycleCallbacks((p043z.a) this.f187c);
                return;
            default:
                try {
                    Method method = p043z.b.f3498d;
                    Object obj = this.f187c;
                    Object obj2 = this.b;
                    if (method != null) {
                        method.invoke(obj2, obj, Boolean.FALSE, "AppCompat recreation");
                    } else {
                        p043z.b.f3499e.invoke(obj2, obj, Boolean.FALSE);
                    }
                    return;
                } catch (RuntimeException e2) {
                    if (e2.getClass() == RuntimeException.class && e2.getMessage() != null && e2.getMessage().startsWith("Unable to stop")) {
                        throw e2;
                    }
                    return;
                } catch (Throwable th) {
                    Log.e("ActivityRecreator", "Exception while invoking performStopActivity", th);
                    return;
                }
        }
    }
}
