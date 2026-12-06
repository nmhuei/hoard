package p005d0;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;
import android.widget.FrameLayout;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class F extends AnimatorListenerAdapter implements k {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final FrameLayout f2007a;
    public final View b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final View f2008c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f2009d = true;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ h f2010e;

    public F(h hVar, FrameLayout frameLayout, View view, View view2) {
        this.f2010e = hVar;
        this.f2007a = frameLayout;
        this.b = view;
        this.f2008c = view2;
    }

    @Override // p005d0.k
    public final void a() {
    }

    @Override // p005d0.k
    public final void b(m mVar) {
    }

    @Override // p005d0.k
    public final void c(m mVar) {
        mVar.x(this);
    }

    @Override // p005d0.k
    public final void d() {
    }

    @Override // p005d0.k
    public final void e(m mVar) {
        if (this.f2009d) {
            g();
        }
    }

    public final void g() {
        this.f2008c.setTag(R.id.save_overlay_view, null);
        this.f2007a.getOverlay().remove(this.b);
        this.f2009d = false;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        g();
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorPauseListener
    public final void onAnimationPause(Animator animator) {
        this.f2007a.getOverlay().remove(this.b);
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorPauseListener
    public final void onAnimationResume(Animator animator) {
        View view = this.b;
        if (view.getParent() == null) {
            this.f2007a.getOverlay().add(view);
        } else {
            this.f2010e.c();
        }
    }

    @Override // android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator, boolean z2) {
        if (z2) {
            View view = this.f2008c;
            View view2 = this.b;
            view.setTag(R.id.save_overlay_view, view2);
            this.f2007a.getOverlay().add(view2);
            this.f2009d = true;
        }
    }

    @Override // android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator, boolean z2) {
        if (z2) {
            return;
        }
        g();
    }
}
