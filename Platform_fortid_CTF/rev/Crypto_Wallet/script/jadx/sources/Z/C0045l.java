package Z;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;

/* JADX INFO: renamed from: Z.l, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0045l extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public boolean f794a = false;
    public final /* synthetic */ C0046m b;

    public C0045l(C0046m c0046m) {
        this.b = c0046m;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationCancel(Animator animator) {
        this.f794a = true;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        if (this.f794a) {
            this.f794a = false;
            return;
        }
        C0046m c0046m = this.b;
        if (((Float) c0046m.f821z.getAnimatedValue()).floatValue() == 0.0f) {
            c0046m.f797A = 0;
            c0046m.f(0);
        } else {
            c0046m.f797A = 2;
            c0046m.f814s.invalidate();
        }
    }
}
