package p013j;

import android.view.MotionEvent;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class E0 implements View.OnTouchListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ F0 f2596a;

    public E0(F0 f2) {
        this.f2596a = f2;
    }

    @Override // android.view.View.OnTouchListener
    public final boolean onTouch(View view, MotionEvent motionEvent) {
        B b;
        int action = motionEvent.getAction();
        int x2 = (int) motionEvent.getX();
        int y2 = (int) motionEvent.getY();
        F0 f2 = this.f2596a;
        if (action == 0 && (b = f2.f2621z) != null && b.isShowing() && x2 >= 0 && x2 < f2.f2621z.getWidth() && y2 >= 0 && y2 < f2.f2621z.getHeight()) {
            f2.f2617v.postDelayed(f2.f2613r, 250L);
            return false;
        }
        if (action != 1) {
            return false;
        }
        f2.f2617v.removeCallbacks(f2.f2613r);
        return false;
    }
}
