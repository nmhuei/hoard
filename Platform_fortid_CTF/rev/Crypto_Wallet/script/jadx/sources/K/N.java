package K;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.view.View;

/* JADX INFO: loaded from: classes.dex */
public final class N extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f410a = 0;
    public final /* synthetic */ Object b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ Object f411c;

    public N(V v2, View view) {
        this.b = v2;
        this.f411c = view;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        switch (this.f410a) {
            case 0:
                ((V) this.b).f421a.d(1.0f);
                P.e((View) this.f411c);
                break;
            default:
                ((p023o.f) this.b).remove(animator);
                ((p005d0.m) this.f411c).f2056n.remove(animator);
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public void onAnimationStart(Animator animator) {
        switch (this.f410a) {
            case 1:
                ((p005d0.m) this.f411c).f2056n.add(animator);
                break;
            default:
                super.onAnimationStart(animator);
                break;
        }
    }

    public N(p005d0.m mVar, p023o.f fVar) {
        this.f411c = mVar;
        this.b = fVar;
    }
}
