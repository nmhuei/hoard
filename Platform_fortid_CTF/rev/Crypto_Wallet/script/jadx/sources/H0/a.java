package H0;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.animation.TimeInterpolator;
import android.view.ViewPropertyAnimator;
import com.google.android.material.snackbar.SnackbarContentLayout;

/* JADX INFO: loaded from: classes.dex */
public final class a extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f216a;
    public final /* synthetic */ j b;

    public /* synthetic */ a(j jVar, int i2) {
        this.f216a = i2;
        this.b = jVar;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        switch (this.f216a) {
            case 0:
                this.b.b();
                break;
            case 1:
                this.b.c();
                break;
            case 2:
                this.b.b();
                break;
            default:
                this.b.c();
                break;
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public void onAnimationStart(Animator animator) {
        switch (this.f216a) {
            case 1:
                j jVar = this.b;
                SnackbarContentLayout snackbarContentLayout = jVar.f244j;
                int i2 = jVar.f239c;
                int i3 = jVar.f238a;
                int i4 = i2 - i3;
                snackbarContentLayout.f1865a.setAlpha(0.0f);
                long j2 = i3;
                ViewPropertyAnimator duration = snackbarContentLayout.f1865a.animate().alpha(1.0f).setDuration(j2);
                TimeInterpolator timeInterpolator = snackbarContentLayout.f1866c;
                long j3 = i4;
                duration.setInterpolator(timeInterpolator).setStartDelay(j3).start();
                if (snackbarContentLayout.b.getVisibility() == 0) {
                    snackbarContentLayout.b.setAlpha(0.0f);
                    snackbarContentLayout.b.animate().alpha(1.0f).setDuration(j2).setInterpolator(timeInterpolator).setStartDelay(j3).start();
                }
                break;
            case 2:
                j jVar2 = this.b;
                SnackbarContentLayout snackbarContentLayout2 = jVar2.f244j;
                snackbarContentLayout2.f1865a.setAlpha(1.0f);
                ViewPropertyAnimator viewPropertyAnimatorAlpha = snackbarContentLayout2.f1865a.animate().alpha(0.0f);
                long j4 = jVar2.b;
                ViewPropertyAnimator duration2 = viewPropertyAnimatorAlpha.setDuration(j4);
                TimeInterpolator timeInterpolator2 = snackbarContentLayout2.f1866c;
                long j5 = 0;
                duration2.setInterpolator(timeInterpolator2).setStartDelay(j5).start();
                if (snackbarContentLayout2.b.getVisibility() == 0) {
                    snackbarContentLayout2.b.setAlpha(1.0f);
                    snackbarContentLayout2.b.animate().alpha(0.0f).setDuration(j4).setInterpolator(timeInterpolator2).setStartDelay(j5).start();
                }
                break;
            default:
                super.onAnimationStart(animator);
                break;
        }
    }

    public /* synthetic */ a(j jVar, int i2, int i3) {
        this.f216a = i3;
        this.b = jVar;
    }
}
