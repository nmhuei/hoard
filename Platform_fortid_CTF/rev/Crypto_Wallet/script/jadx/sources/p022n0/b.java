package p022n0;

import H0.e;
import K.J;
import P.f;
import android.view.View;
import com.google.android.material.behavior.SwipeDismissBehavior;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class b implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final View f2899a;
    public final boolean b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ SwipeDismissBehavior f2900c;

    public b(SwipeDismissBehavior swipeDismissBehavior, View view, boolean z2) {
        this.f2900c = swipeDismissBehavior;
        this.f2899a = view;
        this.b = z2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        e eVar;
        SwipeDismissBehavior swipeDismissBehavior = this.f2900c;
        f fVar = swipeDismissBehavior.f1648a;
        View view = this.f2899a;
        if (fVar != null && fVar.f()) {
            WeakHashMap weakHashMap = J.f401a;
            view.postOnAnimation(this);
        } else {
            if (!this.b || (eVar = swipeDismissBehavior.b) == null) {
                return;
            }
            eVar.a(view);
        }
    }
}
