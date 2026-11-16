package com.google.android.material.behavior;

import C.g;
import H0.e;
import K.J;
import P.f;
import android.view.MotionEvent;
import android.view.View;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import java.util.WeakHashMap;
import p039x.a;

/* JADX INFO: loaded from: classes.dex */
public class SwipeDismissBehavior<V extends View> extends a {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public f f1648a;
    public e b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public boolean f1649c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1650d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f1651e = 2;
    public float f = 0.0f;
    public float g = 0.5f;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final p022n0.a f1652h = new p022n0.a(this);

    @Override // p039x.a
    public boolean f(CoordinatorLayout coordinatorLayout, View view, MotionEvent motionEvent) {
        boolean zO = this.f1649c;
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 0) {
            zO = coordinatorLayout.o(view, (int) motionEvent.getX(), (int) motionEvent.getY());
            this.f1649c = zO;
        } else if (actionMasked == 1 || actionMasked == 3) {
            this.f1649c = false;
        }
        if (!zO) {
            return false;
        }
        if (this.f1648a == null) {
            this.f1648a = new f(coordinatorLayout.getContext(), coordinatorLayout, this.f1652h);
        }
        return !this.f1650d && this.f1648a.p(motionEvent);
    }

    @Override // p039x.a
    public final boolean g(CoordinatorLayout coordinatorLayout, View view, int i2) {
        WeakHashMap weakHashMap = J.f401a;
        if (view.getImportantForAccessibility() == 0) {
            view.setImportantForAccessibility(1);
            J.i(view, 1048576);
            J.g(view, 0);
            if (r(view)) {
                J.j(view, L.e.f487j, new g(29, this));
            }
        }
        return false;
    }

    @Override // p039x.a
    public final boolean q(View view, MotionEvent motionEvent) {
        if (this.f1648a == null) {
            return false;
        }
        if (this.f1650d && motionEvent.getActionMasked() == 3) {
            return true;
        }
        this.f1648a.j(motionEvent);
        return true;
    }

    public boolean r(View view) {
        return true;
    }
}
