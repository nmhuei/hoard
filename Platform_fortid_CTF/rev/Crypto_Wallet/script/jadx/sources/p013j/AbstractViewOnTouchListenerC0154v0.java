package p013j;

import android.os.SystemClock;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewConfiguration;
import p011i.C;

/* JADX INFO: renamed from: j.v0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public abstract class AbstractViewOnTouchListenerC0154v0 implements View.OnTouchListener, View.OnAttachStateChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final float f2797a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final int f2798c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final View f2799d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public RunnableC0152u0 f2800e;
    public RunnableC0152u0 f;
    public boolean g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f2801h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final int[] f2802i = new int[2];

    public AbstractViewOnTouchListenerC0154v0(View view) {
        this.f2799d = view;
        view.setLongClickable(true);
        view.addOnAttachStateChangeListener(this);
        this.f2797a = ViewConfiguration.get(view.getContext()).getScaledTouchSlop();
        int tapTimeout = ViewConfiguration.getTapTimeout();
        this.b = tapTimeout;
        this.f2798c = (ViewConfiguration.getLongPressTimeout() + tapTimeout) / 2;
    }

    public final void a() {
        RunnableC0152u0 runnableC0152u0 = this.f;
        View view = this.f2799d;
        if (runnableC0152u0 != null) {
            view.removeCallbacks(runnableC0152u0);
        }
        RunnableC0152u0 runnableC0152u1 = this.f2800e;
        if (runnableC0152u1 != null) {
            view.removeCallbacks(runnableC0152u1);
        }
    }

    public abstract C b();

    public abstract boolean c();

    public boolean d() {
        C cB = b();
        if (cB == null || !cB.b()) {
            return true;
        }
        cB.dismiss();
        return true;
    }

    /* JADX WARN: Code duplicated, block: B:22:0x005c  */
    /* JADX WARN: Code duplicated, block: B:24:0x0062  */
    /* JADX WARN: Code duplicated, block: B:25:0x0065  */
    /* JADX WARN: Code duplicated, block: B:50:0x00cb  */
    @Override // android.view.View.OnTouchListener
    public final boolean onTouch(View view, MotionEvent motionEvent) {
        boolean z2;
        C0148s0 c0148s0E;
        boolean z3 = this.g;
        View view2 = this.f2799d;
        if (z3) {
            C cB = b();
            if (cB != null && cB.b() && (c0148s0E = cB.e()) != null && c0148s0E.isShown()) {
                MotionEvent motionEventObtainNoHistory = MotionEvent.obtainNoHistory(motionEvent);
                int[] iArr = this.f2802i;
                view2.getLocationOnScreen(iArr);
                motionEventObtainNoHistory.offsetLocation(iArr[0], iArr[1]);
                c0148s0E.getLocationOnScreen(iArr);
                motionEventObtainNoHistory.offsetLocation(-iArr[0], -iArr[1]);
                boolean zB = c0148s0E.b(motionEventObtainNoHistory, this.f2801h);
                motionEventObtainNoHistory.recycle();
                int actionMasked = motionEvent.getActionMasked();
                boolean z4 = (actionMasked == 1 || actionMasked == 3) ? false : true;
                if (zB && z4) {
                    z2 = true;
                } else if (d()) {
                    z2 = false;
                } else {
                    z2 = true;
                }
            } else if (d()) {
                z2 = true;
            } else {
                z2 = false;
            }
        } else {
            if (view2.isEnabled()) {
                int actionMasked2 = motionEvent.getActionMasked();
                if (actionMasked2 == 0) {
                    this.f2801h = motionEvent.getPointerId(0);
                    if (this.f2800e == null) {
                        this.f2800e = new RunnableC0152u0(this, 0);
                    }
                    view2.postDelayed(this.f2800e, this.b);
                    if (this.f == null) {
                        this.f = new RunnableC0152u0(this, 1);
                    }
                    view2.postDelayed(this.f, this.f2798c);
                } else if (actionMasked2 == 1) {
                    a();
                } else if (actionMasked2 == 2) {
                    int iFindPointerIndex = motionEvent.findPointerIndex(this.f2801h);
                    if (iFindPointerIndex >= 0) {
                        float x2 = motionEvent.getX(iFindPointerIndex);
                        float y2 = motionEvent.getY(iFindPointerIndex);
                        float f = this.f2797a;
                        float f2 = -f;
                        if (x2 < f2 || y2 < f2 || x2 >= (view2.getRight() - view2.getLeft()) + f || y2 >= (view2.getBottom() - view2.getTop()) + f) {
                            a();
                            view2.getParent().requestDisallowInterceptTouchEvent(true);
                            if (c()) {
                                z2 = true;
                            }
                        }
                    }
                } else if (actionMasked2 == 3) {
                    a();
                }
                z2 = false;
            } else {
                z2 = false;
            }
            if (z2) {
                long jUptimeMillis = SystemClock.uptimeMillis();
                MotionEvent motionEventObtain = MotionEvent.obtain(jUptimeMillis, jUptimeMillis, 3, 0.0f, 0.0f, 0);
                view2.onTouchEvent(motionEventObtain);
                motionEventObtain.recycle();
            }
        }
        this.g = z2;
        return z2 || z3;
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewAttachedToWindow(View view) {
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewDetachedFromWindow(View view) {
        this.g = false;
        this.f2801h = -1;
        RunnableC0152u0 runnableC0152u0 = this.f2800e;
        if (runnableC0152u0 != null) {
            this.f2799d.removeCallbacks(runnableC0152u0);
        }
    }
}
