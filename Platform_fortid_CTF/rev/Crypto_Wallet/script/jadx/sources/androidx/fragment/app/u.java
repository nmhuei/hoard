package androidx.fragment.app;

import android.view.View;
import android.view.ViewGroup;

/* JADX INFO: loaded from: classes.dex */
public final class u implements View.OnAttachStateChangeListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ L f1435a;
    public final /* synthetic */ v b;

    public u(v vVar, L l2) {
        this.b = vVar;
        this.f1435a = l2;
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewAttachedToWindow(View view) {
        L l2 = this.f1435a;
        l2.k();
        C0067i.f((ViewGroup) l2.f1296c.f1390E.getParent(), this.b.f1436a.C()).e();
    }

    @Override // android.view.View.OnAttachStateChangeListener
    public final void onViewDetachedFromWindow(View view) {
    }
}
