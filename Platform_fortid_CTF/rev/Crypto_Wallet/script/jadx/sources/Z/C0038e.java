package Z;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;
import android.view.ViewPropertyAnimator;

/* JADX INFO: renamed from: Z.e, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0038e extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f733a = 1;
    public final /* synthetic */ a0 b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ View f734c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ ViewPropertyAnimator f735d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ C0043j f736e;

    public C0038e(C0043j c0043j, a0 a0Var, ViewPropertyAnimator viewPropertyAnimator, View view) {
        this.f736e = c0043j;
        this.b = a0Var;
        this.f735d = viewPropertyAnimator;
        this.f734c = view;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public void onAnimationCancel(Animator animator) {
        switch (this.f733a) {
            case 1:
                this.f734c.setAlpha(1.0f);
                break;
            default:
                super.onAnimationCancel(animator);
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        switch (this.f733a) {
            case 0:
                this.f735d.setListener(null);
                this.f734c.setAlpha(1.0f);
                C0043j c0043j = this.f736e;
                a0 a0Var = this.b;
                c0043j.c(a0Var);
                c0043j.f784q.remove(a0Var);
                c0043j.i();
                break;
            default:
                this.f735d.setListener(null);
                C0043j c0043j2 = this.f736e;
                a0 a0Var2 = this.b;
                c0043j2.c(a0Var2);
                c0043j2.f782o.remove(a0Var2);
                c0043j2.i();
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator) {
        switch (this.f733a) {
            case 0:
                this.f736e.getClass();
                break;
            default:
                this.f736e.getClass();
                break;
        }
    }

    public C0038e(C0043j c0043j, a0 a0Var, View view, ViewPropertyAnimator viewPropertyAnimator) {
        this.f736e = c0043j;
        this.b = a0Var;
        this.f734c = view;
        this.f735d = viewPropertyAnimator;
    }
}
