package Z;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;
import android.view.ViewPropertyAnimator;

/* JADX INFO: renamed from: Z.f, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0039f extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ a0 f741a;
    public final /* synthetic */ int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ View f742c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ int f743d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ ViewPropertyAnimator f744e;
    public final /* synthetic */ C0043j f;

    public C0039f(C0043j c0043j, a0 a0Var, int i2, View view, int i3, ViewPropertyAnimator viewPropertyAnimator) {
        this.f = c0043j;
        this.f741a = a0Var;
        this.b = i2;
        this.f742c = view;
        this.f743d = i3;
        this.f744e = viewPropertyAnimator;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationCancel(Animator animator) {
        int i2 = this.b;
        View view = this.f742c;
        if (i2 != 0) {
            view.setTranslationX(0.0f);
        }
        if (this.f743d != 0) {
            view.setTranslationY(0.0f);
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        this.f744e.setListener(null);
        C0043j c0043j = this.f;
        a0 a0Var = this.f741a;
        c0043j.c(a0Var);
        c0043j.f783p.remove(a0Var);
        c0043j.i();
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator) {
        this.f.getClass();
    }
}
