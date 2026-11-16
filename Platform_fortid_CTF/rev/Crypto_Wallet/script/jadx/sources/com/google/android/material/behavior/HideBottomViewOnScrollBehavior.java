package com.google.android.material.behavior;

import I0.m;
import android.animation.TimeInterpolator;
import android.content.Context;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewPropertyAnimator;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import com.fortid.cryptowallet.R;
import java.util.Iterator;
import java.util.LinkedHashSet;
import p039x.a;

/* JADX INFO: loaded from: classes.dex */
public class HideBottomViewOnScrollBehavior<V extends View> extends a {
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f1644c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public TimeInterpolator f1645d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public TimeInterpolator f1646e;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ViewPropertyAnimator f1647h;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final LinkedHashSet f1643a = new LinkedHashSet();
    public int f = 0;
    public int g = 2;

    public HideBottomViewOnScrollBehavior() {
    }

    @Override // p039x.a
    public boolean g(CoordinatorLayout coordinatorLayout, View view, int i2) {
        this.f = view.getMeasuredHeight() + ((ViewGroup.MarginLayoutParams) view.getLayoutParams()).bottomMargin;
        this.b = A.a.l0(view.getContext(), R.attr.motionDurationLong2, 225);
        this.f1644c = A.a.l0(view.getContext(), R.attr.motionDurationMedium4, 175);
        this.f1645d = A.a.m0(view.getContext(), R.attr.motionEasingEmphasizedInterpolator, p018l0.a.f2876d);
        this.f1646e = A.a.m0(view.getContext(), R.attr.motionEasingEmphasizedInterpolator, p018l0.a.f2875c);
        return false;
    }

    @Override // p039x.a
    public final void k(CoordinatorLayout coordinatorLayout, View view, int i2, int i3, int i4, int[] iArr) {
        LinkedHashSet linkedHashSet = this.f1643a;
        if (i2 > 0) {
            if (this.g == 1) {
                return;
            }
            ViewPropertyAnimator viewPropertyAnimator = this.f1647h;
            if (viewPropertyAnimator != null) {
                viewPropertyAnimator.cancel();
                view.clearAnimation();
            }
            this.g = 1;
            Iterator it = linkedHashSet.iterator();
            if (it.hasNext()) {
                it.next().getClass();
                throw new ClassCastException();
            }
            this.f1647h = view.animate().translationY(this.f).setInterpolator(this.f1646e).setDuration(this.f1644c).setListener(new m(5, this));
            return;
        }
        if (i2 >= 0 || this.g == 2) {
            return;
        }
        ViewPropertyAnimator viewPropertyAnimator2 = this.f1647h;
        if (viewPropertyAnimator2 != null) {
            viewPropertyAnimator2.cancel();
            view.clearAnimation();
        }
        this.g = 2;
        Iterator it2 = linkedHashSet.iterator();
        if (it2.hasNext()) {
            it2.next().getClass();
            throw new ClassCastException();
        }
        this.f1647h = view.animate().translationY(0).setInterpolator(this.f1645d).setDuration(this.b).setListener(new m(5, this));
    }

    @Override // p039x.a
    public boolean o(View view, int i2, int i3) {
        return i2 == 2;
    }

    public HideBottomViewOnScrollBehavior(Context context, AttributeSet attributeSet) {
    }
}
