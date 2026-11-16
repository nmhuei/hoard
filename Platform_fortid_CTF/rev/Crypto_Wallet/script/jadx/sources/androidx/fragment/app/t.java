package androidx.fragment.app;

import K.ViewTreeObserverOnPreDrawListenerC0025q;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.Animation;
import android.view.animation.AnimationSet;
import android.view.animation.Transformation;

/* JADX INFO: loaded from: classes.dex */
public final class t extends AnimationSet implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final ViewGroup f1431a;
    public final View b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f1432c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1433d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f1434e;

    public t(Animation animation, ViewGroup viewGroup, View view) {
        super(false);
        this.f1434e = true;
        this.f1431a = viewGroup;
        this.b = view;
        addAnimation(animation);
        viewGroup.post(this);
    }

    @Override // android.view.animation.AnimationSet, android.view.animation.Animation
    public final boolean getTransformation(long j2, Transformation transformation) {
        this.f1434e = true;
        if (this.f1432c) {
            return !this.f1433d;
        }
        if (!super.getTransformation(j2, transformation)) {
            this.f1432c = true;
            ViewTreeObserverOnPreDrawListenerC0025q.a(this.f1431a, this);
        }
        return true;
    }

    @Override // java.lang.Runnable
    public final void run() {
        boolean z2 = this.f1432c;
        ViewGroup viewGroup = this.f1431a;
        if (z2 || !this.f1434e) {
            viewGroup.endViewTransition(this.b);
            this.f1433d = true;
        } else {
            this.f1434e = false;
            viewGroup.post(this);
        }
    }

    @Override // android.view.animation.Animation
    public final boolean getTransformation(long j2, Transformation transformation, float f) {
        this.f1434e = true;
        if (this.f1432c) {
            return !this.f1433d;
        }
        if (!super.getTransformation(j2, transformation, f)) {
            this.f1432c = true;
            ViewTreeObserverOnPreDrawListenerC0025q.a(this.f1431a, this);
        }
        return true;
    }
}
