package p013j;

import android.os.SystemClock;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewParent;

/* JADX INFO: renamed from: j.u0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0152u0 implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f2795a;
    public final /* synthetic */ AbstractViewOnTouchListenerC0154v0 b;

    public /* synthetic */ RunnableC0152u0(AbstractViewOnTouchListenerC0154v0 abstractViewOnTouchListenerC0154v0, int i2) {
        this.f2795a = i2;
        this.b = abstractViewOnTouchListenerC0154v0;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f2795a) {
            case 0:
                ViewParent parent = this.b.f2799d.getParent();
                if (parent != null) {
                    parent.requestDisallowInterceptTouchEvent(true);
                }
                break;
            default:
                AbstractViewOnTouchListenerC0154v0 abstractViewOnTouchListenerC0154v0 = this.b;
                abstractViewOnTouchListenerC0154v0.a();
                View view = abstractViewOnTouchListenerC0154v0.f2799d;
                if (view.isEnabled() && !view.isLongClickable() && abstractViewOnTouchListenerC0154v0.c()) {
                    view.getParent().requestDisallowInterceptTouchEvent(true);
                    long jUptimeMillis = SystemClock.uptimeMillis();
                    MotionEvent motionEventObtain = MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 3, 0.0f, 0.0f, 0);
                    view.onTouchEvent(motionEventObtain);
                    motionEventObtain.recycle();
                    abstractViewOnTouchListenerC0154v0.g = true;
                    break;
                }
                break;
        }
    }
}
