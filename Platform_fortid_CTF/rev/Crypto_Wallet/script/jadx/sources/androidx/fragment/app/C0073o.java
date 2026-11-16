package androidx.fragment.app;

import android.view.View;

/* JADX INFO: renamed from: androidx.fragment.app.o, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0073o extends P.e {
    public final /* synthetic */ AbstractComponentCallbacksC0075q g;

    public C0073o(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        this.g = abstractComponentCallbacksC0075q;
    }

    @Override // P.e
    public final View G(int i2) {
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = this.g;
        View view = abstractComponentCallbacksC0075q.f1390E;
        if (view != null) {
            return view.findViewById(i2);
        }
        throw new IllegalStateException("Fragment " + abstractComponentCallbacksC0075q + " does not have a view");
    }

    @Override // P.e
    public final boolean H() {
        return this.g.f1390E != null;
    }
}
