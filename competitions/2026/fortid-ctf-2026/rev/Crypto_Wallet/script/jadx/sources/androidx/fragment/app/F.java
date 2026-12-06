package androidx.fragment.app;

import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class F implements E {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f1232a;
    public final /* synthetic */ G b;

    public F(G g, int i2) {
        this.b = g;
        this.f1232a = i2;
    }

    @Override // androidx.fragment.app.E
    public final boolean a(ArrayList arrayList, ArrayList arrayList2) {
        G g = this.b;
        AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q = g.f1268w;
        int i2 = this.f1232a;
        if (abstractComponentCallbacksC0075q == null || i2 >= 0 || !abstractComponentCallbacksC0075q.g().L(-1, 0)) {
            return g.M(arrayList, arrayList2, i2, 1);
        }
        return false;
    }
}
