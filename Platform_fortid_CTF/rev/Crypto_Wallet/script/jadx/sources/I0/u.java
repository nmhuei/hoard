package I0;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.widget.TextView;
import p013j.C0117c0;

/* JADX INFO: loaded from: classes.dex */
public final class u extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f354a;
    public final /* synthetic */ TextView b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ int f355c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ TextView f356d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ w f357e;

    public u(w wVar, int i2, TextView textView, int i3, TextView textView2) {
        this.f357e = wVar;
        this.f354a = i2;
        this.b = textView;
        this.f355c = i3;
        this.f356d = textView2;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        C0117c0 c0117c0;
        int i2 = this.f354a;
        w wVar = this.f357e;
        wVar.f371n = i2;
        wVar.f369l = null;
        TextView textView = this.b;
        if (textView != null) {
            textView.setVisibility(4);
            if (this.f355c == 1 && (c0117c0 = wVar.f375r) != null) {
                c0117c0.setText((CharSequence) null);
            }
        }
        TextView textView2 = this.f356d;
        if (textView2 != null) {
            textView2.setTranslationY(0.0f);
            textView2.setAlpha(1.0f);
        }
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationStart(Animator animator) {
        TextView textView = this.f356d;
        if (textView != null) {
            textView.setVisibility(0);
            textView.setAlpha(0.0f);
        }
    }
}
