package Z;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;
import android.view.ViewPropertyAnimator;

/* JADX INFO: renamed from: Z.g, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0040g extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f746a;
    public final /* synthetic */ C0041h b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ ViewPropertyAnimator f747c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ View f748d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ C0043j f749e;

    public /* synthetic */ C0040g(C0043j c0043j, C0041h c0041h, ViewPropertyAnimator viewPropertyAnimator, View view, int i2) {
        this.f746a = i2;
        this.f749e = c0043j;
        this.b = c0041h;
        this.f747c = viewPropertyAnimator;
        this.f748d = view;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        switch (this.f746a) {
            case 0:
                this.f747c.setListener(null);
                View view = this.f748d;
                view.setAlpha(1.0f);
                view.setTranslationX(0.0f);
                view.setTranslationY(0.0f);
                C0041h c0041h = this.b;
                a0 a0Var = c0041h.f753a;
                C0043j c0043j = this.f749e;
                c0043j.c(a0Var);
                c0043j.f785r.remove(c0041h.f753a);
                c0043j.i();
                break;
            default:
                this.f747c.setListener(null);
                View view2 = this.f748d;
                view2.setAlpha(1.0f);
                view2.setTranslationX(0.0f);
                view2.setTranslationY(0.0f);
                C0041h c0041h2 = this.b;
                a0 a0Var2 = c0041h2.b;
                C0043j c0043j2 = this.f749e;
                c0043j2.c(a0Var2);
                c0043j2.f785r.remove(c0041h2.b);
                c0043j2.i();
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator) {
        switch (this.f746a) {
            case 0:
                a0 a0Var = this.b.f753a;
                this.f749e.getClass();
                break;
            default:
                a0 a0Var2 = this.b.b;
                this.f749e.getClass();
                break;
        }
    }
}
