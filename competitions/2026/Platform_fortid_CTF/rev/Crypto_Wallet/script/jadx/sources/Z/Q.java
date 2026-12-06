package Z;

import android.util.SparseArray;

/* JADX INFO: loaded from: classes.dex */
public final class Q {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public SparseArray f677a;
    public int b;

    public final P a(int i2) {
        SparseArray sparseArray = this.f677a;
        P p2 = (P) sparseArray.get(i2);
        if (p2 != null) {
            return p2;
        }
        P p3 = new P();
        sparseArray.put(i2, p3);
        return p3;
    }
}
