package p005d0;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;
import com.fortid.cryptowallet.R;

/* JADX INFO: renamed from: d0.g, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0096g extends AnimatorListenerAdapter implements k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final View f2031a;
    public boolean b = false;

    public C0096g(View view) {
        this.f2031a = view;
    }

    @Override // p005d0.k
    public final void a() {
        View view = this.f2031a;
        view.setTag(R.id.transition_pause_alpha, Float.valueOf(view.getVisibility() == 0 ? w.f2073a.w(view) : 0.0f));
    }

    @Override // p005d0.k
    public final void b(m mVar) {
    }

    @Override // p005d0.k
    public final void c(m mVar) {
    }

    @Override // p005d0.k
    public final void d() {
        this.f2031a.setTag(R.id.transition_pause_alpha, null);
    }

    @Override // p005d0.k
    public final void e(m mVar) {
    }

    @Override // p005d0.k
    public final void f(m mVar) {
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationCancel(Animator animator) {
        w.f2073a.U(this.f2031a, 1.0f);
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        onAnimationEnd(animator, false);
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator) {
        View view = this.f2031a;
        if (view.hasOverlappingRendering() && view.getLayerType() == 0) {
            this.b = true;
            view.setLayerType(2, null);
        }
    }

    @Override // android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator, boolean z2) {
        boolean z3 = this.b;
        View view = this.f2031a;
        if (z3) {
            view.setLayerType(0, null);
        }
        if (z2) {
            return;
        }
        C c2 = w.f2073a;
        c2.U(view, 1.0f);
        c2.getClass();
    }
}
