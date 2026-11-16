package K;

import android.view.View;
import java.lang.ref.WeakReference;

/* JADX INFO: loaded from: classes.dex */
public final class K {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final WeakReference f405a;

    public K(View view) {
        this.f405a = new WeakReference(view);
    }

    public final void a(float f) {
        View view = (View) this.f405a.get();
        if (view != null) {
            view.animate().alpha(f);
        }
    }

    public final void b() {
        View view = (View) this.f405a.get();
        if (view != null) {
            view.animate().cancel();
        }
    }

    public final void c(long j2) {
        View view = (View) this.f405a.get();
        if (view != null) {
            view.animate().setDuration(j2);
        }
    }

    public final void d(L l2) {
        View view = (View) this.f405a.get();
        if (view != null) {
            if (l2 != null) {
                view.animate().setListener(new I0.m(l2, view));
            } else {
                view.animate().setListener(null);
            }
        }
    }

    public final void e(float f) {
        View view = (View) this.f405a.get();
        if (view != null) {
            view.animate().translationY(f);
        }
    }
}
