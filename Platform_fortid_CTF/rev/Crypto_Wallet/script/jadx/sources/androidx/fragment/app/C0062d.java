package androidx.fragment.app;

import android.animation.Animator;
import android.animation.AnimatorListenerAdapter;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;

/* JADX INFO: renamed from: androidx.fragment.app.d, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0062d extends AnimatorListenerAdapter {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ ViewGroup f1345a;
    public final /* synthetic */ View b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ boolean f1346c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ Q f1347d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final /* synthetic */ C0064f f1348e;

    public C0062d(ViewGroup viewGroup, View view, boolean z2, Q q2, C0064f c0064f) {
        this.f1345a = viewGroup;
        this.b = view;
        this.f1346c = z2;
        this.f1347d = q2;
        this.f1348e = c0064f;
    }

    @Override // android.animation.AnimatorListenerAdapter, android.animation.Animator.AnimatorListener
    public final void onAnimationEnd(Animator animator) {
        ViewGroup viewGroup = this.f1345a;
        View view = this.b;
        viewGroup.endViewTransition(view);
        Q q2 = this.f1347d;
        if (this.f1346c) {
            X.d.a(view, q2.f1311a);
        }
        this.f1348e.d();
        if (Log.isLoggable("FragmentManager", 2)) {
            Log.v("FragmentManager", "Animator from operation " + q2 + " has ended.");
        }
    }
}
